"""抽出が作業場所に出したファイルを読む。"""
from __future__ import annotations

import json
import re
from pathlib import Path


class Workdir:
    """`$EXOCORTEX_TMP/exocortex-work/<出典ID>/`。出典は、テストで使う synthetic-book。"""

    def __init__(self, exocortex_tmp: Path):
        self.path = exocortex_tmp / "exocortex-work" / "synthetic-book"

    @property
    def text_file(self) -> Path:
        return self.path / "full_text.txt"

    @property
    def metadata_file(self) -> Path:
        return self.path / "metadata.json"

    def text(self) -> str:
        return self.text_file.read_bytes().decode("utf-8")

    def metadata(self) -> dict:
        return json.loads(self.metadata_file.read_text(encoding="utf-8"))

    @property
    def candidates_file(self) -> Path:
        return self.path / "candidates.json"

    def candidates(self) -> list[dict]:
        return json.loads(self.candidates_file.read_text(encoding="utf-8"))

    def digests(self) -> list[dict]:
        return json.loads((self.path / "digests.json").read_text(encoding="utf-8"))

    @property
    def claims_file(self) -> Path:
        return self.path / "claims.md"

    @property
    def citations_file(self) -> Path:
        return self.path / "citations.md"

    def citations_draft(self) -> list[list[str]]:
        """citations の案の表を、行ごとのセルにする。形が違えば失敗する。"""
        lines = self.citations_file.read_bytes().decode("utf-8").split("\n")
        assert lines[:8] == [
            "---", "id: synthetic-book", "---", "", "# synthetic-book", "",
            "| 主張 ID | 章 | 節 |", "|---|---|---|",
        ], lines
        assert lines[-1] == ""
        rows = []
        for line in lines[8:-1]:
            assert line.startswith("| ") and line.endswith(" |"), line
            cells = line[2:-2].split(" | ")  # セルの中の | は \| と書く
            assert len(cells) == 3, line
            rows.append([re.sub(r"\\(.)", r"\1", cell) for cell in cells])
        return rows

    def claims_draft(self) -> tuple[dict, list[tuple[str, dict, str]]]:
        """主張ファイルの案を、(来歴記録, 主張ごとの (見出し, YAML のブロック, 主張の文)) にする。"""
        text = self.claims_file.read_bytes().decode("utf-8")
        frontmatter = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL)
        assert frontmatter, text
        rest = text[frontmatter.end():]
        section = re.compile(r"\n## ([^\n]*)\n\n```yaml\n(.*?)\n```\n\n([^\n]*)\n", re.DOTALL)
        claims = []
        at = 0
        while at < len(rest):
            match = section.match(rest, at)
            assert match, rest[at:]
            heading, block, statement = match.groups()
            claims.append((heading, _read_yaml(block), _unescape(statement)))
            at = match.end()
        return _read_yaml(frontmatter.group(1)), claims


def _read_yaml(text: str) -> dict:
    """案に使う YAML の形だけを読む。値は JSON か、そのままの文字列。入れ子は1段まで。"""
    values: dict = {}
    parent = ""
    for line in text.split("\n"):
        if line.startswith("  - "):
            values[parent] = [*(values[parent] or []), _read_value(line[4:])]
        elif line.startswith("  "):
            key, _, value = line[2:].partition(": ")
            values[parent] = {**(values[parent] or {}), key: _read_value(value)}
        else:
            key, colon, value = line.partition(":")
            assert colon, line
            parent = key
            values[key] = _read_value(value[1:]) if value else None
    return values


def _read_value(value: str):
    return json.loads(value) if value[:1] in ('"', "[") else value


def _unescape(statement: str) -> str:
    """行頭が Markdown の記法にならないように足した \\ を外す。"""
    return re.sub(r"^(\d*)\\", r"\1", statement)
