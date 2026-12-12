"""ISBN から書名と形式を引く。

Open Library で引き、`9784` で始まる ISBN が見つからないときは、国立国会図書館サーチで引く。
送るのは ISBN だけである。引いた結果から使うのは、書名と形式だけである。通信できないとき
も、見つからなかったときと同じ None を返す（書名との一致は未確認になる）。
"""
from __future__ import annotations

import json
import urllib.request
import xml.etree.ElementTree as ET
from collections.abc import Callable
from dataclasses import dataclass
from http.client import HTTPException
from urllib.error import URLError

from extractor.sanitize import sanitize_extracted_text

OPEN_LIBRARY = "Open Library"
NDL = "国立国会図書館サーチ"

TIMEOUT_SECONDS = 10
# 書名と形式を引くだけなので、応答は小さい。上限を超えた応答は、引けなかったものとする。
MAX_RESPONSE_BYTES = 1024 ** 2
_USER_AGENT = "exocortex-catalog"


@dataclass(frozen=True)
class TitleRecord:
    title: str
    physical_format: str | None  # Open Library の physical_format。ないか、引いた先にないとき None
    source: str  # 引いた先


# ISBN を受け取り、見つかった書名と形式を返す。見つからないか、通信できないときは None。
TitleLookup = Callable[[str], "TitleRecord | None"]
Fetch = Callable[[str], "bytes | None"]


def fetch(url: str) -> bytes | None:
    """url の本文。見つからない、通信できない、上限を超えたときは None。"""
    request = urllib.request.Request(url, headers={"User-Agent": _USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            data: bytes = response.read(MAX_RESPONSE_BYTES + 1)
    except (OSError, URLError, HTTPException, ValueError):
        return None
    return None if len(data) > MAX_RESPONSE_BYTES else data


def online_title_lookup(isbn: str, *, fetch: Fetch = fetch) -> TitleRecord | None:
    record = _open_library(isbn, fetch)
    if record is None and isbn.startswith("9784"):
        record = _ndl(isbn, fetch)
    return record


def _open_library(isbn: str, fetch: Fetch) -> TitleRecord | None:
    data = fetch(f"https://openlibrary.org/isbn/{isbn}.json")
    if data is None:
        return None
    try:
        body = json.loads(data)
    except ValueError:
        return None
    title = _clean(body.get("title")) if isinstance(body, dict) else ""
    if not title:
        return None
    physical_format = body.get("physical_format")
    return TitleRecord(
        title, physical_format if isinstance(physical_format, str) else None, OPEN_LIBRARY
    )


def _ndl(isbn: str, fetch: Fetch) -> TitleRecord | None:
    data = fetch(f"https://ndlsearch.ndl.go.jp/api/opensearch?isbn={isbn}")
    if data is None:
        return None
    try:
        root = ET.fromstring(data)
    except ET.ParseError:
        return None
    for item in root.iter("item"):
        title = _clean(item.findtext("title"))
        if title:
            # 国立国会図書館サーチからは、形式を決められない。
            return TitleRecord(title, None, NDL)
    return None


def _clean(value: object) -> str:
    """引いた書名。不可視コードポイントを除き、1行に収める。"""
    if not isinstance(value, str):
        return ""
    return " ".join(sanitize_extracted_text(value)[0].split())
