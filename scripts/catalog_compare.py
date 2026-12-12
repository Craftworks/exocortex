"""目録がある出典で、原典と目録の違いを報告する。契約は spec/catalog-command.md の「原典との照合」にある。

目録は書き換えない。報告に出すのは、書誌情報と目次の見出しだけである。
"""
from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass
from typing import NamedTuple
from difflib import SequenceMatcher
from pathlib import Path

from catalog_writer import Bibliography
from epub_toc import TocEntry
from extractor.errors import ExtractError
from extractor.frontmatter import read_edition_isbns, read_editions
from isbn_resolution import Outcome, Resolved
from source_id import titles_match

# 目次の見出しで、同じものとみなすアポストロフィの字形。
_APOSTROPHES = "’‘ʼ′＇"
# 番号（1、1.2）の後ろの区切り。`3.14 Pi` のように、区切りの直後が数字なら区切りではない。
_NUMBER_DELIMITER = re.compile(r"^(\d+(?:\.\d+)*)[:.](?!\d)\s*")
# 対にする項目が似ているとみなす、見出しの類似度の下限。
_SIMILAR = 0.6


@dataclass(frozen=True)
class Comparison:
    lines: list[str]
    differences: int


class Line(NamedTuple):
    text: str
    is_difference: bool = True  # False は、違いに数えない参考の行


def compare_with_catalog(
    path: Path, bibliography: Bibliography, toc: list[TocEntry], isbns: list[Resolved]
) -> Comparison:
    editions = read_editions(path)
    if not editions:
        raise ExtractError(f"{path.name} に editions がない。原典と比べる版を決められない")
    edition_isbns = read_edition_isbns(path)
    found = {r.isbn for r in isbns}
    index = next(
        (i for i, listed in enumerate(edition_isbns) if found & set(listed)), None)
    lines: list[str] = []
    differences = 0
    if index is None:
        index = next((i for i, e in enumerate(editions) if e.get("reference") == "true"), None)
        if index is None:
            raise ExtractError(f"{path.name} に reference: true の版がない。"
                               "原典と比べる版を決められない")
        lines.append("比べる版：reference: true の版（ISBN が一致する版がない）")
        differences += 1
    else:
        lines.append("比べる版：原典で見つけた ISBN が formats の ISBN と一致する版")
    edition = editions[index]
    catalog_isbns = edition_isbns[index] if index < len(edition_isbns) else []

    for heading, section_lines in (
        ("書誌情報", _bibliography_differences(edition, bibliography)),
        ("ISBN", _isbn_differences(isbns, catalog_isbns)),
        ("書名との一致", _title_match_lines(isbns)),
    ):
        differences += _add_section(lines, heading, [
            line if isinstance(line, Line) else Line(line) for line in section_lines])

    lang = _value(edition.get("lang")) or bibliography.lang
    toc_lines = _toc_differences(path, lang, toc)
    differences += _add_section(lines, f"目次 ({lang})", [Line(line) for line in toc_lines])
    return Comparison(lines, differences)


def _add_section(lines: list[str], heading: str, section_lines: list[Line]) -> int:
    """節を報告に足し、違いの件数を返す。参考の行は、違いに数えない。"""
    lines.append(f"{heading}：")
    differing = [line for line in section_lines if line.is_difference]
    if not differing:
        lines.append("  違いはなかった")
    lines.extend(f"  {line.text}" for line in section_lines)
    return len(differing)


def _value(raw: str | None) -> str | None:
    """frontmatter に書かれた1行の値。null と空は None にし、引用符を外す。"""
    if raw is None or raw.strip() in ("", "null", "~"):
        return None
    raw = raw.strip()
    if raw[0] == '"':
        try:
            decoded = json.loads(raw)
            return str(decoded)
        except ValueError:
            pass
    if len(raw) >= 2 and raw[0] == raw[-1] == "'":
        return raw[1:-1]
    return raw


def _authors(raw: str | None) -> list[str] | None:
    value = (raw or "").strip()
    if value in ("", "null", "~"):
        return None
    try:
        decoded = json.loads(value)
        if isinstance(decoded, list):
            return [" ".join(str(a).split()) for a in decoded]
    except ValueError:
        pass
    inner = value.removeprefix("[").removesuffix("]")
    return [" ".join((_value(part) or "").split()) for part in inner.split(",") if part.strip()]


def _squash(value: object) -> str | None:
    return None if value is None else " ".join(str(value).split())


def _bibliography_differences(edition: dict[str, str], b: Bibliography) -> list[str]:
    differences: list[str] = []
    catalog_title, source_title = _value(edition.get("title")), b.title
    if not (catalog_title and source_title and titles_match(catalog_title, source_title)) \
            and catalog_title != source_title:
        differences.append(_difference("書名", source_title, catalog_title))
    catalog_authors = _authors(edition.get("authors"))
    source_authors = [" ".join(a.split()) for a in b.authors] if b.authors else None
    if catalog_authors != source_authors:
        differences.append(_difference(
            "著者", _join(source_authors), _join(catalog_authors)))
    for label, key, source in (
        ("出版社", "publisher", b.publisher), ("出版年", "year", b.year),
    ):
        catalog = _squash(_value(edition.get(key)))
        if catalog != _squash(source):
            differences.append(_difference(label, _squash(source), catalog))
    return differences


def _join(names: list[str] | None) -> str | None:
    return "、".join(names) if names else None


def _difference(label: str, source: object, catalog: object) -> str:
    return f"{label}：原典は{_quote(source)}、目録は{_quote(catalog)}"


