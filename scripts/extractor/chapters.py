"""章の切り分け。目録の目次と、全文テキストの見出しの行を照合する。

見出しと同じ行は、本文のほかに目次ページや章末の注にも現れる。そこで、次の
2つの手がかりで本文の見出しを選ぶ。

1. 見出しの形。「Chapter N」（日本語は「第N章」）で始まる行が章の半分より多くで
   見つかるなら、番号だけの行や見出しだけの行は章の始まりにしない
2. 後に続く本文の量。目次の順を守る行の並びのうち、次の見出しらしい行までの
   本文が、合わせて最も多くなる並びを選ぶ

番号のない項目（Summary や Conclusion など）は、章の中の節と同じ名前のことがある。
本物は後ろにあるので、次の見出しより手前にある同じ名前の行のうち、最後の行を選ぶ。

索引は目次に載らないことがある。目次で最後の章の後ろに区切りの項目がないときは、最後の
章の中で索引の見出しを探し、その手前で章を終える。本文にも Index の行は出るので、
後に続く行の多くが「語とページ番号」の形のときだけ、索引の始まりとみなす。

節は公開する citations に載るので、章より厳しく見つける。章のように本文の量で
選ばず、見出しかもしれない行が章に1つだけのときに見出しとする。別の節の名前と
続けて並ぶ行は、節の一覧とみなして数えない。見出しと目次の違いとして無視するのは、
字形と空白と大文字小文字だけである。節の範囲は、次に見つかる見出しが目次で次の節の
ときと、目次で最後の節の後ろに見出しがないときだけ決まる。
"""
from __future__ import annotations

import itertools
import re
import unicodedata
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass
from enum import IntEnum

from extractor.toc import TocItem

# 見出しが、本文で折り返されて分かれうる行数。
MAX_TITLE_LINES = 3

# 目次にない索引の見出し。比べる形にそろえ、空白を除いて比べる。
INDEX_HEADINGS = ("index", "索引")
# 索引の見出しの後ろで、索引の項目の形かを見る空行でない行の数。
INDEX_SAMPLE_LINES = 20
# そのうち、索引の項目か見出し文字の行が占める割合の下限。親の語（ページ番号の
# ない行）が間に入るので、すべては求めない。
INDEX_MIN_SHARE = 0.6
# 索引の項目が少なくともいくつあれば、索引とみなすか。
INDEX_MIN_ENTRIES = 3
# 索引の項目。語の後に、ページ番号かその範囲が1つ以上続く。語とページ番号の間は、
# 読点かリーダー（… は比べる形で ... になる）。空白だけで区切るのは日本語の語の
# 後ろに限る。英語の「Step 1」のような地の文や表の行を、項目と取り違えないためである。
_PAGE = r"\d+(?: ?[-~〜] ?\d+)?"
_INDEX_ENTRY = re.compile(rf".*(?:\D[,、] ?|\D\.{{2,}} ?|[^\x00-\x7f] ){_PAGE}(?:[,、] ?{_PAGE})*")


@dataclass(frozen=True)
class Section:
    title: str  # 目次に書かれたとおりの見出し
    lines: tuple[int, int]  # 見出しの行から節の終わりまで。章の lines と同じ数え方


@dataclass(frozen=True)
class Chapter:
    ref: str  # 章の指し方。番号か、番号のない章の見出し
    lines: tuple[int, int]  # 全文テキストの行。両端を含み、1から数える
    has_sections: bool = False  # 目次に節があるか
    sections: tuple[Section, ...] = ()  # 本文で範囲が決まった節

    def section_of(self, lines: tuple[int, int]) -> str | None:
        """lines の全体が1つの節に入るなら、その節の見出し。"""
        first, last = lines
        return next(
            (s.title for s in self.sections if s.lines[0] <= first and last <= s.lines[1]), None
        )


@dataclass(frozen=True)
class ChapterSplit:
    chapters: list[Chapter]
    unread: list[str]  # 本文で見つからないか、見出しのほかに本文がない章


class _Form(IntEnum):
    """章の見出しの形。値が小さいほど、章の始まりだと確かに分かる。"""

    CHAPTER_WORD = 1  # 「Chapter 1」「第1章」で始まる
    NUMBER = 2  # 「1 Introduction」のように番号で始まる
    TITLE = 3  # 見出しの文字列だけ


