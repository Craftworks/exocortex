"""目録（catalog/books/<出典ID>.md）の本文を組み立てる。形式は spec/catalog.md にある。"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from datetime import date

from epub_metadata import Metadata
from epub_toc import TocEntry
from isbn_resolution import Resolved, describe
from source_id import suggest_id

UNCONFIRMED = "未確認"


@dataclass(frozen=True)
class Bibliography:
    """EPUB のメタデータから取れた、版の書誌情報。取れなかった項目は None。"""

    lang: str
    edition: int | None
    title: str | None
    authors: list[str] | None
    publisher: str | None
    year: int | None


def read_bibliography(metadata: Metadata, lang: str) -> Bibliography:
    title = metadata.titles[0] if metadata.titles else None
    year = re.match(r"\s*(\d{4})", metadata.dates[0]) if metadata.dates else None
    return Bibliography(
        lang=lang,
        edition=suggest_id(title).edition if title else None,
        title=title,
        authors=metadata.book_authors or None,
        publisher=metadata.publishers[0] if metadata.publishers else None,
        year=int(year[1]) if year else None,
    )


def render_catalog(
    source_id: str, bibliography: Bibliography, toc: list[TocEntry], today: date,
    isbns: list[Resolved], other_identifiers: list[str], summary: str | None = None,
) -> str:
    b = bibliography
    heading = b.title if b.title is not None else source_id
    return (
        "---\n"
        f"id: {source_id}\n"
        "status: undecided\n"
        f"confirmed_on: {today.isoformat()}\n"
        "editions:\n"
        f"  - lang: {b.lang}\n"
        f"    edition: {_scalar(b.edition)}\n"
        f"    title: {_scalar(b.title)}\n"
        f"    authors: {_scalar(b.authors)}\n"
        f"    publisher: {_scalar(b.publisher)}\n"
        f"    year: {_scalar(b.year)}\n"
        "    reference: true\n"
        f"{_formats(isbns)}"
        "---\n\n"
        f"# {heading}\n\n"
        f"## 概要\n\n{summary or '未記入'}\n\n"
        "## 判定\n\n未判定\n\n"
        f"## 書誌メモ\n\n{_bibliography_memo(b, toc, today, isbns, other_identifiers)}\n\n"
        f"## 目次 ({b.lang})\n\n{_toc_intro(b)}\n\n{_toc_list(toc)}"
    )


def _formats(isbns: list[Resolved]) -> str:
    entries = [r for r in isbns if r.in_formats]
    if not entries:
        return "    formats: []\n"
    return "    formats:\n" + "".join(
        f"      - format: {r.format}\n        isbn: {_scalar(r.isbn)}\n" for r in entries
    )


def _bibliography_memo(
    b: Bibliography, toc: list[TocEntry], today: date,
    isbns: list[Resolved], other_identifiers: list[str],
) -> str:
    lines = [f"書誌情報は{today.isoformat()}に、EPUB のメタデータから写した。"]
    missing = [
        name for name, value in (
            ("edition", b.edition), ("title", b.title), ("authors", b.authors),
            ("publisher", b.publisher), ("year", b.year),
        ) if value is None
    ]
    if missing:
        lines.append(f"{UNCONFIRMED}の項目：{'、'.join(missing)}（EPUB のメタデータから取れなかった）。")
    if b.edition is None:
        lines.append("edition を null にした理由：書名に版の表記がない（英語の表記だけを読む）。")
    if not toc:
        lines.append(f"目次は{UNCONFIRMED}。EPUB の目次（nav か toc.ncx）に項目がなかった。")
    if isbns:
        lines.extend(describe(r) for r in isbns)
    else:
        lines.append("ISBN は、メタデータにも前付けと後付けの本文にも見つからなかったので、"
                     "formats は空にした。")
    if other_identifiers:
        lines.append(f"ISBN でない識別子：{'、'.join(other_identifiers)}。")
    return "\n".join(lines)


def _toc_list(toc: list[TocEntry]) -> str:
    return "".join(f"{'  ' * entry.depth}- {entry.title}\n" for entry in toc)


_LANGUAGE_NAMES = {"en": "英語", "ja": "日本語"}


def _toc_intro(b: Bibliography) -> str:
    """目次の節の最初の段落。何から写したかを書く。"""
    edition = f"第{b.edition}版" if b.edition is not None else "（版は未確認）"
    publisher = b.publisher or "出版社未確認"
    year = b.year if b.year is not None else "年未確認"
    return (
        f"{_LANGUAGE_NAMES[b.lang]}{edition}（{publisher}, {year}）の EPUB の目次から、"
        "機械で写した。印刷版の目次とは照合していない。"
    )


def _scalar(value: object) -> str:
    """YAML の値の書き方。JSON の文字列と一覧は、YAML でも同じ意味になる。"""
    return "null" if value is None else json.dumps(value, ensure_ascii=False)
