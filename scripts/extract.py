"""抽出の実装。research と grounded の2方式。"""
from __future__ import annotations

import json
import sys
from collections import Counter
from dataclasses import asdict
from functools import partial
from pathlib import Path

from extractor.chapters import split_chapters
from extractor.drafts import NO_SECTIONS, UNCONFIRMED, Claim, render_citations, render_claims
from extractor.errors import BadOutput, ExtractError
from extractor.generate import (CANDIDATES_MODEL, OUTPUT_SCHEMA, Candidate,
                                build_prompt, parse_output)
from extractor.grounding import SUPPORTED, VERDICTS, Grounder
from extractor.identify import check_slugs, drop_duplicates
from extractor.keep import keep_beside_source
from extractor.model import ClaudeCodeModel
from extractor.preconditions import check_preconditions, framework_commit
from extractor.replies import Replies
from extractor.screening import screen
from extractor.textize import textize
from extractor.toc import read_toc
from extractor.workdir import CITATIONS_FILE, CLAIMS_FILE, prepare_workdir, write_private

CANDIDATES_FILE = "candidates.json"
# 前の版が章のダイジェストを書いたファイル。作業場所に残っていれば消す。
OBSOLETE_DIGESTS_FILE = "digests.json"


def run_extract(mode, source_id, *, repo_root: Path, parallel: int, model=None):
    """抽出を実行する。model を省くと、本物のヘッドレスの Claude Code を使う。"""
    model = model if model is not None else ClaudeCodeModel()
    replies = None
    try:
        plan = check_preconditions(mode, source_id, repo_root)
        if mode == "research":
            print("抽出の前提を満たした。research 方式の抽出は実装していない")
            return 0
        model.check_available()
        commit = framework_commit(repo_root)
        workdir, textized, split = _textize_and_save(plan, repo_root)
        lines = textized.reading_order()
        replies = Replies(model, workdir, parallel=parallel)
        candidates, unreadable = _generate_candidates(replies, lines, split.chapters)
        passed, models = _sift(replies, candidates, split.chapters, lines)
        if replies.reused:
            print(f"前の実行の応答を使い、呼び直さなかった呼び出し: {replies.reused} 件")
        unread = split.unread + unreadable
        provenance = _provenance(plan, repo_root, commit, textized, unread, models)
        _write_drafts(workdir, provenance, split.chapters, passed)
        _write_dropped(workdir, candidates)
        if unreadable:
            # 案は書いたが、そろっていない。出力の不正を、成功として終わらせない。
            raise ExtractError(
                f"モデルの出力が出力の形に合わず、読めなかった章がある: {'、'.join(unreadable)}")
        replies.discard()
    except ExtractError as e:
        print(f"exocortex extract: エラー: {e}", file=sys.stderr)
        if replies and replies.kept:
            print("同じコマンドを実行し直すと、受け取った応答は呼び直さずに再開する", file=sys.stderr)
        return 1
    return 0


def _textize_and_save(plan, repo_root: Path):
    """全文テキストとメタデータを、作業場所と原典の隣に書く。

    (作業場所, テキスト化の結果, 章) を返す。
    """
    print(f"原典: {plan.source.label}")
    toc = read_toc(plan.entry.path)
    workdir = prepare_workdir(plan.entry.source_id, repo_root)
    # 途中で止まったときに、前の実行の結果が今回のもののように残らないようにする。
    for name in (CANDIDATES_FILE, OBSOLETE_DIGESTS_FILE, CLAIMS_FILE, CITATIONS_FILE):
        (workdir / name).unlink(missing_ok=True)
    textized = textize(plan.source)
    lines = textized.reading_order()
    split = split_chapters(lines, toc)
    metadata = textized.metadata | {
        "chapters": [{"chapter": c.ref, "lines": list(c.lines)} for c in split.chapters],
        "unread_chapters": split.unread,
    }
    metadata_json = _to_json(metadata)
    write_private(workdir / "full_text.txt", textized.text)
    write_private(workdir / "metadata.json", metadata_json)
    print(f"全文テキストとメタデータ: {workdir}")
    kept = keep_beside_source(
        plan.source, {".txt": textized.text, ".json": metadata_json}, repo_root)
    print(f"原典の隣に残した全文テキストとメタデータ: {'、'.join(map(str, kept))}")
    unread = "、".join(split.unread) or "なし"
    print(f"章: {len(split.chapters)} 件、読めなかった章: {unread}")
    if not split.chapters:
        # 本文が画像だけの原典などは、テキスト化では止まらない。
        raise ExtractError("目録の目次と照合して、読める章がない")
    return workdir, textized, split


