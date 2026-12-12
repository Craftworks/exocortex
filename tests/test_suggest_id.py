"""spec/catalog-command.md のテスト1「出典 ID の案」。ISBN による一致は test_title_match.py にある。"""
from __future__ import annotations

import shlex
import zipfile
from importlib import metadata

import pytest

from extractor import textize
from support.epub import Section, build_epub


@pytest.fixture
def suggest(cli, tmp_path):
    """corpus の外に合成の EPUB を作り、`catalog --suggest-id` を呼ぶ関数を返す。"""

    def call(title="Synthetic Book", *, name="downloaded.epub", **options):
        path = tmp_path / "downloads" / name
        build_epub(path, [Section("Chapter 1", ["Synthetic text."])], title=title, **options)
        return cli("catalog", "--suggest-id", str(path))

    return call


def cp_command(source, source_id):
    return f"""cp '{source}' "$EXOCORTEX_CORPUS/books/{source_id}.epub\""""


def test_shows_metadata_suggestion_and_cp_command_without_touching_files(
    suggest, corpus, repo, tmp_path
):
    result = suggest(
        "Synthetic Book", authors=["Ada Example", "Bob Example"], publisher="Example Press",
        date="2021-07-01", identifiers=["urn:asin:B000000000"],
    )

    assert result.code == 0, result.err
    for expected in ("Synthetic Book", "Ada Example", "Bob Example", "Example Press",
                     "2021-07-01", "en", "urn:asin:B000000000"):
        assert expected in result.out
    source = tmp_path / "downloads" / "downloaded.epub"
    assert cp_command(source, "synthetic-book") in result.out
    assert source.is_file()
    assert list(corpus.root.iterdir()) == []
    assert repo.snapshot() == {}


@pytest.mark.parametrize("title, source_id", [
    # 副題は落とす
    ("Release It!: Design and Deploy Production-Ready Software", "release-it"),
    ("Tidy First?: A Personal Exercise in Empirical Software Design", "tidy-first"),
    # 版の表記は書名から外し、第2版以降なら末尾に付ける
    ("A Philosophy of Software Design, 2nd Edition", "a-philosophy-of-software-design-2e"),
    ("Refactoring (Second Edition)", "refactoring-2e"),
    ("Release It!: Design and Deploy Production-Ready Software, 2nd Edition", "release-it-2e"),
    ("Building Microservices, 2nd Edition: Designing Fine-Grained Systems",
     "building-microservices-2e"),
    ("Synthetic Book - Third Edition", "synthetic-book-3e"),
    ("Synthetic Book 11th ed.", "synthetic-book-11e"),
    ("Synthetic Book, 1st Edition", "synthetic-book"),
    ("Synthetic Book (20th Anniversary Edition), 2nd Edition", "synthetic-book-2e"),
    ("Synthetic Book, 2nd ed", "synthetic-book-2e"),
    ("Synthetic Book, Thirteenth Edition", "synthetic-book-13e"),
    ("Synthetic Book, 2nd International Edition", "synthetic-book-2e"),
    ("Synthetic Book, 2E", "synthetic-book-2e"),
    ("Synthetic Book, 3/e", "synthetic-book-3e"),
    # 冠詞は落とさない
    ("The Pragmatic Programmer", "the-pragmatic-programmer"),
    # アポストロフィは詰める
    ("The Programmer's Brain", "the-programmers-brain"),
    ("The Programmer’s Brain", "the-programmers-brain"),
    # そのほかの記号は落とし、ハイフンは残す
    ("Domain-Driven Design Distilled", "domain-driven-design-distilled"),
    ("Node.js & C++ (Illustrated)™", "nodejs-c-illustrated"),
    ("Design—Patterns", "design-patterns"),
])
def test_suggestion_follows_the_naming_rules(suggest, title, source_id):
    result = suggest(title)

    assert result.code == 0, result.err
    assert f"出典 ID の案: {source_id}\n" in result.out
    assert f'/books/{source_id}.epub"' in result.out


@pytest.mark.parametrize("title, unknown", [
    ("Synthetic Book", True),
    ("Synthetic Book (20th Anniversary Edition)", True),
    ("Synthetic Book, Revised Edition", True),
    ("Synthetic Book, 1st Edition", False),
    ("Synthetic Book, 2nd Edition", False),
    ("Synthetic Book, 2E", False),
    ("Synthetic Book, 3/e", False),
])
def test_tells_when_the_edition_is_unknown(suggest, title, unknown):
    result = suggest(title)

    assert result.code == 0, result.err
    assert ("版が分からなかった" in result.out) is unknown
    if unknown:
        assert "出典 ID の案: synthetic-book\n" in result.out


