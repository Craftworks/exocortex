"""テキスト化。原典ファイルから、全文テキストとメタデータを作る。

同じ原典ファイルと同じ版の依存からは、いつも同じ全文テキストができる。
壊れた原典や巨大な原典で処理が止まらなくならないよう、入力サイズと処理時間に
上限を置く。
"""
from __future__ import annotations

import hashlib
import zipfile
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path

from extractor.epub_reader import count_epub_images, extract_with_ebooklib
from extractor.errors import ExtractError
from extractor.limits import time_limit
from extractor.preconditions import SourceFile
from extractor.sanitize import sanitize_extracted_text

# 原典の EPUB は、画像の多い書籍でも数十 MB に収まる。
MAX_SOURCE_BYTES = 200 * 1024 ** 2
# EPUB は ZIP なので、展開した後の大きさにも上限を置く。
MAX_UNPACKED_BYTES = 1024 ** 3
TIME_LIMIT_SECONDS = 300


@dataclass(frozen=True)
class Textized:
    text: str
    metadata: dict
    # 全文テキストの先頭から、読む順番にある文書が占める行数。これより後ろは、
    # nav のように読む順番にない文書で、章を含まない。
    reading_order_lines: int

    def reading_order(self) -> list[str]:
        """章を探す行。行は \\n だけで数える（str.splitlines() は、ほかの文字でも分ける）。"""
        return self.text.split("\n")[:self.reading_order_lines]


def textize(source: SourceFile) -> Textized:
    with time_limit(TIME_LIMIT_SECONDS, "テキスト化"):
        return _textize(source)


@contextmanager
def reading_epub(path: Path, label: str):
    """EPUB を読む処理を囲む。上限を超える原典は読まず、読めない原典は ExtractError にする。"""
    try:
        check_size(path, label)
        yield
    except ExtractError:
        raise
    except Exception as e:
        # 例外のメッセージには原典の中身が混じりうるので、種類だけを出す。
        raise ExtractError(f"EPUB の原典 {label} を読めない（{type(e).__name__}）") from e


def _textize(source: SourceFile) -> Textized:
    with reading_epub(source.path, source.label):
        raw_text, reading_order_chars = extract_with_ebooklib(str(source.path))
        images_dropped = count_epub_images(str(source.path))
        source_sha256 = sha256_file(source)

    text, invisible_removed = sanitize_extracted_text(raw_text)
    if not text.strip():
        raise ExtractError(
            f"原典 {source.label} は、不可視コードポイントを除去すると見える文字が残らない"
        )
    reading_order = sanitize_extracted_text(raw_text[:reading_order_chars])[0]
    return Textized(text, reading_order_lines=reading_order.count("\n") + 1, metadata={
        "source": source.label,
        "extraction_method": "ebooklib",
        # テキスト化の経路は ebooklib の1つだけで、代わりの経路に移ることはない。
        "fallback_reason": None,
        "source_sha256": source_sha256,
        "text_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
        "chars": len(text),
        "images_dropped": images_dropped,
        "invisible_removed": invisible_removed,
    })


def check_size(path: Path, label: str) -> None:
    """EPUB を読む前に、ファイルと展開後の大きさが上限に収まるかを確かめる。"""
    size = path.stat().st_size
    if size > MAX_SOURCE_BYTES:
        raise ExtractError(
            f"原典 {label} のサイズ {size} バイトが、上限の {MAX_SOURCE_BYTES} バイトを超えた"
        )
    with zipfile.ZipFile(path) as zf:
        unpacked = sum(info.file_size for info in zf.infolist())
    if unpacked > MAX_UNPACKED_BYTES:
        raise ExtractError(
            f"原典 {label} の展開後のサイズ {unpacked} バイトが、"
            f"上限の {MAX_UNPACKED_BYTES} バイトを超えた"
        )


def sha256_file(source: SourceFile) -> str:
    with source.path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()
