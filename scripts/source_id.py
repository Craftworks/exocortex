"""書名の扱い。出典 ID の案を作り、書名どうしを比べる。

出典 ID の規則は spec/catalog.md の「出典 ID の付け方」にある。
"""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

_ORDINAL_WORDS = ("first", "second", "third", "fourth", "fifth", "sixth", "seventh",
                  "eighth", "ninth", "tenth", "eleventh", "twelfth", "thirteenth",
                  "fourteenth", "fifteenth", "sixteenth", "seventeenth", "eighteenth",
                  "nineteenth", "twentieth")
_QUALIFIER = (r"(?:(?:revised|updated|expanded|anniversary|international|global)"
              r"(?:\s+(?:and|&))?\s+)")
# 版の表記。番号を持つのは `2nd Edition` のような表記だけで、`20th Anniversary Edition`
# や `Revised Edition` は、版の表記だが版は分からない。
_EDITION = re.compile(
    rf"""\b(?:
        (?:(?P<number>\d+)(?:st|nd|rd|th)|(?P<word>{"|".join(_ORDINAL_WORDS)}))
        (?!\s+anniversary)\s+{_QUALIFIER}*
      | (?:\d+(?:st|nd|rd|th)\s+(?=anniversary))?{_QUALIFIER}+
    )(?:edition\b|ed\b\.?)
    # 書名の末尾の `, 2E` や `, 3/e`
    | ,\s*(?P<short>\d+)\s*/?e\s*$""",
    re.IGNORECASE | re.VERBOSE,
)
_APOSTROPHES = frozenset("'’‘ʼ＇")


@dataclass(frozen=True)
class Suggestion:
    source_id: str | None  # 書名を ASCII で書けないときは None
    edition: int | None  # 書名の版の表記から取った版。分からなければ None


def suggest_id(title: str) -> Suggestion:
    # `20th Anniversary Edition, 2nd Edition` のように、表記は2つ以上あることがある。
    numbers = (_edition_number(marker) for marker in _EDITION.finditer(title))
    edition = next((number for number in numbers if number), None)
    main_title = _EDITION.sub(" ", title).partition(":")[0]
    slug = _slug(main_title)
    if slug and edition and edition >= 2:
        slug = f"{slug}-{edition}e"
    return Suggestion(slug, edition)


def _edition_number(marker: re.Match) -> int | None:
    if marker["word"]:
        return _ORDINAL_WORDS.index(marker["word"].lower()) + 1
    number = marker["number"] or marker["short"]
    return int(number) if number else None


def _slug(title: str) -> str | None:
    kept = []
    for char in title:
        if char in _APOSTROPHES:
            continue
        category = unicodedata.category(char)
        if char.isascii() and char.isalnum():
            kept.append(char.lower())
        elif char.isspace() or category == "Pd":
            kept.append(" ")
        elif category[0] not in "PS":
            return None  # ASCII で書けない文字や数字
    return "-".join("".join(kept).split()) or None


def titles_match(a: str, b: str) -> bool:
    """正規化した書名の片方が、もう片方の先頭に一致するか（spec の「書名との一致」）。

    副題や版の表記があるかないかの違いを許す。
    """
    a, b = _normalize_title(a), _normalize_title(b)
    return bool(a and b) and (a.startswith(b) or b.startswith(a))


def _normalize_title(title: str) -> str:
    """NFKC で正規化して小文字にし、句読点、記号、アポストロフィ、空白を除く。"""
    return "".join(
        char for char in unicodedata.normalize("NFKC", title).lower()
        if char not in _APOSTROPHES and unicodedata.category(char)[0] not in "PSZC"
    )