def _generate_candidates(replies, lines: list[str], chapters):
    """章ごとに候補を作り、接地検証の結果を付ける。

    (候補, 出力が形に合わず読めなかった章) を返す。
    """
    grounder = Grounder(chapters, lines)
    candidates: list[dict] = []
    unreadable = []
    claims_by_chapter = replies.gather(
        [partial(_ask_chapter, replies, lines, chapter) for chapter in chapters])
    for chapter, claims in zip(chapters, claims_by_chapter):
        if claims is None:
            unreadable.append(chapter.ref)
            continue
        for candidate in claims:
            record = {"chapter": chapter.ref} | asdict(candidate)
            candidates.append(record)
            if not candidate.anchors:
                continue  # 照合できない。_sift で落とす
            result = grounder.verify(chapter.ref, candidate.anchors)
            record["verdict"] = result.verdict
            if result.lines:
                record["lines"] = list(result.lines)
            if result.reason:
                record["reason"] = result.reason
    if len(unreadable) == len(chapters):
        raise ExtractError("どの章も、モデルの出力が出力の形に合わなかった")
    counts = Counter(c.get("verdict") for c in candidates)
    summary = "、".join(f"{v} {counts[v]}" for v in VERDICTS)
    if counts[None]:
        summary += f"、照合していない {counts[None]}"
    print(f"主張候補: {len(candidates)} 件（{summary}）")
    return candidates, unreadable


def _ask_chapter(replies, lines: list[str], chapter) -> list[Candidate] | None:
    """章の候補抽出を呼ぶ。出力が形に合わなければ、その場で知らせて None を返す。

    ほかの章は続ける。後の呼び出しで抽出が止まっても、知らせは残る。
    """
    first, last = chapter.lines
    try:
        return replies.ask(build_prompt("\n".join(lines[first - 1:last])),
                           model_id=CANDIDATES_MODEL, schema=OUTPUT_SCHEMA,
                           parse=partial(parse_output, ref=chapter.ref))
    except BadOutput as e:
        # 並列に呼ぶので、1回の書き込みにして、行が混ざらないようにする。
        sys.stderr.write(f"章 {chapter.ref} を読めなかった: {e}\n")
        return None


def _sift(replies, candidates: list[dict], chapters, lines: list[str]):
    """照合に使える句、照合、重複の除去、スラッグの確認、ふるい分けの順に落とす。

    落とした候補には、dropped（落ちた工程）と reason（理由）を書き足す。
    (通った候補, 判定に使ったモデル) を返す。
    """
    remaining = []
    for candidate in candidates:
        if not candidate["anchors"]:
            _drop(candidate, "anchors", "照合に使える句がない。どの句も、上限に収まる所で切れない")
        elif candidate["verdict"] == SUPPORTED:
            remaining.append(candidate)
        else:
            _drop(candidate, "grounding", candidate["reason"])
    for stage, check in (("duplicate", drop_duplicates), ("slug", check_slugs)):
        remaining, rejected = check(remaining)
        for candidate, reason in rejected:
            _drop(candidate, stage, reason)
    passed, rejected_by_model, models = screen(replies, remaining, chapters, lines)
    for candidate, stage, reason in rejected_by_model:
        _drop(candidate, stage, reason)
    return passed, models


def _drop(candidate: dict, stage: str, reason: str) -> None:
    candidate.update(dropped=stage, reason=reason)


def _provenance(plan, repo_root: Path, commit: str, textized, unread: list[str],
                models: dict) -> dict:
    """主張ファイルの案の来歴記録。inputs は、抽出が読んだファイルだけである。"""
    return {
        "id": plan.entry.source_id,
        "mode": "grounded",
        "inputs": [plan.source.label, f"repo:{plan.entry.path.relative_to(repo_root).as_posix()}"],
        "framework_commit": commit,
        "source_sha256": textized.metadata["source_sha256"],
        "text_sha256": textized.metadata["text_sha256"],
        "unread_chapters": unread,
        "models": {"candidates": CANDIDATES_MODEL} | models,
    }


def _write_drafts(workdir: Path, provenance: dict, chapters, passed: list[dict]) -> None:
    """ふるい分けを通った候補を、主張ファイルと citations の案にする。claims/ と citations/ には書かない。"""
    source_id = provenance["id"]
    by_ref = {chapter.ref: chapter for chapter in chapters}
    claims = [_claim(source_id, by_ref[c["chapter"]], c) for c in passed]
    drafts = {
        CLAIMS_FILE: render_claims(provenance, claims),
        CITATIONS_FILE: render_citations(source_id, claims),
    }
    for name, text in drafts.items():
        write_private(workdir / name, text)
    print(f"主張ファイルと citations の案: {workdir}（{len(claims)} 件）")


def _write_dropped(workdir: Path, candidates: list[dict]) -> None:
    """主張にしなかった候補を、落ちた工程と理由を付けて、候補ファイルに章の順で書く。"""
    records = [c for c in candidates if "dropped" in c]
    _write_json(workdir / CANDIDATES_FILE, records)
    counts = Counter(r["dropped"] for r in records)
    summary = "、".join(f"{stage} {n}" for stage, n in counts.items()) or "なし"
    print(f"候補ファイルに落とした候補: {len(records)} 件（{summary}）")


def _claim(source_id: str, chapter, candidate: dict) -> Claim:
    if chapter.has_sections:
        section = chapter.section_of(tuple(candidate["lines"])) or UNCONFIRMED
    else:
        section = NO_SECTIONS
    block = {"id": f"{source_id}#{candidate['slug']}", "status": "adopted",
             "anchors": candidate["anchors"], "lines": candidate["lines"]}
    return Claim(block, candidate["claim"], chapter.ref, section)


def _write_json(path: Path, value) -> None:
    write_private(path, _to_json(value))


def _to_json(value) -> str:
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"
