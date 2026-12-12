"""目録の目次を読み、章と、章の範囲を区切る項目に分ける。

章の指し方は spec/catalog.md の「章と節の指し方」に従う。章として読むのは、番号の
ある項目と、参照の正本の版の `extra_chapters` に書いた番号のない項目である。ほかの
番号のない項目（Preface、Index、部の見出しなど）は章にせず、章の範囲の区切りにする。
章の直下の項目は節として、書かれたとおりに章に添える。
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field, replace
from pathlib import Path

from extractor.errors import ExtractError
from extractor.frontmatter import read_reference_edition

_NUMBERED = re.compile(
    r"(?:chapter\s+(\d+)\s*[.:：]?\s*|第\s*(\d+)\s*章\s*[.:：]?\s*|(\d+)(?:[.:]\s+|：\s*|\s+))(\S.*)",
    re.IGNORECASE,
)


def is_numbered(title: str) -> bool:
    """目次の見出しが、番号のある章の書き方か。"""
    return _NUMBERED.fullmatch(title) is not None


@dataclass(frozen=True)
class TocItem:
    number: str | None  # 章の番号。番号のない項目は None
    title: str  # 番号と区切りを除いた見出し
    chapter: str | None  # 章として読むときの指し方。読まない項目は None
    sections: tuple[str, ...] = ()  # 直下の節の見出し。目次に書かれたとおり


@dataclass
class _Node:
    item: TocItem
    text: str  # 目次に書かれたとおりの項目
    children: list[_Node] = field(default_factory=list)

    def has_chapter(self) -> bool:
        return self.item.number is not None or any(c.has_chapter() for c in self.children)


def read_toc(catalog_path: Path) -> list[TocItem]:
    """参照の正本の版の目次から、章と区切りの項目を、目次の順に返す。"""
    lines = catalog_path.read_text(encoding="utf-8").split("\n")
    # 版を持たない出典（標準など）は、言語を分けない「目次」の節を読む。
    edition = read_reference_edition(catalog_path)
    nodes = _parse_list(_toc_section(lines, edition.get("lang")))
    items = _read_extra_chapters(_flatten(nodes), edition, catalog_path.name)
    if not any(item.chapter is not None for item in items):
        raise ExtractError(
            f"目録の {catalog_path.name} の目次に、番号の付いた章も extra_chapters の章もない"
        )
    return items


def _read_extra_chapters(
    items: list[tuple[TocItem, bool]], edition: dict[str, str], name: str
) -> list[TocItem]:
    """`extra_chapters` に書いた項目を、章として読む項目にする。"""
    titles = _extra_chapter_titles(edition, name)
    # 章にできるのは、番号がなく、章を束ねてもいない項目だけである。
    allowed = {item.title for item, is_part in items if item.number is None and not is_part}
    unknown = [title for title in titles if title not in allowed]
    if unknown:
        raise ExtractError(
            f"目録の {name} の extra_chapters にある {'、'.join(unknown)} は、"
            "目次の番号のない項目にない（部と節は書けない）"
        )
    return [
        replace(item, chapter=item.title) if item.title in titles and item.number is None else item
        for item, _ in items
    ]


def _extra_chapter_titles(edition: dict[str, str], name: str) -> list[str]:
    if "extra_chapters" not in edition:
        return []
    try:
        titles = json.loads(edition["extra_chapters"])
    except json.JSONDecodeError:
        titles = None
    if not isinstance(titles, list) or not all(isinstance(t, str) for t in titles):
        raise ExtractError(
            f'目録の {name} の extra_chapters は、1行の一覧で書く（例：["Conclusion"]）'
        )
    return titles


def _toc_section(lines: list[str], lang: str | None) -> list[str]:
    heading = f"## 目次 ({lang})" if lang else "## 目次"
    if heading not in lines:
        raise ExtractError(f"目録に「{heading}」の節がない。章は目次に沿って切り分ける")
    section = []
    for line in lines[lines.index(heading) + 1:]:
        if line.startswith("#"):
            break
        section.append(line)
    return section


def _parse_list(lines: list[str]) -> list[_Node]:
    roots: list[_Node] = []
    stack: list[tuple[int, _Node]] = []
    for line in lines:
        text = line.lstrip(" ")
        if not text.startswith("- "):
            continue
        indent = len(line) - len(text)
        written = text[2:].strip()
        node = _Node(_parse_item(written), written)
        while stack and stack[-1][0] >= indent:
            stack.pop()
        (stack[-1][1].children if stack else roots).append(node)
        stack.append((indent, node))
    return roots


def _parse_item(text: str) -> TocItem:
    match = _NUMBERED.fullmatch(text)
    if match is None:
        return TocItem(None, text, None)
    *numbers, title = match.groups()
    number = next(n for n in numbers if n)
    return TocItem(number, title, number)


def _flatten(nodes: list[_Node]) -> list[tuple[TocItem, bool]]:
    """章と区切りの項目を並べる。2つ目の値は、章を束ねる項目（部）かどうか。"""
    items = []
    for node in nodes:
        is_part = node.item.number is None and node.has_chapter()
        # 部だけは、下の章を読む。ほかの項目の下にあるのは節である。
        if is_part:
            items.append((node.item, True))
            items.extend(_flatten(node.children))
        else:
            sections = tuple(child.text for child in node.children)
            items.append((replace(node.item, sections=sections), False))
    return items
