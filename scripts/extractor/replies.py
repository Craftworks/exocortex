"""途中で止まった抽出を再開するための、モデルの応答の控え。

形に合った応答だけを、依頼（モデル、出力の形、システムプロンプト、プロンプト）の
ハッシュを名前にして作業場所に置く。同じ依頼には控えを返すので、同じコマンドを
実行し直すと、残りの呼び出しから再開する。原典やプロンプトが変われば、依頼が
変わるので呼び直す。抽出が最後まで成功したら捨てる。

互いに独立した呼び出しは、gather で並列にする。
"""
from __future__ import annotations

import hashlib
import json
import shutil
import threading
from collections.abc import Callable, Sequence
from concurrent.futures import ThreadPoolExecutor, wait
from pathlib import Path
from typing import TypeVar

from extractor.errors import BadOutput
from extractor.model import SYSTEM_PROMPT
from extractor.workdir import make_private_dir, write_private

REPLIES_DIR = "replies"

Parsed = TypeVar("Parsed")
Result = TypeVar("Result")


class Replies:
    def __init__(self, model, workdir: Path, *, parallel: int):
        self._model = model
        self._parallel = parallel
        self._lock = threading.Lock()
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
                with self._lock:
                    self.reused += 1
                return parsed
        reply = self._model.ask(prompt, model_id=model_id, schema=enforced or schema)
        parsed = parse(reply)
        write_private(path, reply)
        return parsed

    def gather(self, calls: Sequence[Callable[[], Result]]) -> list[Result]:
        """calls を、同時に parallel 件まで実行し、結果を calls の順に返す。

        どれかが例外を投げたら、まだ始めていないものは始めない。実行中のものは終わるまで
        待ち（成功した応答は控えに残る）、失敗したうち calls の順で最初の例外を投げる。
        """
        stopped = threading.Event()

        def unless_stopped(call):
            if stopped.is_set():
                return None  # この結果は返らない。止めた原因の例外を投げる
            try:
                return call()
            except BaseException:
                stopped.set()
                raise

        with ThreadPoolExecutor(max_workers=self._parallel) as pool:
            try:
                futures = [pool.submit(unless_stopped, call) for call in calls]
                wait(futures)
            except BaseException:  # 中断（Ctrl-C）は、待っているこのスレッドに届く
                stopped.set()
                raise
        return [future.result() for future in futures]

    @property
    def kept(self) -> bool:
        return any(self._directory.glob("*.json"))

    def discard(self) -> None:
        shutil.rmtree(self._directory)
