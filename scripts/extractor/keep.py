"""全文テキストとメタデータを、corpus の原典ファイルの隣に残す。持ち主が読むためのものである。

原典の本文を含むので、作業場所と同じく、リポジトリの中や、シンボリックリンクの
先には書かない。実行ユーザーには、corpus のファイルを消す権限がないことがある。
そのため、別名で書いて改名するのではなく、その場で書き換える。
"""
from __future__ import annotations

import errno
import os
import stat
from pathlib import Path

from extractor.errors import ExtractError
from extractor.preconditions import SourceFile
from extractor.workdir import is_inside


def keep_beside_source(source: SourceFile, contents: dict[str, str], repo_root: Path) -> list[Path]:
    """原典ファイルの名前の拡張子を contents のキーに替えたファイルに中身を書き、パスを返す。

    開けないファイルがあれば、前からあるファイルの中身は変えない。それより前に作った
    空のファイルは残る。書いている途中の失敗では、書きかけが残るが、抽出し直せば直る。
    """
    folder = source.path.parent
    if folder.is_symlink():
        raise ExtractError(f"corpus の {folder} がシンボリックリンクである。全文テキストを書かない")
    if is_inside(folder, repo_root):
        raise ExtractError(f"corpus の {folder} がリポジトリの中にある。全文テキストを書かない")
    paths = [source.path.with_suffix(suffix) for suffix in contents]
    opened: list[int] = []
    try:
        # 先にすべて開く。全文テキストとメタデータは組なので、片方だけを新しくしない。
        for path in paths:
            opened.append(_open_in_place(path))
        for path, fd, text in zip(paths, opened, contents.values()):
            _rewrite(path, fd, text.encode("utf-8"))
    finally:
        for fd in opened:
            os.close(fd)
    return paths


def _open_in_place(path: Path) -> int:
    """中身を変えずに、書き込み用に開く。なければ作る。権限は所有者だけにする。"""
    # O_NONBLOCK は、名前付きパイプがあるときに、読み手を待ち続けないためである。
    flags = os.O_WRONLY | os.O_CREAT | os.O_NOFOLLOW | os.O_NONBLOCK
    try:
        fd = os.open(path, flags, 0o600)
    except OSError as e:
        if e.errno == errno.ELOOP:
            raise ExtractError(f"{path} がシンボリックリンクである。その先には書かない") from e
        raise _cannot_write(path, e) from e
    try:
        # ほかのユーザーのファイルは chmod できないので、直す必要があるときだけ呼ぶ。
        if stat.S_IMODE(os.fstat(fd).st_mode) != 0o600:
            os.fchmod(fd, 0o600)
    except OSError as e:
        os.close(fd)
        raise _cannot_write(path, e) from e
    return fd


def _rewrite(path: Path, fd: int, data: bytes) -> None:
    try:
        os.ftruncate(fd, 0)
        with os.fdopen(fd, "wb", closefd=False) as f:
            f.write(data)
    except OSError as e:
        raise _cannot_write(path, e) from e


def _cannot_write(path: Path, error: OSError) -> ExtractError:
    return ExtractError(
        f"{path} に書けない（{error.strerror}）。"
        "実行しているユーザーが、フォルダにファイルを追加でき、既存のファイルを書き換えられるようにする")
