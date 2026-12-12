"""決まった結果を返す、書名を引く部品の偽物。

本物（scripts/title_lookup.py の online_title_lookup）と同じ位置に差す。
ネットワークを使わずに、書名との一致の流れ全体を確かめるために使う。
"""
from __future__ import annotations

from title_lookup import TitleRecord

OPEN_LIBRARY = "Open Library"
NDL = "国立国会図書館サーチ"


def record(title: str, physical_format: str | None = "Paperback", source: str = OPEN_LIBRARY):
    return TitleRecord(title, physical_format, source)


class FakeTitleLookup:
    """ISBN ごとの結果を返す。載せていない ISBN は、見つからなかったものとする。"""

    def __init__(self, records: dict[str, TitleRecord] | None = None):
        self.records = records or {}
        self.calls: list[str] = []

    def __call__(self, isbn: str) -> TitleRecord | None:
        self.calls.append(isbn)
        return self.records.get(isbn)
