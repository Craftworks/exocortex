"""処理時間の上限。"""
from __future__ import annotations

import signal
import time
from contextlib import contextmanager

from extractor.errors import ExtractError


class _TimeUp(BaseException):
    """読み込みのライブラリの `except Exception` に握りつぶされないよう、BaseException にする。"""


@contextmanager
def time_limit(seconds: float, what: str):
    """中の処理が seconds 秒を超えたら ExtractError にする。

    SIGALRM を使うので、メインスレッドでだけ使える。
    """
    exceeded = ExtractError(f"{what}の処理時間が、上限の {seconds:g} 秒を超えた")

    def ring(signum, frame):
        raise _TimeUp

    started = time.monotonic()
    previous = signal.signal(signal.SIGALRM, ring)
    try:
        # 一度握りつぶされても止まるように、繰り返し鳴らす。
        signal.setitimer(signal.ITIMER_REAL, seconds, 1)
        try:
            yield
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
    except _TimeUp:
        raise exceeded from None
    finally:
        signal.signal(signal.SIGALRM, previous)
    if time.monotonic() - started > seconds:
        raise exceeded
