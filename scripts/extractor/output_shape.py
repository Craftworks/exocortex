"""モデルの出力が、出力の形に合うかを調べる。

合わなければ ExtractError を投げる。エラーの文には、モデルが書いた値を含めない。
原典の文が混じりうるからである。
"""
from __future__ import annotations

import json

from extractor.errors import ExtractError


def load_json(reply: str, where: str):
    try:
        return json.loads(reply)
    except (ValueError, RecursionError):
        raise ExtractError(f"{where}が JSON ではない") from None


def boolean(value, where: str) -> bool:
    if not isinstance(value, bool):
        raise ExtractError(f"{where}が、真偽値ではない")
    return value


def fields(value, names: tuple[str, ...], where: str) -> list:
    """value が names のキーだけを持つオブジェクトなら、値を names の順に返す。"""
    if not isinstance(value, dict) or set(value) != set(names):
        raise ExtractError(f"{where}は、{'、'.join(names)} だけを持つオブジェクトにする")
    return [value[name] for name in names]


def string(value, max_chars: int, where: str) -> str:
    text = _text(value, where)
    if len(text) > max_chars:
        raise ExtractError(f"{where}が、上限の{max_chars}文字を超えた")
    return text


def one_line_string(value, max_chars: int, where: str) -> str:
    return string(one_line(value, where), max_chars, where)


def one_line(value, where: str) -> str:
    """改行や連続する空白を、1つの空白にまとめる。案の見出しや表の行が崩れないようにする。"""
    return " ".join(_text(value, where).split())


def _text(value, where: str) -> str:
    """見える文字がある、UTF-8 で書ける文字列。"""
    if not isinstance(value, str) or not value.strip():
        raise ExtractError(f"{where}が、空でない文字列ではない")
    try:
        value.encode("utf-8")
    except UnicodeEncodeError:
        raise ExtractError(f"{where}に、UTF-8 で書けない文字がある") from None
    return value
