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


def candidate(*anchors: str, slug: str = "a-slug", claim: str | None = None,
              low_confidence: bool = False, conflict: bool = False) -> dict:
    """claim を省くと、slug ごとに違う文にする。重複として除かれないようにするためである。"""
    claim = f"合成の主張 {slug}。" if claim is None else claim
    return {"claim": claim, "slug": slug, "anchors": list(anchors),
            "low_confidence": low_confidence, "conflict": conflict}


def judged_items(prompt: str) -> list[dict] | None:
    """判定の呼び出しなら、渡された候補の一覧を返す。候補抽出の呼び出しなら None。"""
    data = _judged_data(prompt)
    return None if data is None else data["candidates"]


def evidence_of(prompt: str) -> list[list[str]]:
    """判定の呼び出しの候補ごとに、evidence が指す本文の行を返す。"""
    data = _expect_judged_data(prompt)
    return [[data["lines"][str(n)] for n in item["evidence"]] for item in data["candidates"]]


def handed_lines(prompt: str) -> list[str]:
    """判定の呼び出しに渡した本文の行を、渡した順に返す。"""
    return list(_expect_judged_data(prompt)["lines"].values())


def _expect_judged_data(prompt: str) -> dict:
    data = _judged_data(prompt)
    assert data is not None
    return data


def _judged_data(prompt: str) -> dict | None:
    """判定の呼び出しは、最後の段落がデータの JSON である。"""
    data = prompt.rpartition("\n\n")[2]
    if not data.startswith('{"lines"'):
        return None
    return json.loads(data)


def instruction_of(prompt: str) -> str:
    """判定の呼び出しの、データより前の指示の文。"""
    return prompt.rpartition("\n\n")[0]


def pass_all(stage: str, item: dict) -> bool:
    return True


def stage_of(prompt: str) -> str:
    """判定の呼び出しが、どちらの判定か。"""
    stages = [s for s, word in (("actionability", "実行可能性"), ("usefulness", "有用性"))
              if word in instruction_of(prompt)]
    [stage] = stages
    return stage


@dataclass
class Call:
    prompt: str
    model_id: str
    schema: dict


@dataclass
class FakeModel:
    """reply は、候補抽出で返す文字列か、(prompt, model_id) から返す文字列を作る関数。

    judge は、判定の呼び出しで、(工程, 候補) から通すかどうかを返す関数。

    呼ばれた内容は calls に残る。モデルに何を渡したかを確かめるのに使う。
    """

    reply: Reply = reply_json()
    judge: Callable[[str, dict], bool] = pass_all
    calls: list[Call] = field(default_factory=list)

    def check_available(self) -> None:
        return None

    def ask(self, prompt: str, *, model_id: str, schema: dict) -> str:
        self.calls.append(Call(prompt=prompt, model_id=model_id, schema=schema))
        items = judged_items(prompt)
        if items is not None:
            stage = stage_of(prompt)
            return json.dumps({"judgments": [
                {"number": item["number"], "pass": self.judge(stage, item), "reason": "偽物の理由"}
                for item in items
            ]}, ensure_ascii=False)
        if callable(self.reply):
            return self.reply(prompt, model_id)
        return self.reply