@dataclass(frozen=True)
class _Heading:
    item: int  # 目次の何番目の項目か
    start: int  # 見出しの最初の行（0から数える）
    stop: int  # 見出しの次の行


def split_chapters(lines: list[str], toc: list[TocItem]) -> ChapterSplit:
    normalized = [_normalize(line) for line in lines]
    numbered = sum(item.number is not None for item in toc)
    for loosest in _Form:
        found = _find_headings(normalized, toc, loosest)
        headings = _align(normalized, found)
        if 2 * sum(toc[h.item].number is not None for h in headings) > numbered:
            break
    headings = _defer_boundaries(headings, found, toc, len(lines))

    chapters = []
    read = set()
    ends = [h.start for h in headings[1:]] + [len(lines)]
    if headings and toc[-1].chapter is not None:
        # 目次で最後の章の後ろに区切りの項目がないと、目次に載らない索引が最後の章に入る。
        ends[-1] = _find_index(normalized, headings[-1].stop, ends[-1])
    for heading, end in zip(headings, ends):
        item = toc[heading.item]
        ref = item.chapter
        if ref is None:
            continue
        while end > heading.stop and not normalized[end - 1]:
            end -= 1
        if end > heading.stop:
            sections = _find_sections(normalized[:end], heading.stop, item.sections)
            chapters.append(
                Chapter(ref, (heading.start + 1, end), bool(item.sections), sections)
            )
            read.add(heading.item)
    unread = [
        item.chapter for index, item in enumerate(toc)
        if item.chapter is not None and index not in read
    ]
    return ChapterSplit(chapters, unread)


def _find_index(lines: list[str], start: int, end: int) -> int:
    """start から end の手前までに索引が始まるなら、その見出しの行。なければ end。"""
    headings = [at for at in range(start, end) if _unspaced(lines[at]) in INDEX_HEADINGS]
    # 見出しごとに、次の見出しの手前までの行で決める。本文の Index の行が索引の
    # すぐ手前にあっても、索引の項目を数えないようにする。
    for at, stop in zip(headings, [*headings[1:], end]):
        sample = [line for line in lines[at + 1:stop] if line][:INDEX_SAMPLE_LINES]
        entries = sum(bool(_INDEX_ENTRY.fullmatch(line)) for line in sample)
        letter_lines = sum(len(line) == 1 and line.isalpha() for line in sample)
        share = (entries + letter_lines) / len(sample) if sample else 0
        if entries >= INDEX_MIN_ENTRIES and share >= INDEX_MIN_SHARE:
            return at
    return end


def _find_sections(lines: list[str], start: int, titles: tuple[str, ...]) -> tuple[Section, ...]:
    """start から lines の終わりまでの章の本文で、範囲の決まる節を返す。"""
    headings = _unique_section_headings(lines, start, titles)
    sections = []
    for heading, following in zip(headings, [*headings[1:], None]):
        if following is None and heading.item == len(titles) - 1:
            end = len(lines)
        elif following is not None and following.item == heading.item + 1:
            end = following.start
        else:
            continue
        sections.append(Section(titles[heading.item], (heading.start + 1, end)))
    return tuple(sections)


def _unique_section_headings(
    lines: list[str], start: int, titles: tuple[str, ...]
) -> list[_Heading]:
    """節の見出しだと言える行を、行の順に返す。"""
    keys = [_unspaced(_normalize(title)) for title in titles]
    found = [
        _Heading(index, at, at + length)
        for at in range(start, len(lines)) if lines[at]
        for index, key in enumerate(keys)
        if (length := _title_length(lines, at, key, _unspaced))
    ]
    # 間に空行しかない2つは、続けて並んでいる。
    following = {h: next((i for i in range(h.stop, len(lines)) if lines[i]), None) for h in found}
    listed = {
        heading
        for a in found for b in found if following[a] == b.start
        for heading in (a, b)
    }
    candidates = [h for h in found if h not in listed]
    count = Counter(h.item for h in candidates)
    return [h for h in candidates if count[h.item] == 1]


