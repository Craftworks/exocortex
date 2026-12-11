"""句の照合の前の正規化。

book-to-skill（virgiliojr94/book-to-skill）から借りたコードで、Exocortex の
コードとして保守する。

- Copyright (c) 2025 virgiliojr94
- MIT License。全文は同じフォルダの LICENSE.book-to-skill にある
- 元のコミット：7675fe1c59cd0999953a0935c5617185370724e9
- 元のファイル：tools/ground_check.py

元のコードから変えたこと。正しい句が照合に落ちないようにするためと、2回かけても
結果が変わらないようにするためである。
- U+2010 のハイフンを ASCII のハイフンにそろえる
- 日本語の文字どうしの間の空白をなくす。日本語の本文は、語の間でないところで改行される
- 行の並びを1行ずつ正規化してつなぐための line_break を足した
- 行末ハイフンの結合を、空白をまとめた後に行う。改行で分かれた語も結合される
- ハイフンの前後の文字を消費せずに調べる。「a- b- c」が1回で結合される
- 小文字化に lower() ではなく casefold() を使い、最初に行う
"""
from __future__ import annotations

import re

_WS = re.compile(r'\s+')
_HYPHEN_BREAK = re.compile(r'(?<=\w)- (?=\w)')
# 語を空白で分けない文字。かな、漢字、全角の記号。
_UNSPACED = r'[\u3000-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uff00-\uff60]'
_UNSPACED_GAP = re.compile(rf'(?<={_UNSPACED}) (?={_UNSPACED})')


def normalize(text: str) -> str:
    """Normalize extraction artifacts and whitespace for term search.

    pdftotext emits a typographic apostrophe (U+2019) for the author's ASCII one,
    and a line-wrapped word as 'coun- ter'. Both are undone here, so a real phrase
    is not rejected for typography. A hyphen with no space ('well-known') is kept.
    """
    text = text.casefold().replace('\u2019', "'").replace('\u2018', "'").replace('\u2010', '-')
    text = _WS.sub(' ', text).strip()
    text = _HYPHEN_BREAK.sub('', text)
    return _UNSPACED_GAP.sub('', text)


def line_break(head: str, line: str) -> tuple[str, str]:
    """正規化した文字列 head に、正規化した行 line をつなぐときの形を返す。

    戻り値は (行末を直した head, 間に入れる文字)。つないだ結果は、改行でつないで
    から normalize をかけたものと同じになる。
    """
    # 結合の規則は normalize と同じものを使う。見るのは、切れ目の前後の数文字でよい。
    if head and _HYPHEN_BREAK.match(f'{head[-2:]} {line[:1]}', len(head[-2:]) - 1):
        return head[:-1], ''
    if head and _UNSPACED_GAP.match(f'{head[-1]} {line[:1]}', 1):
        return head, ''
    return head, ' ' if head else ''
