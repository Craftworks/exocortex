"""原典から目録を作るコマンド。契約は spec/catalog-command.md にある。"""
from __future__ import annotations

import os
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from catalog_compare import compare_with_catalog
from catalog_summary import write_summary
from catalog_writer import Bibliography, read_bibliography, render_catalog
from epub_isbn import search_isbns
from epub_metadata import Metadata, read_metadata
from epub_toc import TocEntry, read_toc
from extractor.errors import ExtractError
from extractor.model import ClaudeCodeModel
from extractor.frontmatter import read_editions, read_isbns, unquote
from extractor.preconditions import KINDS
from isbn_resolution import Outcome, Resolved, describe, resolve_isbns
from source_id import suggest_id, titles_match
from title_lookup import TitleLookup, online_title_lookup


def run_suggest_id(
    source: str, *, repo_root: Path, title_lookup: TitleLookup | None = None
) -> int:
    """EPUB のメタデータ、出典 ID の案、corpus に置くコマンドを表示する。ファイルは動かさない。"""
    try:
        metadata = read_metadata(Path(source))
        search = search_isbns(Path(source), metadata)
    except ExtractError as e:
        print(f"exocortex catalog: エラー: {e}", file=sys.stderr)
        return 2
    _show_metadata(metadata)
    title = metadata.titles[0] if metadata.titles else ""
    isbns = resolve_isbns(search.found, title, title_lookup or online_title_lookup)
    _show_isbns(isbns)

    # 同じ書籍に2つの出典 ID が付かないように、目録のある書籍には新しい案を出さない。
    by_isbn = _cataloged_by_isbn(repo_root, isbns)
    cataloged = _cataloged_books(repo_root, title)
    if by_isbn or cataloged:
        print("目録のある書籍に見える。新しい案は出さず、目録の出典 ID を使う")
        for source_id, isbn in by_isbn.items():
            print(f"{source_id}：見つけた ISBN {isbn} が、目録の版の ISBN と一致する")
        for source_id, cataloged_title in cataloged:
            print(f"{source_id}（{cataloged_title}）：書名が目録の版の書名と一致する")
        for source_id in dict.fromkeys([*by_isbn, *(i for i, _ in cataloged)]):
            print(f"{source_id} を corpus に置くコマンド:")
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


SUPPORTED_LANGUAGES = ("en", "ja")


def run_create(
    source_id: str, *, repo_root: Path, title_lookup: TitleLookup | None = None, model=None
) -> int:
    """corpus の原典から、目録 catalog/books/<出典ID>.md を書く。"""
    if (error := _mismatch_error(source_id, repo_root, creating=True)):
        print(f"exocortex catalog: エラー: {error}", file=sys.stderr)
        return 2
    source = _read_source(source_id, repo_root, title_lookup)
    if isinstance(source, int):
        return source
    target = source.target
    for resolved in source.isbns:
        if resolved.outcome is Outcome.MISMATCH:
            print(f"exocortex catalog: 警告: {describe(resolved)}", file=sys.stderr)
    summary = write_summary(model if model is not None else ClaudeCodeModel(),
                            source.bibliography, source.toc)
    if summary.warning:
        print(f"exocortex catalog: 警告: {summary.warning}。概要は「未記入」にした", file=sys.stderr)
    content = render_catalog(source_id, source.bibliography, source.toc, date.today(),
                             source.isbns, source.other_identifiers, summary.text)
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        # 概要の呼び出しの間に目録ができていても、書き換えない。
        with target.open("x", encoding="utf-8") as f:
            f.write(content)
    except FileExistsError:
        print(f"exocortex catalog: エラー: {target.relative_to(repo_root)} が、実行中に作られた。"
              "目録は書き換えない", file=sys.stderr)
        return 2
    print(f"目録を書いた: {target.relative_to(repo_root)}")
    return 0


def run_compare(
    source_id: str, *, repo_root: Path, title_lookup: TitleLookup | None = None
) -> int:
    """原典と目録 catalog/books/<出典ID>.md を比べて、違いを報告する。目録は書き換えない。"""
    if (error := _mismatch_error(source_id, repo_root, creating=False)):
        print(f"exocortex catalog: エラー: {error}", file=sys.stderr)
        return 2
    source = _read_source(source_id, repo_root, title_lookup)
    if isinstance(source, int):
        return source
    return _report_comparison(source.target, repo_root, source.bibliography, source.toc,
                              source.isbns)


def _mismatch_error(source_id: str, repo_root: Path, *, creating: bool) -> str | None:
    """動作と目録の有無が合わないときのメッセージ。原典を読む前に判定する。"""
    try:
        _check_source_id(source_id)
    except ExtractError as e:
        return str(e)
    path = repo_root / "catalog" / "books" / f"{source_id}.md"
    shown = path.relative_to(repo_root)
    if creating and path.exists():
        return f"目録 {shown} がすでにある。書き換えない。原典と比べるときは --compare を使う"
    if not creating and not path.exists():
        return f"目録 {shown} がない。目録を作るときは --create を使う"
    return None


