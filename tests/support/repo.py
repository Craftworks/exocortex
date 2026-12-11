"""テスト用の、リポジトリ（目録と主張ファイル）と corpus の組み立て。

本物の catalog/ と claims/ には触れず、一時ディレクトリに合成の中身を置く。
"""
from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from support.epub import Section, build_epub


class KnowledgeRepo:
    """catalog/ と claims/ を持つ、合成のリポジトリ。"""

    def __init__(self, root: Path):
        self.root = root

    def add_catalog(
        self, source_id: str, *, status: str = "adopted", kind: str = "books",
        toc: Sequence[str] = ("- 1 Basics",), extra_chapters: str | None = None,
    ) -> Path:
        """目録を置く。toc は目次の節に書くリストの行で、入れ子は字下げで表す。"""
        path = self.root / "catalog" / kind / f"{source_id}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            "---\n"
            f"id: {source_id}\n"
            f"status: {status}\n"
            "confirmed_on: 2026-12-11\n"
            "editions:\n"
            "  - lang: en\n"
            "    edition: 1\n"
            '    title: "Synthetic Book"\n'
            "    reference: true\n"
            + (f"    extra_chapters: {extra_chapters}\n" if extra_chapters is not None else "")
            + "---\n\n"
            "# Synthetic Book\n\n"
            "## 目次 (en)\n\n"
            "合成の目次。\n\n"
            + "".join(f"{line}\n" for line in toc)
            + "\n### 注記\n\n- 目次ではないリスト\n",
            encoding="utf-8",
        )
        return path

    def add_claims(self, source_id: str, *, mode: str, kind: str = "books") -> Path:
        path = self.root / "claims" / kind / f"{source_id}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            "---\n"
            f"id: {source_id}\n"
            f"mode: {mode}\n"
            "inputs:\n"
            f"  - repo:catalog/{kind}/{source_id}.md\n"
            "framework_commit: 0000000\n"
            "---\n\n"
            "# 主張\n",
            encoding="utf-8",
        )
        return path

    def snapshot(self) -> dict[str, bytes]:
        """リポジトリの全ファイルの中身。何も作られていないことを確かめるのに使う。"""
        return {
            str(p.relative_to(self.root)): p.read_bytes()
            for p in sorted(self.root.rglob("*"))
            if p.is_file()
        }


class Corpus:
    """原典を置く corpus。出典の種類でフォルダを分ける。"""

    def __init__(self, root: Path):
        self.root = root

    def add(self, source_id: str, ext: str, data: bytes = b"", *, kind: str = "books") -> Path:
        path = self.root / kind / f"{source_id}.{ext}"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return path

    def add_epub(
        self, source_id: str, sections: list[Section] | None = None, *, kind: str = "books", **options
    ) -> Path:
        """合成の EPUB を原典として置く。sections を省くと、1章だけの書籍になる。"""
        sections = sections or [Section("Chapter 1", ["Synthetic text."])]
        return build_epub(self.root / kind / f"{source_id}.epub", sections, **options)


def install_executable(directory: Path, name: str) -> Path:
    """directory に、何もしない実行ファイルを置く。PATH の探索を確かめるのに使う。"""
    directory.mkdir(parents=True, exist_ok=True)
    exe = directory / name
    exe.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
    exe.chmod(0o755)
    return exe
