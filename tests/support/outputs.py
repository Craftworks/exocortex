"""抽出が作業場所に出したファイルを読む。"""
from __future__ import annotations

import json
from pathlib import Path


class Workspace:
    """`$EXOCORTEX_TMP/exocortex-work/<出典ID>/`。"""

    def __init__(self, exocortex_tmp: Path, source_id: str = "synthetic-book"):
        self.path = exocortex_tmp / "exocortex-work" / source_id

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
