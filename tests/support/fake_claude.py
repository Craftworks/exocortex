"""PATH に置く偽物の `claude`。

本物のモデル呼び出し（ClaudeCodeModel）を差したまま、モデルを呼ばずに、組み立てた
コマンドと出力の扱いを確かめる。呼ばれ方を記録し、決まった返答を順に出力する。
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

_SCRIPT = """\
import json, os, pathlib, sys, time

here = pathlib.Path(__file__).parent
calls = here / "calls.jsonl"
number = len(calls.read_text(encoding="utf-8").splitlines()) if calls.exists() else 0
record = {
    "argv": sys.argv[1:],
    "stdin": sys.stdin.buffer.read().decode("utf-8"),
    "cwd": os.getcwd(),
    "cwd_files": os.listdir("."),
    "env": dict(os.environ),
}
with calls.open("a", encoding="utf-8") as f:
    f.write(json.dumps(record) + "\\n")
replies = json.loads((here / "replies.json").read_text(encoding="utf-8"))
reply = replies[min(number, len(replies) - 1)]
time.sleep(reply.get("sleep", 0))
sys.stdout.write(reply.get("stdout", ""))
sys.stderr.write(reply.get("stderr", ""))
sys.exit(reply.get("exit", 0))
"""


def result(structured_output=None, **fields) -> dict:
    """`--output-format json` の返答1つ。fields で項目を上書きする。"""
    body: dict = {"type": "result", "subtype": "success", "is_error": False,
                  "result": "", **fields}
    if structured_output is not None:
        body["structured_output"] = structured_output
    return {"stdout": json.dumps(body), "exit": 1 if body["is_error"] else 0}


class FakeClaude:
    def __init__(self, directory: Path):
        self.directory = directory
        directory.mkdir(parents=True, exist_ok=True)
        exe = directory / "claude"
        exe.write_text(f"#!{sys.executable}\n{_SCRIPT}", encoding="utf-8")
        exe.chmod(0o755)

    def replies(self, *replies: dict) -> None:
        """呼ばれた順に返す返答。足りなければ、最後のものを返し続ける。"""
        (self.directory / "replies.json").write_text(json.dumps(replies), encoding="utf-8")

    def calls(self) -> list[dict]:
        log = self.directory / "calls.jsonl"
        if not log.exists():
            return []
        return [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
