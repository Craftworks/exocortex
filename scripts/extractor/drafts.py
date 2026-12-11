"""主張ファイルと citations の案を組み立てる。形式は spec/claims.md と spec/citations.md。

来歴記録と主張の YAML のブロックに本文系のキーがあれば、組み立てる段階でエラーにする。
YAML のパーサは依存に入れていないので、書くのに要る形だけを自分で書く。
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass

from extractor.errors import ExtractError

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
