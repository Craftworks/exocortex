"""途中で止まった抽出を再開するための、モデルの応答の控え。

形に合った応答だけを、依頼（モデル、出力の形、システムプロンプト、プロンプト）の
ハッシュを名前にして作業場所に置く。同じ依頼には控えを返すので、同じコマンドを
実行し直すと、残りの呼び出しから再開する。原典やプロンプトが変われば、依頼が
変わるので呼び直す。抽出が最後まで成功したら捨てる。
"""
from __future__ import annotations

import hashlib
import json
import shutil
from collections.abc import Callable
from pathlib import Path
from typing import TypeVar

from extractor.errors import BadOutput
from extractor.model import SYSTEM_PROMPT
from extractor.workdir import make_private_dir, write_private

REPLIES_DIR = "replies"

Parsed = TypeVar("Parsed")


class Replies:
    def __init__(self, model, workdir: Path):
        self._model = model
        self._directory = workdir / REPLIES_DIR
        make_private_dir(self._directory)
        self.reused = 0

    def ask(self, prompt: str, *, model_id: str, schema: dict,
            parse: Callable[[str], Parsed], enforced: dict | None = None) -> Parsed:
        """parse に通った応答を返す。控えがなければモデルを呼ぶ。

        enforced は、呼び出しで守らせる形が schema より緩いときに渡す。依頼を見分ける
        のは schema なので、enforced を変えても控えは使える。
        """
        request = json.dumps([model_id, schema, SYSTEM_PROMPT, prompt], sort_keys=True)
        path = self._directory / f"{hashlib.sha256(request.encode()).hexdigest()}.json"
        if path.is_file():
            try:
                parsed = parse(path.read_text(encoding="utf-8"))
            except (BadOutput, UnicodeError):
                pass  # 形の決まりが変わったか、控えが壊れている。呼び直す
            else:
                self.reused += 1
                return parsed
        reply = self._model.ask(prompt, model_id=model_id, schema=enforced or schema)
        parsed = parse(reply)
        write_private(path, reply)
        return parsed

    @property
    def kept(self) -> bool:
        return any(self._directory.glob("*.json"))

    def discard(self) -> None:
        shutil.rmtree(self._directory)
