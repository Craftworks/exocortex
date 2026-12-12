"""文字列から ISBN を探す。チェックディジットの通るものだけを、13桁にそろえて返す。"""
from __future__ import annotations

import re
import unicodedata

# 数字とハイフンの並び。前後に英数字やハイフンが続くものは、ISBN の表記でないとみなす
# （UUID や、長い数字の一部を拾わないため）。
_CANDIDATE = re.compile(r"(?<![0-9A-Za-z-])[0-9][0-9-]{8,16}[0-9Xx](?![0-9A-Za-z-])")
# `ISBN978-4-...` のように、ラベルと数字が続けて書かれることがある。ラベルは空白に替える。
# `ISBN 1301234567` の `13` は ISBN の先頭なので、数字が続く `10` と `13` はラベルに含めない。
_LABEL = re.compile(r"isbn(?:[- ]?1[03](?!\d))?\s*[:：]?", re.IGNORECASE)


def find_isbns(text: str) -> list[str]:
    """text に現れる ISBN を、現れた順に、重複を除いて返す。ISBN-10 は13桁にそろえる。"""
    normalized = unicodedata.normalize("NFKC", text)
    normalized = "".join("-" if unicodedata.category(c) == "Pd" else c for c in normalized)
    normalized = _LABEL.sub(" ", normalized)
    found = (_to_isbn13(m[0].replace("-", "").upper()) for m in _CANDIDATE.finditer(normalized))
    return list(dict.fromkeys(isbn for isbn in found if isbn))


def _to_isbn13(digits: str) -> str | None:
    if len(digits) == 10 and re.fullmatch(r"\d{9}[\dX]", digits):
        if _isbn10_check(digits[:9]) != digits[9]:
            return None
        body = "978" + digits[:9]
        return body + _isbn13_check(body)
    if len(digits) == 13 and digits.isdigit() and digits.startswith(("978", "979")):
        return digits if _isbn13_check(digits[:12]) == digits[12] else None
    return None


def _isbn10_check(nine: str) -> str:
    remainder = -sum((10 - i) * int(d) for i, d in enumerate(nine)) % 11
    return "X" if remainder == 10 else str(remainder)


def _isbn13_check(twelve: str) -> str:
    total = sum(int(d) * (3 if i % 2 else 1) for i, d in enumerate(twelve))
    return str(-total % 10)
