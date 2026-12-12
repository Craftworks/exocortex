"""主張ファイルと citations の組み立てと読み取り。形式は spec/claims.md と spec/citations.md。

来歴記録と主張の YAML のブロックに本文系のキーがあれば、組み立てる段階でエラーにする。
YAML のパーサは依存に入れていないので、要る形だけを自分で読み書きする。読むときは、
一覧は `["a", "b"]` のように1行で書かれたものだけを読む。
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass

from extractor.errors import ExtractError
from extractor.frontmatter import frontmatter_lines

# 原典の本文を入れうるキー（spec/claims.md）。
_BODY_KEYS = frozenset({
    "text", "content", "excerpt", "full_text", "snippet", "quote",
    "quotes", "body", "passage", "raw_text",
})
# そのまま書いても文字列と読まれる値。数や日付と読まれないように、文字で始まるものに限る。
_PLAIN = re.compile(r"[^\W\d_](?:[\w.#:/-]*[\w.#/-])?")
_YAML_WORDS = frozenset({"true", "false", "yes", "no", "on", "off", "y", "n", "null"})
# json.dumps はそのまま残すが、YAML では改行になるか、書けない文字。
_YAML_UNPRINTABLE = re.compile("[\x7f-\x9f  ﻿￾￿]")
# 行頭にあると、段落ではなく見出しや一覧やコードと読まれる文字と、番号の区切り。
_BLOCK_MARKER = re.compile(r"^(?:(\d+)(?=[.)])|(?=[#>*+=_`~<|\[\\-]))")


_HEADING = re.compile(r"^## ", re.MULTILINE)
_YAML_BLOCK = re.compile(r"^```yaml[ \t]*\n(.*?)^```[ \t]*$", re.MULTILINE | re.DOTALL)
# 表の行の、区切りの | に続くセル。セルの中の | は \| と書く。
_CELL = re.compile(r"\|((?:\\.|[^|\\])+)")
_ESCAPED = re.compile(r"\\(.)")


# citations の節の列で、目次の節と一致が取れないときと、目次に節がないときに書く値。
UNCONFIRMED = "未確認"
NO_SECTIONS = "—"


@dataclass(frozen=True)
class Claim:
    """主張ファイルに書く1件。block は YAML のブロックに書くキーと値。

    chapter と section は citations にだけ書く。
    """

    block: dict
    statement: str
    chapter: str
    section: str


def render_claims(provenance: dict, claims: list[Claim]) -> str:
    """来歴記録の frontmatter と、主張ごとの見出し、YAML のブロック、主張の文。"""
    parts = [f"---\n{_yaml(provenance)}---\n"]
    for claim in claims:
        parts.append(
            f"\n## {claim.block['id']}\n\n"
            f"```yaml\n{_yaml(claim.block)}```\n\n"
            f"{_BLOCK_MARKER.sub(_escape_marker, claim.statement)}\n"
        )
    return "".join(parts)


def render_citations(source_id: str, claims: list[Claim]) -> str:
    """主張 ID と章と節の表。主張の文、anchors、lines は書かない。"""
    rows = "".join(
        f"| {_cell(c.block['id'])} | {_cell(c.chapter)} | {_cell(c.section)} |\n" for c in claims
    )
    return (
        f"---\n{_yaml({'id': source_id})}---\n\n# {source_id}\n\n"
        f"| 主張 ID | 章 | 節 |\n|---|---|---|\n{rows}"
    )


@dataclass(frozen=True)
class RecordedClaim:
    """主張ファイルの YAML のブロックから読んだ値。読めない値は None。"""

    claim_id: str | None
    anchors: object
    lines: object


def read_claims(text: str, *, first_only: bool = False) -> list[RecordedClaim]:
    """主張ファイルの主張を、書かれた順に返す。

    主張は1つの見出しを持つので、YAML のブロックが読めない見出しも、値のない主張として
    数える。読めない主張が、照合から黙って漏れないようにするためである。
    first_only のときは、見出しごとに最初のブロックだけを属性として読む。解説ファイルは
    小見出しの下に、自分で書いた YAML の例を置けるからである。
    """
    claims: list[RecordedClaim] = []
    for number, section in enumerate(_HEADING.split(text)):
        blocks = _YAML_BLOCK.findall(section)
        if number and not blocks:  # 0番目は、最初の見出しより前
            blocks = [""]
        if first_only:
            blocks = blocks[:1]
        claims.extend(_read_block(block) for block in blocks)
    return claims


def find_body_keys(text: str, *, first_only: bool = False) -> list[str]:
    """frontmatter と YAML のブロックにある本文系のキーを、書かれた順に返す。値は読まない。"""
    found: list[str] = []
    # 最初の見出しより前のブロックは、属性ではないが、本文系のキーは見る。
    head, *sections = _HEADING.split(text)
    blocks = _YAML_BLOCK.findall(head) + [b for s in sections for b in _first(s, first_only)]
    for chunk in ["\n".join(frontmatter_lines(text)), *blocks]:
        for line in chunk.split("\n"):
            key, colon, _ = line.partition(":")
            key = key.strip()
            if colon and key.lower() in _BODY_KEYS and key not in found:
                found.append(key)
    return found


def _first(section: str, first_only: bool) -> list[str]:
    blocks = _YAML_BLOCK.findall(section)
    return blocks[:1] if first_only else blocks


def _read_block(block: str) -> RecordedClaim:
    values = {}
    for line in block.split("\n"):
        key, colon, value = line.partition(":")
        if colon:
            values[key] = _read_value(value.strip())
    claim_id = values.get("id")
    return RecordedClaim(
        claim_id if isinstance(claim_id, str) and claim_id else None,
        values.get("anchors"), values.get("lines"),
    )


def read_citation_chapters(text: str) -> dict[str, str]:
    """citations の表の、主張 ID ごとの章。"""
    chapters = {}
    for line in text.split("\n"):
        if not line.startswith("|"):
            continue
        cells = [_ESCAPED.sub(r"\1", cell.strip()) for cell in _CELL.findall(line)]
        if len(cells) >= 2 and "#" in cells[0]:
            chapters[cells[0]] = cells[1]
    return chapters


def _read_value(value: str):
    if value[:1] not in ('"', "["):
        return value
    try:
        return json.loads(value)
    except (ValueError, RecursionError):
        return None


def _cell(value: str) -> str:
    return value.replace("\\", "\\\\").replace("|", "\\|")


def _escape_marker(match: re.Match) -> str:
    return f"{match.group(1) or ''}\\"


def _yaml(mapping: dict) -> str:
    lines = []
    for key, value in mapping.items():
        _check_key(key)
        if isinstance(value, dict):
            lines.append(f"{key}:")
            for inner, inner_value in value.items():
                _check_key(inner)
                lines.append(f"  {inner}: {_scalar(inner_value)}")
        elif key == "inputs":  # spec/claims.md の例のとおり、入力は1行に1つ書く
            lines.append(f"{key}:")
            lines.extend(f"  - {_scalar(v)}" for v in value)
        else:
            lines.append(f"{key}: {_scalar(value)}")
    return "".join(f"{line}\n" for line in lines)


def _check_key(key: str) -> None:
    if key.lower() in _BODY_KEYS:
        # 値は原典の文でありうるので、キーだけを示す。
        raise ExtractError(f"記録に本文系のキー {key} がある。原典の本文は記録に書かない")


def _scalar(value) -> str:
    if isinstance(value, str) and _PLAIN.fullmatch(value) and value.lower() not in _YAML_WORDS:
        return value
    quoted = json.dumps(value, ensure_ascii=False)
    return _YAML_UNPRINTABLE.sub(lambda m: f"\\u{ord(m.group()):04x}", quoted)
