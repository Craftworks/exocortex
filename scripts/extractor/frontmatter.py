"""Markdown ファイルの先頭の frontmatter から、抽出器が使う値を読む。

YAML のパーサは依存に入れていない。要るのは `status` や `mode` のような最上位の
スカラー値と、目録の版の項目だけなので、それだけを読む。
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
            values[key.strip()] = unquote(value.strip())
    return values


def read_reference_edition(path: Path) -> dict[str, str]:
    """`editions` のうち `reference: true` の版の項目。版がなければ空の辞書を返す。"""
    return next((e for e in read_editions(path) if e.get("reference") == "true"), {})


def read_editions(path: Path) -> list[dict[str, str]]:
    """`editions` の版ごとの項目。版がなければ空の一覧を返す。

    版の直下の行に書かれた値だけを、書かれたとおりに返す。引用符も外さない。
    """
    editions: list[dict[str, str]] = []
    for line in _frontmatter_lines(path):
        if line.startswith("  - "):
            editions.append({})
        elif not line.startswith("    ") or line.startswith("     "):
            continue
        key, sep, value = line[4:].partition(":")
        if sep and editions:
            editions[-1][key.strip()] = value.strip()
    return editions


def read_isbns(path: Path) -> list[str]:
    """版の `formats` に書かれた ISBN。ハイフンは除いて返す。"""
    return [isbn for edition in read_edition_isbns(path) for isbn in edition]


def read_edition_isbns(path: Path) -> list[list[str]]:
    """版ごとの `formats` の ISBN。ハイフンは除く。並びは read_editions と同じ。"""
    editions: list[list[str]] = []
    for line in _frontmatter_lines(path):
        if line.startswith("  - "):
            editions.append([])
        key, sep, value = line.strip().removeprefix("- ").partition(":")
        if sep and key.strip() == "isbn":
            isbn = unquote(value.strip()).replace("-", "").upper()
            if editions:
                editions[-1].append(isbn)
            else:
                editions.append([isbn])
    return editions


def _frontmatter_lines(path: Path) -> list[str]:
    return frontmatter_lines(path.read_text(encoding="utf-8"))


def frontmatter_lines(text: str) -> list[str]:
    """先頭の `---` から次の `---` までの行。閉じていなければ、ないものとする。"""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return []
    for end, line in enumerate(lines[1:], 1):
        if line.strip() == "---":
            return lines[1:end]
    return []


def unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value
