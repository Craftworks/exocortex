"""EPUB のメタデータ（OPF）を読む。"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from ebooklib import epub

from extractor.errors import ExtractError
from extractor.limits import time_limit
from extractor.sanitize import sanitize_extracted_text
from extractor.textize import TIME_LIMIT_SECONDS, check_size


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
    with time_limit(TIME_LIMIT_SECONDS, "EPUB の読み込み"):
        try:
            check_size(path, str(path))
            book = epub.read_epub(str(path))
        except ExtractError:
            raise
        except Exception as e:
            # 例外のメッセージには原典の中身が混じりうるので、種類だけを出す。
            raise ExtractError(f"{path} を EPUB として読めない（{type(e).__name__}）") from e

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
