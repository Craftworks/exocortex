"""概要を書くモデルの偽物。呼ばれた内容を記録し、決まった結果を返す。

本物（scripts/extractor/model.py の ClaudeCodeModel）と同じ位置に差す。
"""
from __future__ import annotations

import json

from extractor.errors import ExtractError


class FakeSummaryModel:
    """reply が例外なら投げ、文字列ならそれを `summary` の値として返す。"""

    def __init__(self, reply: str | Exception | dict = "合成の概要。"):
        self.reply = reply
        self.prompts: list[str] = []
        self.model_ids: list[str] = []
        self.schemas: list[dict] = []

    def check_available(self) -> None:
        pass

    def ask(self, prompt: str, *, model_id: str, schema: dict) -> str:
        self.prompts.append(prompt)
        self.model_ids.append(model_id)
        self.schemas.append(schema)
        if isinstance(self.reply, Exception):
            raise self.reply
        if isinstance(self.reply, dict):
            return json.dumps(self.reply, ensure_ascii=False)
        return json.dumps({"summary": self.reply}, ensure_ascii=False)


def failing() -> FakeSummaryModel:
    return FakeSummaryModel(ExtractError("呼び出しに失敗した"))