def _quote(value: object) -> str:
    return "なし" if value is None else f"「{value}」"


def _isbn_differences(isbns: list[Resolved], catalog_isbns: list[str]) -> list[str]:
    differences: list[str] = []
    # 書名が一致しなかった ISBN は、formats に入れないのが正しい。「書名との一致」で報告する。
    only_in_source = [r.isbn for r in isbns
                      if r.outcome is not Outcome.MISMATCH and r.isbn not in catalog_isbns]
    found = {r.isbn for r in isbns}
    only_in_catalog = [i for i in dict.fromkeys(catalog_isbns) if i not in found]
    differences.extend(f"原典で見つけたが、目録の formats にない：{i}" for i in only_in_source)
    differences.extend(f"目録の formats にあるが、原典で見つからない：{i}" for i in only_in_catalog)
    return differences


def _title_match_lines(isbns: list[Resolved]) -> list[Line]:
    """原典で見つけた ISBN ごとの結果。不一致だけが違いで、一致と未確認は参考として並べる。"""
    lines: list[Line] = []
    for r in isbns:
        title = f"（引いた書名「{r.record.title}」）" if r.record else ""
        if r.outcome is Outcome.MISMATCH:
            lines.append(Line(f"ISBN {r.isbn}：書名が一致しない{title}"))
        else:
            lines.append(Line(f"ISBN {r.isbn}：書名との一致は{r.outcome.value}{title}", False))
    return lines


def normalize_toc_title(title: str) -> str:
    """番号の後ろの区切り、アポストロフィの字形、空白の違いだけをそろえる。"""
    for apostrophe in _APOSTROPHES:
        title = title.replace(apostrophe, "'")
    title = " ".join(title.split())
    return _NUMBER_DELIMITER.sub(r"\1 ", title).strip()


def _catalog_toc(path: Path, lang: str) -> list[str] | None:
    """「目次 (<lang>)」の節の、リストの見出し。節がなければ None。次の見出しで節は終わる。"""
    heading = re.compile(rf"^##\s+目次\s*[（(]\s*{re.escape(lang)}\s*[）)]\s*$")
    entries: list[str] | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if entries is None:
            if heading.match(line):
                entries = []
        elif re.match(r"^#{1,6}\s", line):
            break
        else:
            item = re.match(r"^\s*[-*]\s+(.*\S)\s*$", line)
            if item:
                entries.append(item[1])
    return entries


def _toc_differences(path: Path, lang: str, toc: list[TocEntry]) -> list[str]:
    catalog = _catalog_toc(path, lang)
    if catalog is None:
        return [f"- 比べる版の目次の節「目次 ({lang})」がない"]
    source_titles = [e.title for e in toc]
    return _compare_lists(source_titles, catalog)


def _compare_lists(source: list[str], catalog: list[str]) -> list[str]:
    """原典の見出しの並びと、目録の並びを比べる。

    順に、両方にあるが違う項目（そろえても違う）、片方にしかない項目、順番の違う項目を出す。
    """
    s_keys = [normalize_toc_title(t) for t in source]
    c_keys = [normalize_toc_title(t) for t in catalog]
    only_s = _surplus(s_keys, c_keys)
    only_c = _surplus(c_keys, s_keys)

    # 同じ位置で入れ替わった、似た見出しは「違う項目」として対にする。
    changed: list[tuple[int, int]] = []
    for tag, i1, i2, j1, j2 in SequenceMatcher(None, s_keys, c_keys, autojunk=False).get_opcodes():
        if tag != "replace":
            continue
        free = [i for i in range(i1, i2) if i in only_s]
        for j in (j for j in range(j1, j2) if j in only_c):
            best = max(free, key=lambda i: _similarity(s_keys[i], c_keys[j]), default=None)
            if best is not None and _similarity(s_keys[best], c_keys[j]) >= _SIMILAR:
                changed.append((best, j))
                free.remove(best)
    paired_s = {i for i, _ in changed}
    paired_c = {j for _, j in changed}

    lines = [f"- 違う項目：原典「{source[i]}」、目録「{catalog[j]}」" for i, j in changed]
    lines += [f"- 原典にしかない項目：{source[i]}"
              for i in sorted(only_s - paired_s)]
    lines += [f"- 目録にしかない項目：{catalog[j]}"
              for j in sorted(only_c - paired_c)]

    common_s = [i for i in range(len(s_keys)) if i not in only_s]
    common_c = [j for j in range(len(c_keys)) if j not in only_c]
    matcher = SequenceMatcher(
        None, [s_keys[i] for i in common_s], [c_keys[j] for j in common_c], autojunk=False)
    in_order = {common_c[k] for block in matcher.get_matching_blocks()
                for k in range(block.b, block.b + block.size)}
    lines += [f"- 順番の違う項目：{catalog[j]}（目録の{j + 1}番目）" for j in common_c
              if j not in in_order]
    return lines


def _surplus(keys: list[str], other: list[str]) -> set[int]:
    """other にない（個数を数えて、足りない分の）見出しの位置。"""
    remaining: dict[str, int] = {}
    for key in other:
        remaining[key] = remaining.get(key, 0) + 1
    surplus = set()
    for i, key in enumerate(keys):
        if remaining.get(key, 0) > 0:
            remaining[key] -= 1
        else:
            surplus.add(i)
    return surplus


def _similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, unicodedata.normalize("NFKC", a).lower(),
                           unicodedata.normalize("NFKC", b).lower()).ratio()
