"""コマンドの入口 bin/exocortex の main(argv) を、プロセスの中から呼ぶ。

テストの継ぎ目は main(argv) の1か所にする。テストは、終了コード、
標準出力と標準エラー、出力したファイルだけを見る。

例外は、仮想環境の Python で起動し直す処理である。これは main(argv) より前に
起きるので、test_runtime_environment.py が bin/exocortex をサブプロセスで実行して
確かめる。
"""
from __future__ import annotations

import importlib.machinery
import importlib.util
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
ENTRY = REPO_ROOT / "bin" / "exocortex"


def load_entry():
    """bin/exocortex をモジュールとして読み込む。拡張子がないので、ローダーを明示する。"""
    loader = importlib.machinery.SourceFileLoader("exocortex_entry", str(ENTRY))
    # SourceFileLoader は実行時にはローダーとして使えるが、型の定義が合わない。
    spec = importlib.util.spec_from_loader(loader.name, loader)  # type: ignore[arg-type]
    assert spec is not None
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


@dataclass
class Result:
    code: int
    out: str
    err: str


def run_main(capsys, argv, *, repo_root: Path, model=None, title_lookup=None) -> Result:
    """main(argv) を呼び、終了コードと出力を返す。"""
    entry = load_entry()
    capsys.readouterr()
    code = entry.main(argv, repo_root=repo_root, model=model, title_lookup=title_lookup)
    captured = capsys.readouterr()
    return Result(code=code, out=captured.out, err=captured.err)
