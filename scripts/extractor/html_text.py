"""HTML をテキストにする処理。

book-to-skill（virgiliojr94/book-to-skill）から借りたコードで、Exocortex の
コードとして保守する。

- Copyright (c) 2025 virgiliojr94
- MIT License。全文は同じフォルダの LICENSE.book-to-skill にある
- 元のコミット：7675fe1c59cd0999953a0935c5617185370724e9
- 元のファイル：book_to_skill/parsers/html.py

元のコードから変えたこと：
- ブロック要素とセル要素の一覧を、クラスの属性からモジュールの定数にした
- 標準ライブラリだけで変換する経路は借りていない
"""
from __future__ import annotations

from bs4.element import CData, NavigableString, Tag

# Block-level elements. A boundary is emitted both when they open and when
# they CLOSE — closing matters, because without it the text of two adjacent
# blocks concatenates ("<h2>Chapter 1</h2>Intro" -> "Chapter 1Intro"), which
# destroys chapter detection.
BLOCK_TAGS = frozenset({
    "address", "article", "aside", "blockquote", "br", "dd", "details",
    "div", "dl", "dt", "fieldset", "figcaption", "figure", "footer",
    "form", "h1", "h2", "h3", "h4", "h5", "h6", "header", "hgroup", "hr",
    "li", "main", "nav", "ol", "p", "pre", "section", "table", "tbody",
    "tfoot", "thead", "tr", "ul",
})
# Table cells are separated by a tab rather than a newline so a row stays on
# one line, which keeps a table-formatted table of contents
# ("Chapter 1 | Introduction | 1") parseable as a single heading line.
CELL_TAGS = frozenset({"td", "th"})


def beautiful_soup_to_text(soup) -> str:
    """Convert a parsed BeautifulSoup tree without splitting inline text."""
    parts: list[str] = []
    pending = ""
    pre_depth = 0

    def mark(separator: str) -> None:
        nonlocal pending
        if separator == "\n" or not pending:
            pending = separator

    def append_text(value: str) -> None:
        nonlocal pending
        if pending:
            if not pre_depth and not value.strip():
                return
            if parts:
                parts.append(pending)
            pending = ""
        parts.append(value)

    stack = [(soup, False)]
    while stack:
        node, exiting = stack.pop()
        if type(node) in (NavigableString, CData):
            append_text(str(node))
            continue
        if not isinstance(node, Tag):
            continue

        tag = node.name
        if exiting:
            if tag == "pre":
                pre_depth -= 1
            if tag in BLOCK_TAGS:
                mark("\n")
            elif tag in CELL_TAGS:
                mark("\t")
            continue

        if tag in BLOCK_TAGS:
            mark("\n")
        elif tag in CELL_TAGS:
            mark("\t")
        if tag == "pre":
            pre_depth += 1

        stack.append((node, True))
        stack.extend((child, False) for child in reversed(node.contents))

    return "".join(parts)
