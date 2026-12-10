"""Markdown ファイルの先頭の frontmatter から、最上位のスカラー値を読む。

YAML のパーサは依存に入れていない。前提の確認に要るのは `status` や `mode` の
ような最上位のスカラー値だけなので、それだけを読む。
"""
from __future__ import annotations

from pathlib import Path


def read_top_level(path: Path) -> dict[str, str]:
    """frontmatter の最上位のキーと、その行に書かれた値を返す。

    字下げされた行（一覧や入れ子の中身）は読まない。値が次の行以降に続くキー
    （`inputs:` など）は、空文字列になる。frontmatter がなければ空の辞書を返す。
    """
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    values: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return values
        if not line or line[0] in " \t#-":
            continue
        key, sep, value = line.partition(":")
        if sep:
            values[key.strip()] = _unquote(value.strip())
    return {}


def _unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value
