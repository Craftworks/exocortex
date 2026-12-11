"""原典から目録を作るコマンド。契約は spec/catalog-command.md にある。"""
from __future__ import annotations

import sys
from pathlib import Path

from epub_metadata import Metadata, read_metadata
from extractor.errors import ExtractError
from extractor.frontmatter import read_editions, unquote
from extractor.preconditions import KINDS
from source_id import suggest_id, titles_match


def run_suggest_id(source: str, *, repo_root: Path) -> int:
    """EPUB のメタデータ、出典 ID の案、corpus に置くコマンドを表示する。ファイルは動かさない。"""
    try:
        metadata = read_metadata(Path(source))
    except ExtractError as e:
        print(f"exocortex catalog: エラー: {e}", file=sys.stderr)
        return 2
    _show_metadata(metadata)
    title = metadata.titles[0] if metadata.titles else ""

    # 同じ書籍に2つの出典 ID が付かないように、目録のある書籍には新しい案を出さない。
    cataloged = _cataloged_books(repo_root, title)
    if cataloged:
        print("書名が目録の版の書名と一致する。新しい案は出さず、目録の出典 ID を使う。")
        for source_id, cataloged_title in cataloged:
            print(f"{source_id}（{cataloged_title}）を corpus に置くコマンド:")
            print(f"  {_cp_command(source, source_id)}")
        return 0

    suggestion = suggest_id(title)
    if suggestion.source_id is None:
        print("書名を ASCII で書けないので、案は出さない。出典 ID は作者が付ける")
    elif suggestion.source_id in _source_ids(repo_root):
        print(f"案が既存の出典 ID {suggestion.source_id} とぶつかるので、案は出さない。"
              "出典 ID は作者が付け直す")
    else:
        print(f"出典 ID の案: {suggestion.source_id}")
        if suggestion.edition is None:
            print("書名から版が分からなかった。第2版以降なら、出典 ID の末尾に -<版>e を付ける")
        print("corpus に置くコマンド:")
        print(f"  {_cp_command(source, suggestion.source_id)}")
    return 0


def _cataloged_books(repo_root: Path, title: str) -> list[tuple[str, str]]:
    """書名が一致する版を持つ目録の、出典 ID と、一致した版の書名。"""
    found = []
    for path in sorted((repo_root / "catalog" / "books").glob("*.md")):
        titles = (unquote(edition.get("title", "")) for edition in read_editions(path))
        matched = next((t for t in titles if titles_match(title, t)), None)
        if matched is not None:
            found.append((path.stem, matched))
    return found


def _source_ids(repo_root: Path) -> set[str]:
    return {path.stem for kind in KINDS for path in (repo_root / "catalog" / kind).glob("*.md")}


def _show_metadata(metadata: Metadata) -> None:
    fields = (
        ("書名", metadata.titles), ("著者", metadata.authors), ("出版社", metadata.publishers),
        ("出版日", metadata.dates), ("言語", metadata.languages), ("識別子", metadata.identifiers),
    )
    for label, values in fields:
        print(f"{label}: {'、'.join(values) or '（なし）'}")


def _cp_command(source: str, source_id: str) -> str:
    quoted = source.replace("'", "'\\''")
    return f"""cp '{quoted}' "$EXOCORTEX_CORPUS/books/{source_id}.epub\""""
