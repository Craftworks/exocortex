"""判定の前に機械処理で行う、重複の除去と、スラッグの形式と一意性の確認。

候補は、chapter、claim、slug を持つ辞書で、章の順に並んでいる。どちらの関数も、
残す候補の一覧と、(落とす候補, 理由) の一覧を返す。先に現れた候補を残す。
"""
from __future__ import annotations

import re

from extractor.normalize import normalize

# 候補を上のモデルに回す印。
MARKS = ("low_confidence", "conflict")

# 主張 ID のスラッグの形。小文字の英数字の語を、1つのハイフンでつなぐ。
_SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def drop_duplicates(candidates: list[dict]) -> tuple[list[dict], list[tuple[dict, str]]]:
    """主張の文が同じ候補を除く。違いが大文字小文字、空白、文末の句点だけなら同じとする。

    似ているだけの文は除かない。否定や数の違いは数文字で、判断が逆になりうる。
    除いた候補の確信度と対立の印は、残す候補に移す。判定を回すモデルが変わらないようにする。
    """
    kept: list[dict] = []
    dropped: list[tuple[dict, str]] = []
    first_of: dict[str, dict] = {}
    for candidate in candidates:
        key = normalize(candidate["claim"]).rstrip(".。． ")
        first = first_of.setdefault(key, candidate)
        if first is candidate:
            kept.append(candidate)
        else:
            for mark in MARKS:
                if candidate.get(mark):
                    first[mark] = True
            reason = f"章 {first['chapter']} の候補 {first['slug']} と、主張の文が同じ"
            dropped.append((candidate, reason))
    return kept, dropped


def check_slugs(candidates: list[dict]) -> tuple[list[dict], list[tuple[dict, str]]]:
    """スラッグが主張 ID に使える形で、出典の中で一意の候補だけを残す。"""
    kept: list[dict] = []
    dropped: list[tuple[dict, str]] = []
    chapter_of: dict[str, str] = {}
    for candidate in candidates:
        slug = candidate["slug"]
        if not _SLUG.fullmatch(slug):
            dropped.append((candidate, "スラッグが、小文字の英数字をハイフンでつないだ形ではない"))
        elif slug in chapter_of:
            dropped.append((candidate, f"スラッグが、章 {chapter_of[slug]} の候補と同じ"))
        else:
            chapter_of[slug] = candidate["chapter"]
            kept.append(candidate)
    return kept, dropped
