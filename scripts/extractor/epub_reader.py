"""EPUB の読み込み。

book-to-skill（virgiliojr94/book-to-skill）から借りたコードで、Exocortex の
コードとして保守する。

- Copyright (c) 2025 virgiliojr94
- MIT License。全文は同じフォルダの LICENSE.book-to-skill にある
- 元のコミット：7675fe1c59cd0999953a0935c5617185370724e9
- 元のファイル：book_to_skill/parsers/epub.py

元のコードから変えたこと：
- 読めないときは None を返さず、例外をそのまま呼び出し側に伝える
- 標準ライブラリだけで読む経路は借りていない
"""
from __future__ import annotations

import zipfile

import ebooklib
from bs4 import BeautifulSoup
from ebooklib import epub

from extractor.html_text import beautiful_soup_to_text

_IMAGE_EXTENSIONS = (
    ".avif",
    ".bmp",
    ".gif",
    ".jpeg",
    ".jpg",
    ".png",
    ".svg",
    ".tif",
    ".tiff",
    ".webp",
)


def extract_with_ebooklib(epub_path: str) -> str:
    """読む順番（spine）に並べた全文を返す。spine にない文書は、後ろに足す。"""
    book = epub.read_epub(epub_path)
    documents = list(book.get_items_of_type(ebooklib.ITEM_DOCUMENT))
    ordered_items = []
    seen = set()
    for spine_entry in getattr(book, "spine", ()) or ():
        if isinstance(spine_entry, (tuple, list)):
            item_id = spine_entry[0] if spine_entry else None
        else:
            item_id = spine_entry
        if not isinstance(item_id, str):
            continue
        item = book.get_item_with_id(item_id)
        if item is None or item.get_type() != ebooklib.ITEM_DOCUMENT:
            continue
        item_identity = id(item)
        if item_identity not in seen:
            ordered_items.append(item)
            seen.add(item_identity)

    ordered_items.extend(item for item in documents if id(item) not in seen)

    parts = []
    for item in ordered_items:
        soup = BeautifulSoup(item.get_content(), "html.parser")
        parts.append(beautiful_soup_to_text(soup))
    return "\n\n".join(parts)


def count_epub_images(epub_path: str) -> int:
    """Count image members whose content the text-only EPUB parsers omit."""
    with zipfile.ZipFile(epub_path) as zf:
        return sum(
            not info.is_dir() and info.filename.lower().endswith(_IMAGE_EXTENSIONS)
            for info in zf.infolist()
        )
