"""抽出の実装。research と grounded の2方式。"""
import json
import sys
from collections import Counter
from dataclasses import asdict
from pathlib import Path

from extractor.chapters import split_chapters
from extractor.drafts import NO_SECTIONS, UNCONFIRMED, Claim, render_citations, render_claims
from extractor.errors import ExtractError
from extractor.generate import CANDIDATES_MODEL, build_prompt, parse_output
from extractor.grounding import SUPPORTED, VERDICTS, Grounder
from extractor.identify import check_slugs, drop_duplicates
from extractor.model import ClaudeCodeModel
from extractor.preconditions import check_preconditions, framework_commit
from extractor.screening import screen
from extractor.textize import textize
from extractor.toc import read_toc
from extractor.workdir import prepare_workdir, write_private

CANDIDATES_FILE = "candidates.json"
DIGESTS_FILE = "digests.json"
CLAIMS_FILE = "claims.md"
CITATIONS_FILE = "citations.md"


def run_extract(mode, source_id, *, repo_root: Path, model=None):
    """抽出を実行する。model を省くと、本物のヘッドレスの Claude Code を使う。"""
    model = model if model is not None else ClaudeCodeModel()
    try:
        plan = check_preconditions(mode, source_id, repo_root)
        if mode == "research":
            print("抽出の前提を満たした。research 方式の抽出は実装していない")
            return 0
        model.check_available()
        commit = framework_commit(repo_root)
        workdir, textized, split = _textize_into_workdir(plan, repo_root)
        lines = textized.reading_order()
        candidates = _generate_candidates(model, workdir, lines, split.chapters)
        passed, dropped, models = _sift(model, candidates, split.chapters, lines)
        provenance = _provenance(plan, repo_root, commit, textized, split, models)
        _write_drafts(workdir, provenance, split.chapters, passed)
        _write_dropped(workdir, candidates, dropped)
    except ExtractError as e:
        print(f"exocortex extract: エラー: {e}", file=sys.stderr)
        return 1
    return 0


def _textize_into_workdir(plan, repo_root: Path):
    """全文テキストとメタデータを作業場所に書き、作業場所、テキスト化の結果、章を返す。"""
    print(f"原典: {plan.source.label}")
    toc = read_toc(plan.entry.path)
    workdir = prepare_workdir(plan.entry.source_id, repo_root)
    # 途中で止まったときに、前の実行の結果が今回のもののように残らないようにする。
    for name in (CANDIDATES_FILE, DIGESTS_FILE, CLAIMS_FILE, CITATIONS_FILE):
        (workdir / name).unlink(missing_ok=True)
    textized = textize(plan.source)
    lines = textized.reading_order()
    split = split_chapters(lines, toc)
    metadata = textized.metadata | {
        "chapters": [{"chapter": c.ref, "lines": list(c.lines)} for c in split.chapters],
        "unread_chapters": split.unread,
    }
    write_private(workdir / "full_text.txt", textized.text)
    _write_json(workdir / "metadata.json", metadata)
    print(f"全文テキストとメタデータ: {workdir}")
    unread = "、".join(split.unread) or "なし"
    print(f"章: {len(split.chapters)} 件、読めなかった章: {unread}")
    if not split.chapters:
        # 本文が画像だけの原典などは、テキスト化では止まらない。
        raise ExtractError("目録の目次と照合して、読める章がない")
    return workdir, textized, split


def _generate_candidates(model, workdir: Path, lines: list[str], chapters) -> list[dict]:
    """章ごとに候補を作り、接地検証の結果を付ける。ダイジェストは作業場所に書く。"""
    grounder = Grounder(chapters, lines)
    candidates: list[dict] = []
    digests = []
    for chapter in chapters:
        first, last = chapter.lines
        prompt = build_prompt("\n".join(lines[first - 1:last]))
        output = parse_output(model.ask(prompt, model_id=CANDIDATES_MODEL), chapter.ref)
        digests.append({"chapter": chapter.ref} | output.digest)
        for candidate in output.claims:
            result = grounder.verify(chapter.ref, candidate.anchors)
            record = {"chapter": chapter.ref} | asdict(candidate) | {"verdict": result.verdict}
            if result.lines:
                record["lines"] = list(result.lines)
            if result.reason:
                record["reason"] = result.reason
            candidates.append(record)
    _write_json(workdir / DIGESTS_FILE, digests)
    counts = Counter(c["verdict"] for c in candidates)
    summary = "、".join(f"{v} {counts[v]}" for v in VERDICTS)
    print(f"主張候補: {len(candidates)} 件（{summary}）")
    return candidates


def _sift(model, candidates: list[dict], chapters, lines: list[str]):
    """照合、重複の除去、スラッグの確認、ふるい分けの順に落とす。

    (通った候補, 落とした候補の {id: (工程, 理由)}, 判定に使ったモデル) を返す。
    """
    dropped = {
        id(c): ("grounding", c["reason"]) for c in candidates if c["verdict"] != SUPPORTED
    }
    remaining = [c for c in candidates if c["verdict"] == SUPPORTED]
    for stage, check in (("duplicate", drop_duplicates), ("slug", check_slugs)):
        remaining, rejected = check(remaining)
        dropped.update({id(c): (stage, reason) for c, reason in rejected})
    passed, rejected_by_model, models = screen(model, remaining, chapters, lines)
    dropped.update({id(c): (stage, reason) for c, stage, reason in rejected_by_model})
    return passed, dropped, models


def _provenance(plan, repo_root: Path, commit: str, textized, split, models: dict) -> dict:
    """主張ファイルの案の来歴記録。inputs は、抽出が読んだファイルだけである。"""
    return {
        "id": plan.entry.source_id,
        "mode": "grounded",
        "inputs": [plan.source.label, f"repo:{plan.entry.path.relative_to(repo_root).as_posix()}"],
        "framework_commit": commit,
        "source_sha256": textized.metadata["source_sha256"],
        "text_sha256": textized.metadata["text_sha256"],
        "unread_chapters": split.unread,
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


def _write_dropped(workdir: Path, candidates: list[dict], dropped: dict) -> None:
    """主張にしなかった候補を、落ちた工程と理由を付けて、候補ファイルに章の順で書く。"""
    records = []
    for candidate in candidates:
        if id(candidate) in dropped:
            stage, reason = dropped[id(candidate)]
            records.append(candidate | {"dropped": stage, "reason": reason})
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
    write_private(path, json.dumps(value, ensure_ascii=False, indent=2) + "\n")
