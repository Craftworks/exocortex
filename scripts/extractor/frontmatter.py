"""Markdown ファイルの先頭の frontmatter から、抽出器が使う値を読む。

YAML のパーサは依存に入れていない。要るのは `status` や `mode` のような最上位の
スカラー値と、目録の参照の正本の版の言語だけなので、それだけを読む。
"""
from __future__ import annotations

from pathlib import Path


def read_top_level(path: Path) -> dict[str, str]:
    """frontmatter の最上位のキーと、その行に書かれた値を返す。

    字下げされた行（一覧や入れ子の中身）は読まない。値が次の行以降に続くキー
    （`inputs:` など）は、空文字列になる。frontmatter がなければ空の辞書を返す。
    """
    values: dict[str, str] = {}
    for line in _frontmatter_lines(path):
        if not line or line[0] in " \t#-":
            continue
        key, sep, value = line.partition(":")
        if sep:
            values[key.strip()] = _unquote(value.strip())
    return values


def read_reference_lang(path: Path) -> str | None:
    """`editions` のうち `reference: true` の版の `lang`。版がなければ None。"""
    lang = None
    for line in _frontmatter_lines(path):
        stripped = line.strip()
        if stripped.startswith("- lang:"):
            lang = _unquote(stripped.partition(":")[2].strip())
        elif stripped == "reference: true" and lang:
            return lang
    return None


def _frontmatter_lines(path: Path) -> list[str]:
    """先頭の `---` から次の `---` までの行。閉じていなければ、ないものとする。"""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return []
    for end, line in enumerate(lines[1:], 1):
        if line.strip() == "---":
            return lines[1:end]
    return []


def _unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value