@dataclass
class _Source:
    target: Path
    bibliography: Bibliography
    toc: list[TocEntry]
    isbns: list[Resolved]
    other_identifiers: list[str]


def _read_source(
    source_id: str, repo_root: Path, title_lookup: TitleLookup | None
) -> _Source | int:
    """原典を読んで、作る場合と照合する場合に共通のものをそろえる。エラーなら終了コード 2。"""
    try:
        _check_source_id(source_id)
        target = repo_root / "catalog" / "books" / f"{source_id}.md"
        _check_not_in_other_kinds(source_id, target, repo_root)
        epub_path = _find_epub(source_id)
        metadata = read_metadata(epub_path)
        if metadata.language not in SUPPORTED_LANGUAGES:
            raise ExtractError(
                f"原典の言語（dc:language）が {metadata.language or '（なし）'} で、"
                "en でも ja でもない。目録が対応する言語は英語と日本語だけである"
            )
        toc = read_toc(epub_path)
        search = search_isbns(epub_path, metadata)
    except ExtractError as e:
        print(f"exocortex catalog: エラー: {e}", file=sys.stderr)
        return 2
    bibliography = read_bibliography(metadata, metadata.language)
    isbns = resolve_isbns(search.found, bibliography.title, title_lookup or online_title_lookup)
    return _Source(target, bibliography, toc, isbns, search.other_identifiers)


def _check_source_id(source_id: str) -> None:
    # 出典 ID はファイル名になる。目録や corpus の外を指せないよう、パスの要素を拒む。
    if not source_id or source_id.startswith(".") or any(c in source_id for c in "/\\\0"):
        raise ExtractError(f"出典 ID {source_id!r} にパスの要素が含まれている")


def _report_comparison(
    target: Path, repo_root: Path, bibliography: Bibliography, toc: list[TocEntry],
    isbns: list[Resolved],
) -> int:
    """目録がある出典は書き換えず、原典との違いを報告する。違いがあれば 1。"""
    try:
        comparison = compare_with_catalog(target, bibliography, toc, isbns)
    except ExtractError as e:
        print(f"exocortex catalog: エラー: {e}", file=sys.stderr)
        return 2
    print(f"原典と目録を照合した: {target.relative_to(repo_root)}（目録は書き換えない）")
    for line in comparison.lines:
        print(line)
    if comparison.differences:
        print(f"違いが {comparison.differences} 件ある")
        return 1
    print("違いはなかった")
    return 0


def _check_not_in_other_kinds(source_id: str, target: Path, repo_root: Path) -> None:
    """books 以外にある出典 ID は、books の目録として作らない。books の目録は照合の対象になる。"""
    if not target.exists() and source_id in _source_ids(repo_root):
        raise ExtractError(f"出典 ID {source_id} は、books 以外の目録にすでにある")


def _find_epub(source_id: str) -> Path:
    """corpus の books/<出典ID>.epub。EPUB と PDF が両方あれば EPUB を使う。"""
    corpus = os.environ.get("EXOCORTEX_CORPUS", "")
    if not corpus:
        raise ExtractError("環境変数 EXOCORTEX_CORPUS が設定されていない。corpus の場所を設定する")
    if not Path(corpus).is_dir():
        raise ExtractError(f"EXOCORTEX_CORPUS の {corpus} がディレクトリではない")
    books = Path(corpus) / "books"
    epub = books / f"{source_id}.epub"
    if epub.is_file():
        return epub
    if (books / f"{source_id}.pdf").is_file():
        raise ExtractError(
            f"corpus にあるのは PDF の原典 books/{source_id}.pdf だけである。"
            "目録は EPUB の原典からだけ作る。EPUB を手に入れる"
        )
    raise ExtractError(f"corpus に原典 books/{source_id}.epub がない")


def _cataloged_books(repo_root: Path, title: str) -> list[tuple[str, str]]:
    """書名が一致する版を持つ目録の、出典 ID と、一致した版の書名。"""
    found = []
    for path in sorted((repo_root / "catalog" / "books").glob("*.md")):
        titles = (unquote(edition.get("title", "")) for edition in read_editions(path))
        matched = next((t for t in titles if titles_match(title, t)), None)
        if matched is not None:
            found.append((path.stem, matched))
    return found


def _cataloged_by_isbn(repo_root: Path, isbns: list[Resolved]) -> dict[str, str]:
    """見つけた ISBN が、版の ISBN と一致する目録の出典 ID と、一致した ISBN。"""
    found = {r.isbn for r in isbns}
    matched = {}
    for path in sorted((repo_root / "catalog" / "books").glob("*.md")):
        common = sorted(found & set(read_isbns(path)))
        if common:
            matched[path.stem] = common[0]
    return matched


def _show_isbns(isbns: list[Resolved]) -> None:
    if not isbns:
        print("ISBN: 見つからなかった")
    for resolved in isbns:
        print(f"{describe(resolved)} format: {resolved.format}")
        if resolved.outcome is Outcome.MISMATCH:
            print(f"exocortex catalog: 警告: {describe(resolved)}", file=sys.stderr)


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
