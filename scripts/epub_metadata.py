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
        titles=values("title"), authors=values("creator"), publishers=values("publisher"),
        dates=values("date"), languages=values("language"), identifiers=values("identifier"),
    )
