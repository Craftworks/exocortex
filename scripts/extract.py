"""抽出の実装。research と grounded の2方式。"""
import json
import sys
from pathlib import Path

from extractor.errors import ExtractError
from extractor.model import ClaudeCodeModel
from extractor.preconditions import check_preconditions
from extractor.textize import textize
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
    workdir = prepare_workdir(plan.entry.source_id, repo_root)
    textized = textize(plan.source)
    write_private(workdir / "full_text.txt", textized.text)
    write_private(workdir / "metadata.json",
                  json.dumps(textized.metadata, ensure_ascii=False, indent=2) + "\n")
    print(f"全文テキストとメタデータ: {workdir}")
