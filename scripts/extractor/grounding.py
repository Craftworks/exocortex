"""接地検証。照合に使う句（anchors）が、原典の全文テキストの章にあるかを調べる。

章の行をつないで正規化した文字列の中から句を探すので、行をまたぐ句も見つかる。
英数字の句は、語の途中には一致させない（「port」は「report」にない）。
探すのは章の行範囲の中だけで、前付けや後付けは見ない。
"""
from __future__ import annotations

import bisect
from dataclasses import dataclass

from extractor.chapters import Chapter
from extractor.normalize import line_break, normalize, splits_word

# 照合の結果。
VERDICTS = ("supported", "wrong_chapter", "unfound")
SUPPORTED, WRONG_CHAPTER, UNFOUND = VERDICTS


@dataclass(frozen=True)
class Verdict:
    verdict: str  # VERDICTS のどれか
    lines: tuple[int, int] | None = None  # supported のときの行範囲。両端を含み、1から数える
    reason: str | None = None  # supported でないときの理由。原典の文は含めない
    # supported のときに、lines を決めた句ごとの行範囲
    spans: tuple[tuple[int, int], ...] = ()


class _ChapterText:
    """章の行をつないで正規化した文字列と、文字の位置から行番号への対応。"""

    def __init__(self, chapter: Chapter, lines: list[str]):
        self.text = ""
        self._offsets: list[int] = []  # 各行が text のどこから始まるか
        self._numbers: list[int] = []  # その行の行番号
        first, last = chapter.lines
        for number in range(first, last + 1):
            # 行ごとに正規化してつないでも、章全体をまとめて正規化した結果と同じになる。
            line = normalize(lines[number - 1])
            if not line:
                continue
            head, separator = line_break(self.text, line)
            self.text = head + separator
            self._offsets.append(len(self.text))
            self._numbers.append(number)
            self.text += line

    def occurrences(self, phrase: str) -> list[tuple[int, int]]:
        """phrase が語として現れる場所を、(最初の行, 最後の行) の一覧で返す。"""
        found = []
        at = self.text.find(phrase)
        while at >= 0:
            end = at + len(phrase)
            if not (splits_word(self.text[max(at - 1, 0):at], phrase[0])
                    or splits_word(phrase[-1], self.text[end:end + 1])):
                found.append((self._line_at(at), self._line_at(end - 1)))
            at = self.text.find(phrase, at + 1)
        return found

    def _line_at(self, offset: int) -> int:
        return self._numbers[bisect.bisect_right(self._offsets, offset) - 1]


class Grounder:
    def __init__(self, chapters: list[Chapter], lines: list[str]):
        self._chapters = {c.ref: _ChapterText(c, lines) for c in chapters}

    def verify(self, ref: str, anchors: list[str]) -> Verdict:
        """anchors のすべてを、章 ref の中から探す。"""
        phrases = [normalize(anchor) for anchor in anchors]
        found = [self._chapters[ref].occurrences(phrase) for phrase in phrases]
        if all(found):
            lines, spans = _smallest_range(found)
            return Verdict(SUPPORTED, lines=lines, spans=spans)

        elsewhere: list[str] = []
        for index, (phrase, here) in enumerate(zip(phrases, found), 1):
            if here:
                continue
            others = [r for r, text in self._chapters.items()
                      if r != ref and text.occurrences(phrase)]
            if not others:
                return Verdict(UNFOUND, reason=f"anchors の {index} 番目が、どの章にもない")
            elsewhere.extend(r for r in others if r not in elsewhere)
        return Verdict(
            WRONG_CHAPTER,
            reason=f"章 {ref} にない句が、章 {'、'.join(elsewhere)} にある",
        )


def _smallest_range(found: list[list[tuple[int, int]]]):
    """句ごとの出現を1つ以上含む行範囲のうち、行数が最も少ないもの。同じなら前のもの。

    (行範囲, その範囲を決めた句ごとの出現) を返す。
    """
    best: tuple[tuple[int, int], tuple[tuple[int, int], ...]] | None = None
    for start in sorted({first for places in found for first, _ in places}):
        chosen = []
        for places in found:
            # places は最初の行の順に並び、最後の行も同じ順に増える。
            at = bisect.bisect_left(places, (start, 0))
            if at == len(places):
                break  # これより後ろから始まる範囲には、この句がない
            chosen.append(places[at])
        if len(chosen) < len(found):
            break
        end = max(last for _, last in chosen)
        if best is None or end - start < best[0][1] - best[0][0]:
            best = ((start, end), tuple(chosen))
    assert best is not None
    return best
