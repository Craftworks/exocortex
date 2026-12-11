"""作業場所。`$EXOCORTEX_TMP/exocortex-work/<出典ID>/` に、所有者だけの権限で作る。

原典の全文テキストを置くので、リポジトリの中や、シンボリックリンクの先には
書かない。
"""
from __future__ import annotations

import os
import tempfile
from pathlib import Path

from extractor.errors import ExtractError

# 一時的な場所の下で、出典ごとの作業場所を置くフォルダ。
WORK_ROOT = "exocortex-work"
CLAIMS_FILE = "claims.md"
CITATIONS_FILE = "citations.md"


def prepare_workdir(source_id: str, repo_root: Path) -> Path:
    tmp = os.environ.get("EXOCORTEX_TMP", "")
    if not tmp:
        raise ExtractError("環境変数 EXOCORTEX_TMP が設定されていない。一時的な場所を設定する")
    tmp_root = Path(tmp)
    if not tmp_root.is_dir():
        raise ExtractError(f"EXOCORTEX_TMP の {tmp_root} がディレクトリではない")
    if _is_inside(tmp_root, repo_root):
        raise ExtractError(
            f"EXOCORTEX_TMP の {tmp_root} がリポジトリの中にある。リポジトリの外を指定する"
        )
    path = tmp_root
    for name in (WORK_ROOT, source_id):
        path = path / name
        _make_private_dir(path)
    return path


def _is_inside(path: Path, directory: Path) -> bool:
    """path が directory の中にあるか。

    大文字と小文字を区別しないファイルシステムでは、綴りが違っても同じ場所を指すので、
    文字列ではなくファイルの実体を比べる。
    """
    resolved = path.resolve()
    return any(os.path.samefile(p, directory) for p in (resolved, *resolved.parents))


def _make_private_dir(path: Path) -> None:
    try:
        path.mkdir(mode=0o700, exist_ok=True)
    except FileExistsError:
        pass  # ディレクトリでないものがある。下で調べて、理由を示す
    if path.is_symlink():
        raise ExtractError(f"作業場所の {path} がシンボリックリンクである。使わない")
    if not path.is_dir():
        raise ExtractError(f"作業場所の {path} がディレクトリではない")
    if path.stat().st_uid != os.getuid():
        raise ExtractError(f"作業場所の {path} の所有者が、実行しているユーザーではない")
    path.chmod(0o700)


def write_private(path: Path, text: str) -> None:
    """所有者だけが読めるファイルに書く。

    別名で書いてから置き換えるので、path がシンボリックリンクでも、その先には
    書かない。書いた中身は text の UTF-8 のバイト列そのものになる。
    """
    fd, temporary = tempfile.mkstemp(dir=path.parent, prefix=".writing-")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(text.encode("utf-8"))
        os.replace(temporary, path)
    except BaseException:
        Path(temporary).unlink(missing_ok=True)
        raise
