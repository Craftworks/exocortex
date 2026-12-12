"""EPUB の目次（nav か toc.ncx）を、目録に写せる深さまで読む。

部、章、節（章のすぐ下の項目）までを残し、それより深い項目は捨てる。見出しは、
書いてあるとおりに写す。取捨はしない（`Cover Page` なども残す）。
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from ebooklib import epub

from extractor.limits import time_limit
from extractor.sanitize import sanitize_extracted_text
from extractor.textize import TIME_LIMIT_SECONDS, reading_epub

_NUMBER_WORDS = ("one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|"
                 "fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty")
# 部を示す見出し。`Part I`、`Part 1: ...`、`Part Two`、`第1部`、`第一部`。
_PART = re.compile(
    rf"\s*(?:part\s+(?:\d+|[ivxlcdm]+|{_NUMBER_WORDS})\b|第\s*[0-9０-９一二三四五六七八九十百]+\s*部)",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class TocEntry:
    title: str
    depth: int  # 0 が最上位。目録の入れ子の深さと同じ


@dataclass
class _Node:
    title: str
    children: list[_Node] = field(default_factory=list)


def read_toc(path: Path) -> list[TocEntry]:
    """EPUB でないか、読めないか、上限を超えたら ExtractError にする。"""
    with time_limit(TIME_LIMIT_SECONDS, "EPUB の目次の読み込み"), reading_epub(path, str(path)):
        book = epub.read_epub(str(path))
        nodes = _nodes(book.toc)
    entries: list[TocEntry] = []
    _copy_chapters(nodes, 0, False, entries)
    return entries


def _nodes(items) -> list[_Node]:
    """ebooklib の目次（Link か、(Section, 子の一覧) の組）を、見出しと子の木にする。"""
    nodes = []
    for item in items:
        children_items = []
        if isinstance(item, tuple):
            item, children_items = item[0], item[1]
        title = _one_line(sanitize_extracted_text(getattr(item, "title", "") or "")[0])
        nodes.append(_Node(title, _nodes(children_items)))
    return nodes


def _one_line(text: str) -> str:
    """リストの1行に収めるために、改行とタブだけを空白1つにする。ほかの空白は書かれたとおりに残す。"""
    return re.sub(r"[\r\n\t]+", " ", text).strip()


def _copy_chapters(
    nodes: list[_Node], depth: int, in_part: bool, entries: list[TocEntry]
) -> None:
    """章の並びを写す。部の下の章は、1段深く写す。"""
    for node in nodes:
        if not node.title:
            _copy_chapters(node.children, depth, in_part, entries)
            continue
        entries.append(TocEntry(node.title, depth))
        if node.children and not in_part and _PART.match(node.title):
            _copy_chapters(node.children, depth + 1, True, entries)
        else:
            # 章の直下の項目は節である。節の下は写さない。
            entries.extend(TocEntry(child.title, depth + 1) for child in node.children if child.title)
