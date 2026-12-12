"""EPUB のメタデータ（OPF）を読む。"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from ebooklib import epub

from extractor.limits import time_limit
from extractor.sanitize import sanitize_extracted_text
from extractor.textize import TIME_LIMIT_SECONDS, reading_epub


@dataclass(frozen=True)
class Metadata:
    titles: list[str]
    authors: list[str]
    publishers: list[str]
    dates: list[str]
    languages: list[str]
    identifiers: list[str]
    # dc:creator のうち、役割が著者のもの。役割の書かれていないものも含める。
    book_authors: list[str]

    @property
    def language(self) -> str | None:
        return self.languages[0] if self.languages else None


def read_metadata(path: Path) -> Metadata:
    """EPUB でないか、読めないか、上限を超えたら ExtractError にする。"""
    with time_limit(TIME_LIMIT_SECONDS, "EPUB の読み込み"), reading_epub(path, str(path)):
        book = epub.read_epub(str(path))

    def values(name: str) -> list[str]:
        cleaned = (
            " ".join(sanitize_extracted_text(value or "")[0].split())
            for value, _ in book.get_metadata("DC", name)
        )
        # ebooklib は、同じ識別子を2回返すことがある。
        return list(dict.fromkeys(value for value in cleaned if value))

    return Metadata(
        book_authors=_book_authors(book),
        titles=values("title"), authors=values("creator"), publishers=values("publisher"),
        dates=values("date"), languages=values("language"), identifiers=values("identifier"),
    )


_OPF_ROLE = "{http://www.idpf.org/2007/opf}role"
_AUTHOR_ROLE = "aut"


def _book_authors(book: epub.EpubBook) -> list[str]:
    """役割が著者（aut）か、役割の書かれていない dc:creator。役割は、EPUB 3 の refines と、
    EPUB 2 の opf:role の両方から読む。"""
    roles: dict[str, list[str]] = {}
    for value, attrs in book.get_metadata("OPF", "meta"):
        if attrs.get("property") == "role" and attrs.get("refines", "").startswith("#"):
            roles.setdefault(attrs["refines"][1:], []).append((value or "").strip())
    names = []
    for value, attrs in book.get_metadata("DC", "creator"):
        declared = roles.get(attrs.get("id", ""), []) + ([attrs[_OPF_ROLE]] if _OPF_ROLE in attrs else [])
        if declared and _AUTHOR_ROLE not in declared:
            continue
        name = " ".join(sanitize_extracted_text(value or "")[0].split())
        if name:
            names.append(name)
    return list(dict.fromkeys(names))
