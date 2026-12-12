"""見つけた ISBN が、この書籍のものかを、引いた書名との一致で確かめる。

結果ごとの扱い（`formats` に入れるか、書誌メモに何を書くか）は spec/catalog-command.md の
「書名との一致」にある。
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from epub_isbn import FoundIsbn
from source_id import titles_match
from title_lookup import TitleLookup, TitleRecord

# Open Library の physical_format のうち、紙の形式とみなす語。小文字で比べる。
_PRINT_WORDS = ("paperback", "hardcover", "hardback", "binding", "spiral", "board book")
_EBOOK_WORDS = ("ebook", "e-book")


class Outcome(Enum):
    MATCH = "一致"
    MISMATCH = "不一致"
    UNCONFIRMED = "未確認"


@dataclass(frozen=True)
class Resolved:
    isbn: str
    places: tuple[str, ...]
    outcome: Outcome
    record: TitleRecord | None  # 引いた結果。見つからないか、通信できないときは None
    format: str  # print、ebook、unknown

    @property
    def in_formats(self) -> bool:
        return self.outcome is not Outcome.MISMATCH


def resolve_isbns(
    found: list[FoundIsbn], title: str | None, lookup: TitleLookup
) -> list[Resolved]:
    return [_resolve(item, title, lookup) for item in found]


def _resolve(item: FoundIsbn, title: str | None, lookup: TitleLookup) -> Resolved:
    record = lookup(item.isbn)
    if record is None or not title:
        outcome = Outcome.UNCONFIRMED
    elif titles_match(title, record.title):
        outcome = Outcome.MATCH
    else:
        outcome = Outcome.MISMATCH
    return Resolved(item.isbn, item.places, outcome, record, format_of(record))


def format_of(record: TitleRecord | None) -> str:
    """physical_format から決める。決まらないときと、国立国会図書館サーチで引いたときは unknown。"""
    physical = ((record.physical_format if record else None) or "").lower()
    if any(word in physical for word in _EBOOK_WORDS):
        return "ebook"
    if any(word in physical for word in _PRINT_WORDS):
        return "print"
    return "unknown"


def describe(resolved: Resolved) -> str:
    """書誌メモと、--suggest-id の表示に使う、1件の説明。"""
    head = f"ISBN {resolved.isbn}（{'、'.join(resolved.places)}で見つけた）"
    record = resolved.record
    if resolved.outcome is Outcome.MATCH and record:
        return f"{head}：書名が一致した。{record.source}で引いた書名「{record.title}」。"
    if resolved.outcome is Outcome.MISMATCH and record:
        return (f"{head}：書名が一致しなかったので、formats に入れていない。"
                f"{record.source}で引いた書名「{record.title}」。")
    return f"{head}：書名との一致は未確認（引いた書名がない）。"
