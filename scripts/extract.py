"""抽出の実装。research と grounded の2方式。"""
import sys
from pathlib import Path

from extractor.errors import ExtractError
from extractor.model import ClaudeCodeModel
from extractor.preconditions import check_preconditions


def run_extract(mode, source_id, *, repo_root: Path, model=None):
    """抽出を実行する。model を省くと、本物のヘッドレスの Claude Code を使う。"""
    try:
        plan = check_preconditions(mode, source_id, repo_root)
        if mode == "grounded":
            (model if model is not None else ClaudeCodeModel()).check_available()
    except ExtractError as e:
        print(f"exocortex extract: エラー: {e}", file=sys.stderr)
        return 1
    if mode == "research":
        print("抽出の前提を満たした。research 方式の抽出は実装していない")
        return 0
    print(f"原典: {plan.source.label}")
    print("抽出の前提を満たした。テキスト化から先は、まだ実装していない")
    return 0
