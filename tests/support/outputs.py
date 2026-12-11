"""抽出が作業場所に出したファイルを読む。"""
from __future__ import annotations

import json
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
