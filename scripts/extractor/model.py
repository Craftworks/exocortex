"""モデルの呼び出し。差し替えられる部品であり、本物はヘッドレスの Claude Code を呼ぶ。

差し込む部品は、次の2つのメソッドを持つ。テストは、決まった候補を返す偽物を差す。

- check_available()：呼び出せる状態かを、抽出を始める前に確かめる。
  呼び出せなければ ExtractError を投げる
- ask(prompt, *, model_id)：新しいセッションで prompt を渡し、出力の文字列を返す
"""
from __future__ import annotations

import shutil
from pathlib import Path

from extractor.errors import ExtractError

# Claude Code を入れたときに `claude` が置かれる場所。PATH に通っていないときの案内に使う。
KNOWN_INSTALL_DIRS = (
    Path(".local") / "bin",  # ネイティブ版のインストーラー
    Path(".claude") / "local",  # 旧来のローカルインストール
)


class ClaudeCodeModel:
    """ヘッドレスの Claude Code（`claude -p`）。`claude` は PATH からだけ探す。"""

    def check_available(self) -> None:
        if shutil.which("claude") is not None:
            return
        found = [
            home_dir / "claude"
            for home_dir in (Path.home() / d for d in KNOWN_INSTALL_DIRS)
            if (home_dir / "claude").is_file()
        ]
        if found:
            hint = f"{found[0]} があるので、{found[0].parent} を PATH に通す"
        else:
            hint = (
                "Claude Code を入れたディレクトリ（ネイティブ版のインストーラーなら"
                " ~/.local/bin）を PATH に通す"
            )
        raise ExtractError(f"`claude` が PATH に見つからない。{hint}")

    def ask(self, prompt: str, *, model_id: str) -> str:
        raise NotImplementedError("本物の claude -p の呼び出しは、まだ実装していない")
