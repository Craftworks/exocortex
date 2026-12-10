"""抽出の実装。research と grounded の2方式。"""
import json
import sys
from pathlib import Path

from extractor.chapters import split_chapters
from extractor.errors import ExtractError
from extractor.model import ClaudeCodeModel
from extractor.preconditions import check_preconditions
from extractor.textize import textize
from extractor.toc import read_toc
from extractor.workdir import prepare_workdir, write_private


def run_extract(mode, source_id, *, repo_root: Path, model=None):
    """抽出を実行する。model を省くと、本物のヘッドレスの Claude Code を使う。"""
    try:
        plan = check_preconditions(mode, source_id, repo_root)
        if mode == "research":
            print("抽出の前提を満たした。research 方式の抽出は実装していない")
            return 0
        (model if model is not None else ClaudeCodeModel()).check_available()
        _textize_into_workdir(plan, repo_root)
    except ExtractError as e:
        print(f"exocortex extract: エラー: {e}", file=sys.stderr)
        return 1
    print("主張候補の生成から先は、まだ実装していない")
    return 0


def _textize_into_workdir(plan, repo_root: Path) -> None:
    print(f"原典: {plan.source.label}")
    toc = read_toc(plan.entry.path)
    workdir = prepare_workdir(plan.entry.source_id, repo_root)
    textized = textize(plan.source)
    # 行は \n だけで数える。str.splitlines() は、ほかの文字でも行を分ける。
    split = split_chapters(textized.text.split("\n")[:textized.reading_order_lines], toc)
    metadata = textized.metadata | {
        "chapters": [{"chapter": c.number, "lines": list(c.lines)} for c in split.chapters],
        "unread_chapters": split.unread,
    }
    write_private(workdir / "full_text.txt", textized.text)
    write_private(workdir / "metadata.json",
                  json.dumps(metadata, ensure_ascii=False, indent=2) + "\n")
    print(f"全文テキストとメタデータ: {workdir}")
    unread = "、".join(split.unread) or "なし"
    print(f"章: {len(split.chapters)} 件、読めなかった章: {unread}")
    if not split.chapters:
        # 本文が画像だけの原典などは、テキスト化では止まらない。
        raise ExtractError("目録の目次と照合して、読める章がない")
