"""抽出の前提の確認。処理を始める前に、満たさなければ理由を付けて止める。"""
from __future__ import annotations

import os
import subprocess
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

from extractor.errors import ExtractError, SourceMissing
from extractor.frontmatter import read_top_level

# 出典の種類。信頼度の高い順で、catalog/、claims/、corpus の分け方と同じ。
KINDS = ("standards", "books", "community", "experience")


@dataclass(frozen=True)
class CatalogEntry:
    source_id: str
    kind: str
    path: Path


@dataclass(frozen=True)
class SourceFile:
    """corpus にある原典ファイル。"""

    corpus_root: Path
    relpath: PurePosixPath

    @property
    def path(self) -> Path:
        return self.corpus_root / self.relpath

    @property
    def label(self) -> str:
        """来歴記録の inputs と同じ、起点付きの書き方。"""
        return f"corpus:{self.relpath}"


@dataclass(frozen=True)
class ExtractionPlan:
    entry: CatalogEntry
    source: SourceFile | None  # grounded 方式のときだけ


def check_preconditions(mode: str, source_id: str, repo_root: Path) -> ExtractionPlan:
    entry = find_catalog_entry(repo_root, source_id)
    status = read_top_level(entry.path).get("status", "")
    if status != "adopted":
        raise ExtractError(
            f"出典 {source_id} の目録の採否が {status or '（なし）'} で、adopted ではない。"
            "採用した出典だけを抽出する"
        )
    if mode == "research":
        claims = repo_root / "claims" / entry.kind / f"{source_id}.md"
        if claims.is_file() and read_top_level(claims).get("mode") == "grounded":
            raise ExtractError(
                f"{claims.relative_to(repo_root)} は grounded 方式の主張ファイルである。"
                "照合済みの主張を research 方式の仮の主張で上書きしない"
            )
    source = None
    if mode == "grounded":
        try:
            source = find_source_file(entry)
        except SourceMissing as e:
            raise ExtractError(f"{e}。原典なしに照合済みの主張は作らない") from e
    return ExtractionPlan(entry=entry, source=source)


def framework_commit(repo_root: Path) -> str:
    """来歴記録に残す、Exocortex のリポジトリのコミット。分からなければ抽出しない。"""
    try:
        done = subprocess.run(
            ["git", "-C", str(repo_root), "rev-parse", "--verify", "HEAD"],
            capture_output=True, text=True, timeout=30, check=True,
        )
    except (OSError, subprocess.SubprocessError) as e:
        raise ExtractError(
            f"{repo_root} のコミットを git で調べられない。来歴記録に残せないので抽出しない"
        ) from e
    return done.stdout.strip()


def find_source_file(entry: CatalogEntry) -> SourceFile:
    """corpus から原典ファイルを探す。同じ出典 ID の EPUB と PDF があれば EPUB を使う。"""
    corpus = os.environ.get("EXOCORTEX_CORPUS", "")
    if not corpus:
        raise SourceMissing("環境変数 EXOCORTEX_CORPUS が設定されていない。corpus の場所を設定する")
    corpus_root = Path(corpus)
    if not corpus_root.is_dir():
        raise SourceMissing(f"EXOCORTEX_CORPUS の {corpus_root} がディレクトリではない")

    def candidate(ext: str) -> SourceFile:
        return SourceFile(corpus_root, PurePosixPath(entry.kind, f"{entry.source_id}.{ext}"))

    epub = candidate("epub")
    if epub.path.is_file():
        return epub
    pdf = candidate("pdf")
    if pdf.path.is_file():
        raise SourceMissing(
            f"corpus にある原典は {pdf.relpath} だけである。"
            "grounded 方式の抽出は EPUB の原典にだけ対応している"
        )
    raise SourceMissing(f"corpus に原典 {epub.relpath} がない")


def find_catalog_entry(repo_root: Path, source_id: str) -> CatalogEntry:
    # 出典 ID はファイル名になる。目録や corpus の外を指せないよう、パスの要素を拒む。
    # 日本語の書籍などの出典 ID は作者が付けるので、使える文字はこれ以上絞らない。
    if (
        not source_id
        or source_id.startswith(".")
        or any(sep in source_id for sep in ("/", "\\", "\0"))
    ):
        raise ExtractError(f"出典 ID {source_id!r} にパスの要素が含まれている")
    for kind in KINDS:
        path = repo_root / "catalog" / kind / f"{source_id}.md"
        if path.is_file():
            return CatalogEntry(source_id=source_id, kind=kind, path=path)
    raise ExtractError(f"出典 {source_id} が目録（catalog/）にない")
