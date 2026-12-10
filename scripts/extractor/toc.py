"""目録の目次を読み、章と、章の範囲を区切る項目に分ける。

章の指し方は spec/catalog.md の「章と節の指し方」に従う。番号のある項目が章である。
番号のない項目（Preface、Index、部の見出しなど）は章にせず、章の範囲の区切りにする。
章の下の項目（節）は読まない。
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from extractor.errors import ExtractError

_NUMBERED = re.compile(
    r"(?:chapter\s+(\d+)\s*[.:：]?\s*|第\s*(\d+)\s*章\s*[.:：]?\s*|(\d+)(?:[.:]\s+|：\s*|\s+))(\S.*)",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class TocItem:
    number: str | None  # 章の番号。番号のない項目は None
    title: str  # 番号と区切りを除いた見出し


@dataclass
class _Node:
    item: TocItem
    children: list[_Node] = field(default_factory=list)

    def has_chapter(self) -> bool:
        return self.item.number is not None or any(c.has_chapter() for c in self.children)


def read_toc(catalog_path: Path) -> list[TocItem]:
    """参照の正本の版の目次から、章と区切りの項目を、目次の順に返す。"""
    lines = catalog_path.read_text(encoding="utf-8").split("\n")
    lang = _reference_lang(lines)
    items = _flatten(_parse_list(_toc_section(lines, lang)))
    if not any(item.number is not None for item in items):
        raise ExtractError(
            f"目録の {catalog_path.name} の「目次 ({lang})」に、番号の付いた章がない"
        )
    return items


def _reference_lang(lines: list[str]) -> str:
    lang = None
    for line in lines[1:]:
        if line.strip() == "---":
            break
        stripped = line.strip()
        if stripped.startswith("- lang:"):
            lang = stripped.partition(":")[2].strip()
        elif stripped == "reference: true" and lang:
            return lang
    # 版を持たない出典（標準など）は、言語を分けない「目次」の節を読む。
    return ""


def _toc_section(lines: list[str], lang: str) -> list[str]:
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
        node = _Node(_parse_item(text[2:].strip()))
        while stack and stack[-1][0] >= indent:
            stack.pop()
        (stack[-1][1].children if stack else roots).append(node)
        stack.append((indent, node))
    return roots


def _parse_item(text: str) -> TocItem:
    match = _NUMBERED.fullmatch(text)
    if match is None:
        return TocItem(None, text)
    *numbers, title = match.groups()
    return TocItem(next(n for n in numbers if n), title)


def _flatten(nodes: list[_Node]) -> list[TocItem]:
    items = []
    for node in nodes:
        items.append(node.item)
        # 章を束ねる項目（部）だけは、下の章を読む。
        if node.item.number is None and node.has_chapter():
            items.extend(_flatten(node.children))
    return items
