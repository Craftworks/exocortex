"""決まった候補を返す偽物のモデル。

本物（scripts/extractor/model.py の ClaudeCodeModel）と同じ位置に差す。
使用枠を使わずに、抽出の流れ全体を確かめるために使う。
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Callable, Union

Reply = Union[str, Callable[[str, str], str]]


def reply_json(*claims: dict, summary: str = "合成の章の要旨") -> str:
    """出力の形に沿った返答。claims は candidate() で作る。"""
    digest = {"summary": summary, "concepts": [], "references": []}
    return json.dumps({"claims": list(claims), "digest": digest}, ensure_ascii=False)


def candidate(*anchors: str, slug: str = "a-slug", claim: str = "合成の主張。") -> dict:
    return {"claim": claim, "slug": slug, "anchors": list(anchors)}


@dataclass
class Call:
    prompt: str
    model_id: str


@dataclass
class FakeModel:
    """reply は、返す文字列か、(prompt, model_id) から返す文字列を作る関数。

    呼ばれた内容は calls に残る。モデルに何を渡したかを確かめるのに使う。
    """

    reply: Reply = reply_json()
    calls: list[Call] = field(default_factory=list)

    def check_available(self) -> None:
        return None

    def ask(self, prompt: str, *, model_id: str) -> str:
        self.calls.append(Call(prompt=prompt, model_id=model_id))
        if callable(self.reply):
            return self.reply(prompt, model_id)
        return self.reply
