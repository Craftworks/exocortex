"""句の照合の前の正規化。

book-to-skill（virgiliojr94/book-to-skill）から借りたコードで、Exocortex の
コードとして保守する。

- Copyright (c) 2025 virgiliojr94
- MIT License。全文は同じフォルダの LICENSE.book-to-skill にある
- 元のコミット：7675fe1c59cd0999953a0935c5617185370724e9
- 元のファイル：tools/ground_check.py

元のコードから変えたこと。どれも、2回かけても結果が変わらないようにするためである。
- 行末ハイフンの結合を、空白をまとめた後に行う。改行で分かれた語も結合される
- ハイフンの前後の文字を消費せずに調べる。「a- b- c」が1回で結合される
- 小文字化に lower() ではなく casefold() を使い、最初に行う
"""
from __future__ import annotations

import re

_WS = re.compile(r'\s+')
_HYPHEN_BREAK = re.compile(r'(?<=\w)- (?=\w)')


def normalize(text: str) -> str:
    """Normalize extraction artifacts and whitespace for term search.

    pdftotext emits a typographic apostrophe (U+2019) for the author's ASCII one,
    and a line-wrapped word as 'coun- ter'. Both are undone here, so a real phrase
    is not rejected for typography. A hyphen with no space ('well-known') is kept.
    """
    text = text.casefold().replace('’', "'").replace('‘', "'")
    text = _WS.sub(' ', text).strip()
    return _HYPHEN_BREAK.sub('', text)
