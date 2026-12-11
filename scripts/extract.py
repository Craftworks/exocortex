"""抽出の実装。research と grounded の2方式。"""
import json
import sys
from collections import Counter
from dataclasses import asdict
from pathlib import Path

from extractor.chapters import split_chapters
from extractor.errors import ExtractError
from extractor.generate import CANDIDATES_MODEL, build_prompt, parse_output
from extractor.grounding import Grounder
from extractor.model import ClaudeCodeModel
from extractor.preconditions import check_preconditions
from extractor.textize import textize
from extractor.toc import read_toc
from extractor.workdir import prepare_workdir, write_private

CANDIDATES_FILE = "candidates.json"
DIGESTS_FILE = "digests.json"


def run_extract(mode, source_id, *, repo_root: Path, model=None):
    """抽出を実行する。model を省くと、本物のヘッドレスの Claude Code を使う。"""
    model = model if model is not None else ClaudeCodeModel()
    try:
        plan = check_preconditions(mode, source_id, repo_root)
        if mode == "research":
            print("抽出の前提を満たした。research 方式の抽出は実装していない")
            return 0
        model.check_available()
        workdir, lines, chapters = _textize_into_workdir(plan, repo_root)
        _generate_candidates(model, workdir, lines, chapters)
    except ExtractError as e:
        print(f"exocortex extract: エラー: {e}", file=sys.stderr)
        return 1
    print("主張ファイルの案から先は、まだ実装していない")
    return 0


def _textize_into_workdir(plan, repo_root: Path):
    """全文テキストとメタデータを作業場所に書き、作業場所、章を探す行、章を返す。"""
    print(f"原典: {plan.source.label}")
    toc = read_toc(plan.entry.path)
    workdir = prepare_workdir(plan.entry.source_id, repo_root)
    # 途中で止まったときに、前の実行の結果が今回のもののように残らないようにする。
    for name in (CANDIDATES_FILE, DIGESTS_FILE):
        (workdir / name).unlink(missing_ok=True)
    textized = textize(plan.source)
    split = split_chapters(textized.reading_order(), toc)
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
    return workdir, textized.reading_order(), split.chapters


def _generate_candidates(model, workdir: Path, lines: list[str], chapters) -> None:
    """章ごとに候補を作り、接地検証の結果を付けて、作業場所に書く。"""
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
    _write_json(workdir / CANDIDATES_FILE, candidates)
    _write_json(workdir / DIGESTS_FILE, digests)
    counts = Counter(c["verdict"] for c in candidates)
    summary = "、".join(f"{v} {counts[v]}" for v in ("supported", "wrong_chapter", "unfound"))
    print(f"主張候補: {len(candidates)} 件（{summary}）")


def _write_json(path: Path, value) -> None:
    write_private(path, json.dumps(value, ensure_ascii=False, indent=2) + "\n")
