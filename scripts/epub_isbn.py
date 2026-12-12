"""EPUB から ISBN を探す。

探すのは、メタデータの識別子と、前付けと後付けの本文である。前付けと後付けは、目次で
番号付きの章の外にある項目とする。章の本文は探さない。参考文献などにある、ほかの書籍の
ISBN を拾わないためである。探すために読んだ本文は、返さない。
"""
from __future__ import annotations

import posixpath
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote

from bs4 import BeautifulSoup
from ebooklib import epub

from epub_metadata import Metadata
from extractor.html_text import beautiful_soup_to_text
from extractor.limits import time_limit
from extractor.sanitize import sanitize_extracted_text
from extractor.textize import TIME_LIMIT_SECONDS, reading_epub
from extractor.toc import is_numbered
from isbn import find_isbns

METADATA = "メタデータ"


@dataclass(frozen=True)
class FoundIsbn:
    isbn: str  # ハイフンのない13桁
    places: tuple[str, ...]  # 見つけた場所。メタデータか、本文の目次の項目


@dataclass(frozen=True)
class IsbnSearch:
    found: list[FoundIsbn]
    other_identifiers: list[str]  # ISBN でない識別子（ASIN、UUID など）


def search_isbns(path: Path, metadata: Metadata) -> IsbnSearch:
    """EPUB でないか、読めないか、上限を超えたら ExtractError にする。"""
    places: dict[str, list[str]] = {}
    others = []
    for identifier in metadata.identifiers:
        isbns = find_isbns(identifier)
        if not isbns:
            others.append(identifier)
        for isbn in isbns:
            places.setdefault(isbn, []).append(METADATA)
    for title, text in _front_and_back_matter(path):
        for isbn in find_isbns(text):
            places.setdefault(isbn, [])
            if f"本文の「{title}」" not in places[isbn]:
                places[isbn].append(f"本文の「{title}」")
    found = [FoundIsbn(isbn, tuple(dict.fromkeys(where))) for isbn, where in places.items()]
    return IsbnSearch(found, others)


def _front_and_back_matter(path: Path) -> list[tuple[str, str]]:
    """目次の項目の見出しと、その文書の本文。番号付きの章の外にある項目だけを、目次の順に返す。"""
    with time_limit(TIME_LIMIT_SECONDS, "EPUB の前付けと後付けの読み込み"), \
            reading_epub(path, str(path)):
        book = epub.read_epub(str(path))
        matter: list[tuple[str, str]] = []
        chapter_documents: set[str] = set()
        _walk(book.toc, False, matter, chapter_documents)
        texts = []
        seen: set[str] = set()
        for title, document in matter:
            if document in chapter_documents or document in seen:
                continue
            seen.add(document)
            item = _find_document(book, document)
            if item is None:
                continue
            text = beautiful_soup_to_text(BeautifulSoup(item.get_content(), "html.parser"))
            texts.append((title, sanitize_extracted_text(text)[0]))
    return texts


def _walk(
    items, in_chapter: bool, matter: list[tuple[str, str]], chapter_documents: set[str]
) -> None:
    for item in items:
        children = []
        if isinstance(item, tuple):
            item, children = item[0], item[1]
        title = " ".join(sanitize_extracted_text(getattr(item, "title", "") or "")[0].split())
        document = (getattr(item, "href", "") or "").partition("#")[0]
        numbered = in_chapter or is_numbered(title)
        if document:
            if numbered:
                chapter_documents.add(document)
            elif title:
                matter.append((title, document))
        # 番号付きの章の下の項目は、章の一部である。部の下の項目は、部の外にあるものとして扱う。
        _walk(children, numbered, matter, chapter_documents)


def _find_document(book: epub.EpubBook, href: str):
    """目次が指す文書。目次の href は、パスの書き方が文書の名前と違うことがある。"""
    wanted = posixpath.normpath(unquote(href))
    for item in book.get_items():
        name = item.get_name()
        if name == href or name == wanted or wanted.endswith("/" + name) or name.endswith("/" + wanted):
            return item
    return None