@pytest.mark.parametrize("kind", ["standards", "books", "community", "experience"])
def test_collision_with_any_kind_of_source_id_gives_no_suggestion(suggest, repo, kind):
    repo.add_catalog("another-title", kind=kind)

    result = suggest("Another Title")

    assert result.code == 0, result.err
    assert "another-title" in result.out
    assert "ぶつか" in result.out
    assert "出典 ID の案:" not in result.out
    assert "cp " not in result.out


@pytest.mark.parametrize("title", ["合成の書籍", "Pokémon Design", "合成: Synthetic", "!?"])
def test_title_not_writable_in_ascii_gives_no_suggestion(suggest, title):
    result = suggest(title, lang="ja")

    assert result.code == 0, result.err
    assert "作者が" in result.out
    assert "出典 ID の案:" not in result.out
    assert "cp " not in result.out


@pytest.mark.parametrize("title", [
    "Synthetic Book",
    "SYNTHETIC BOOK: A Subtitle the Catalog Does Not Have",
    "Synthetic Book, 2nd Edition",
    "Ｓｙｎｔｈｅｔｉｃ　Ｂｏｏｋ",
])
def test_title_of_a_cataloged_book_reuses_its_source_id(suggest, repo, tmp_path, title):
    # add_catalog が置く版の書名は "Synthetic Book" である。
    repo.add_catalog("chosen-by-author", status="undecided")

    result = suggest(title)

    assert result.code == 0, result.err
    assert cp_command(tmp_path / "downloads" / "downloaded.epub", "chosen-by-author") in result.out
    assert result.out.count("cp ") == 1
    assert "出典 ID の案:" not in result.out


def test_title_of_any_edition_matches(suggest, repo):
    path = repo.root / "catalog" / "books" / "translated.md"
    path.parent.mkdir(parents=True)
    path.write_text(
        "---\n"
        "id: translated\n"
        "editions:\n"
        "  - lang: en\n"
        '    title: "Original Title"\n'
        "    reference: true\n"
        "  - lang: ja\n"
        '    title: "合成の書籍 ―副題"\n'
        "    reference: false\n"
        "---\n",
        encoding="utf-8",
    )

    result = suggest("合成の書籍", lang="ja")

    assert result.code == 0, result.err
    assert '/books/translated.epub"' in result.out


def test_every_matching_catalog_is_shown_with_its_title(suggest, repo):
    # 書名の一致は先頭の一致なので、短い書名は、別の書籍の目録にも当たる。
    # 作者が見分けられるように、一致した目録の書名も出す。
    repo.add_catalog("first-entry")
    repo.add_catalog("second-entry")

    result = suggest("Synthetic")

    assert result.code == 0, result.err
    assert '/books/first-entry.epub"' in result.out
    assert '/books/second-entry.epub"' in result.out
    assert "first-entry（Synthetic Book）" in result.out


@pytest.mark.parametrize("data", [None, b"", b"%PDF-1.7 synthetic", b"PK\x03\x04broken"])
def test_not_an_epub_stops_with_exit_code_2(cli, tmp_path, data):
    path = tmp_path / "not-a-book.epub"
    if data is not None:
        path.write_bytes(data)

    result = cli("catalog", "--suggest-id", str(path))

    assert result.code == 2
    assert "EPUB" in result.err
    assert "cp " not in result.out


def test_zip_without_epub_contents_stops_with_exit_code_2(cli, tmp_path):
    path = tmp_path / "archive.zip"
    with zipfile.ZipFile(path, "w") as zf:
        zf.writestr("readme.txt", "synthetic")

    result = cli("catalog", "--suggest-id", str(path))

    assert result.code == 2
    assert "EPUB" in result.err


def test_oversized_source_stops_with_exit_code_2(suggest, monkeypatch):
    monkeypatch.setattr(textize, "MAX_SOURCE_BYTES", 10)

    result = suggest()

    assert result.code == 2
    assert "上限" in result.err


def test_invisible_codepoints_are_removed_from_metadata(suggest):
    result = suggest("Syn​thetic Bo\U000e0041ok", authors=["Ada‮ Example"])

    assert result.code == 0, result.err
    assert "書名: Synthetic Book\n" in result.out
    assert "著者: Ada Example\n" in result.out
    assert "出典 ID の案: synthetic-book\n" in result.out


def test_path_with_a_quote_is_quoted_for_the_shell(suggest):
    result = suggest(name="author's copy.epub")

    command = next(line for line in result.out.splitlines() if line.strip().startswith("cp "))
    assert shlex.split(command)[1].endswith("/downloads/author's copy.epub")


def test_unmet_requirements_stop_catalog_with_exit_code_2(suggest, monkeypatch):
    def not_installed(name):
        raise metadata.PackageNotFoundError(name)

    monkeypatch.setattr(metadata, "version", not_installed)

    result = suggest()

    assert result.code == 2
    assert "requirements.txt" in result.err


def test_repeated_identifier_is_shown_once(suggest):
    result = suggest(identifiers=["B000000000", "B000000000"])

    assert result.out.count("B000000000") == 1