def _find_headings(lines: list[str], toc: list[TocItem], loosest: _Form) -> list[_Heading]:
    """見出しらしい行を、行の順に返す。章の見出しは、loosest までの形を認める。"""
    headings = []
    for start, line in enumerate(lines):
        if not line:
            continue
        for index, item in enumerate(toc):
            length = _heading_length(lines, start, item, loosest)
            if length:
                headings.append(_Heading(index, start, start + length))
    return headings


def _heading_length(lines: list[str], start: int, item: TocItem, loosest: _Form) -> int:
    """start の行から item の見出しが始まるなら、見出しの行数を返す。そうでなければ 0。"""
    line = lines[start]
    title = _squash(_normalize(item.title))
    number = item.number
    if number is None:
        return _title_length(lines, start, title)

    if line in (f"chapter {number}", f"第{number}章", f"第 {number} 章"):
        # 題が目録と違っても、「Chapter N」の行は章の始まりとみなす。
        return 1 + _title_length(lines, start + 1, title)
    patterns = [rf"(?:chapter {number}(?!\d) ?[.:-]?|第 ?{number} ?章 ?:?) ?(.+)"]
    if loosest >= _Form.NUMBER:
        patterns.append(rf"{number}(?:[.:] ?| )(.+)")
        if line == number:
            length = _title_length(lines, start + 1, title)
            if length:
                return 1 + length
    for pattern in patterns:
        match = re.fullmatch(pattern, line)
        if match and _squash(match.group(1)) == title:
            return 1
    return _title_length(lines, start, title) if loosest >= _Form.TITLE else 0


def _title_length(
    lines: list[str], start: int, title: str, squash: Callable[[str], str] | None = None
) -> int:
    """start の行から title が書かれているなら、その行数を返す。そうでなければ 0。

    行は squash にかけて比べる。title には、同じものをかけてから渡す。
    """
    squash = squash or _squash
    joined = ""
    for length, line in enumerate(lines[start:start + MAX_TITLE_LINES], 1):
        if not line:
            break
        joined += squash(line)
        if joined == title:
            return length
    return 0


def _align(lines: list[str], headings: list[_Heading]) -> list[_Heading]:
    """目次の順に並び、重ならない見出しの並びのうち、本文が最も多く続くものを返す。"""
    if not headings:
        return []
    chars_before = list(itertools.accumulate((len(line) for line in lines), initial=0))
    totals: list[int] = []
    previous: list[int | None] = []
    following = 0
    for i, heading in enumerate(headings):
        while following < len(headings) and headings[following].start < heading.stop:
            following += 1
        until = headings[following].start if following < len(headings) else len(lines)
        weight = chars_before[until] - chars_before[heading.stop] + 1
        best = None
        for j in range(i):
            if headings[j].item < heading.item and headings[j].stop <= heading.start:
                if best is None or totals[j] > totals[best]:
                    best = j
        totals.append(weight + (0 if best is None else totals[best]))
        previous.append(best)

    chosen = []
    at: int | None = max(range(len(headings)), key=totals.__getitem__)
    while at is not None:
        chosen.append(headings[at])
        at = previous[at]
    return chosen[::-1]


def _defer_boundaries(
    chosen: list[_Heading], found: list[_Heading], toc: list[TocItem], end: int
) -> list[_Heading]:
    """番号のない項目を、次の見出しより手前にある、同じ項目の最後の行に移す。"""
    deferred = []
    stops = [h.start for h in chosen[1:]] + [end]
    for heading, stop in zip(chosen, stops):
        if toc[heading.item].number is None:
            heading = [
                h for h in found
                if h.item == heading.item and heading.start <= h.start and h.stop <= stop
            ][-1]
        deferred.append(heading)
    return deferred


_QUOTES_AND_DASHES = str.maketrans("‘’ʼ“”‐‑‒–—―", "'''\"\"------")


def _normalize(text: str) -> str:
    """見出しを比べる形。字形と空白と大文字小文字の違いを無視する。"""
    text = unicodedata.normalize("NFKC", text).translate(_QUOTES_AND_DASHES)
    return " ".join(text.split()).casefold()


def _unspaced(text: str) -> str:
    """見出しの折り返し方が目録と違っても比べられる形にする。記号は残す。"""
    return text.replace(" ", "")


def _squash(text: str) -> str:
    """見出しの折り返し方と区切りの記号が目録と違っても比べられる形にする。"""
    return re.sub(r"[ .:-]", "", text)
