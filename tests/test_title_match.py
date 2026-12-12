"""spec/catalog-command.md のテスト5「書名との一致」と、テスト1のうち ISBN による一致。

書名を引く部品は偽物に替える。本物の部品は、通信の関数を替えて確かめる。
"""
from __future__ import annotations

import urllib.request
from functools import partial
from urllib.error import URLError

import pytest

import title_lookup
from support.epub import Section
from support.fake_lookup import NDL, OPEN_LIBRARY, FakeTitleLookup, record
from title_lookup import online_title_lookup

PRINT = "9781732102217"
JAPANESE = "9784274067495"
FRONT_MATTER = [
    Section("Copyright", [f"ISBN {PRINT}"]),
    Section("1: Introduction", ["Synthetic text."]),
]


@pytest.fixture
def make_catalog(cli, corpus):
    def call(lookup, sections=FRONT_MATTER, *, title="Synthetic Book", **options):
        corpus.add_epub("synthetic-book", sections, title=title, **options)
        return cli("catalog", "--create", "synthetic-book", title_lookup=lookup)

    return call


def catalog_text(repo):
    return (repo.root / "catalog" / "books" / "synthetic-book.md").read_text(encoding="utf-8")


def formats_block(repo):
    text = catalog_text(repo).split("\n---\n", 1)[0] + "\n"
    return text.split("    formats:", 1)[1]


def memo(repo):
    return catalog_text(repo).split("\n## 書誌メモ\n", 1)[1].split("\n## ", 1)[0]


def test_match_goes_into_formats_and_the_source_is_noted(make_catalog, repo):
    lookup = FakeTitleLookup({PRINT: record("Synthetic Book")})

    result = make_catalog(lookup)

    assert result.code == 0, result.err
    assert result.err == ""
    assert formats_block(repo) == f'\n      - format: print\n        isbn: "{PRINT}"\n'
    assert lookup.calls == [PRINT]
    line = next(line for line in memo(repo).splitlines() if PRINT in line)
    assert "一致" in line and "不一致" not in line and "一致しなかった" not in line
    assert OPEN_LIBRARY in line


@pytest.mark.parametrize("fetched, edition_title", [
    ("Synthetic Book: A Subtitle", "Synthetic Book"),
    ("Synthetic Book", "Synthetic Book, 2nd Edition: A Subtitle"),
    ("SYNTHETIC BOOK!", "Synthetic Book"),
    ("Synthetic  Book’s", "Synthetic Books"),
    ("Ｓｙｎｔｈｅｔｉｃ Ｂｏｏｋ", "Synthetic Book"),
])
def test_titles_are_compared_after_normalization_and_by_prefix(
    make_catalog, repo, fetched, edition_title
):
    result = make_catalog(FakeTitleLookup({PRINT: record(fetched)}), title=edition_title)

    assert result.code == 0, result.err
    assert PRINT in formats_block(repo)
    assert result.err == ""


def test_mismatch_is_kept_out_of_formats_noted_and_warned(make_catalog, repo):
    lookup = FakeTitleLookup({PRINT: record("A Completely Different Book")})

    result = make_catalog(lookup)

    assert result.code == 0, result.err
    assert formats_block(repo) == " []\n"
    line = next(line for line in memo(repo).splitlines() if PRINT in line)
    assert "A Completely Different Book" in line
    assert "formats に入れていない" in line
    assert "警告" in result.err and PRINT in result.err
    assert "A Completely Different Book" in result.err


def test_unconfirmed_goes_into_formats_as_unknown_and_is_noted(make_catalog, repo):
    result = make_catalog(FakeTitleLookup())

    assert result.code == 0, result.err
    assert formats_block(repo) == f'\n      - format: unknown\n        isbn: "{PRINT}"\n'
    line = next(line for line in memo(repo).splitlines() if PRINT in line)
    assert "書名との一致は未確認" in line
    assert result.err == ""


def test_each_isbn_gets_its_own_result(make_catalog, repo):
    lookup = FakeTitleLookup({
        PRINT: record("Synthetic Book"),
        JAPANESE: record("Another Book"),
    })

    result = make_catalog(lookup, [
        Section("Copyright", [f"ISBN {PRINT}", f"ISBN {JAPANESE}"]),
        Section("1: Introduction", ["Synthetic text."]),
    ])

    assert result.code == 0, result.err
    assert PRINT in formats_block(repo) and JAPANESE not in formats_block(repo)
    assert JAPANESE in result.err


@pytest.mark.parametrize("physical_format, expected", [
    ("Paperback", "print"),
    ("paperback", "print"),
    ("Hardcover", "print"),
    ("Mass Market Paperback", "print"),
    ("ebook", "ebook"),
    ("Ebook", "ebook"),
    ("Audio CD", "unknown"),
    ("", "unknown"),
    (None, "unknown"),
])
def test_format_comes_from_physical_format(make_catalog, repo, physical_format, expected):
    make_catalog(FakeTitleLookup({PRINT: record("Synthetic Book", physical_format)}))

    assert f"format: {expected}\n" in formats_block(repo)


def test_format_is_unknown_when_looked_up_at_the_national_diet_library(make_catalog, repo):
    lookup = FakeTitleLookup({JAPANESE: record("日本語の本", None, NDL)})

    result = make_catalog(lookup, [
        Section("奥付", [f"ISBN{JAPANESE}"]), Section("第1章 はじめに", ["本文。"]),
    ], title="日本語の本", lang="ja")

    assert result.code == 0, result.err
    assert formats_block(repo) == f'\n      - format: unknown\n        isbn: "{JAPANESE}"\n'
    assert NDL in memo(repo)


def test_a_catalog_is_written_without_a_title_to_compare(make_catalog, repo):
    # メタデータに書名がなければ、比べられない。
    result = make_catalog(FakeTitleLookup({PRINT: record("Synthetic Book")}), title="")

    assert result.code == 0, result.err
    assert "書名との一致は未確認" in memo(repo)


# --- 本物の部品。通信の関数だけを替える ---------------------------------------------------


class Fetcher:
    def __init__(self, responses: dict[str, bytes]):
        self.responses = responses
        self.urls: list[str] = []

    def __call__(self, url):
        self.urls.append(url)
        return self.responses.get(url)


OPEN_LIBRARY_URL = "https://openlibrary.org/isbn/{}.json"
NDL_URL = "https://ndlsearch.ndl.go.jp/api/opensearch?isbn={}"
NDL_REPLY = (
    '<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>NDL</title>'
    "<item><title>日本語の本</title></item></channel></rss>"
).encode()


def test_open_library_gives_title_and_physical_format():
    fetcher = Fetcher({
        OPEN_LIBRARY_URL.format(PRINT):
            b'{"title": "Synthetic Book", "physical_format": "paperback", "pages": 10}'
    })

    found = online_title_lookup(PRINT, fetch=fetcher)

    assert found == title_lookup.TitleRecord("Synthetic Book", "paperback", OPEN_LIBRARY)
    assert fetcher.urls == [OPEN_LIBRARY_URL.format(PRINT)]


def test_a_9784_isbn_missing_at_open_library_is_looked_up_at_the_national_diet_library():
    fetcher = Fetcher({NDL_URL.format(JAPANESE): NDL_REPLY})

    found = online_title_lookup(JAPANESE, fetch=fetcher)

    assert found == title_lookup.TitleRecord("日本語の本", None, NDL)
    assert fetcher.urls == [OPEN_LIBRARY_URL.format(JAPANESE), NDL_URL.format(JAPANESE)]


def test_a_9784_isbn_found_at_open_library_is_not_looked_up_again():
    fetcher = Fetcher({OPEN_LIBRARY_URL.format(JAPANESE): b'{"title": "Book"}'})

    found = online_title_lookup(JAPANESE, fetch=fetcher)

    assert found is not None and found.source == OPEN_LIBRARY and found.physical_format is None
    assert fetcher.urls == [OPEN_LIBRARY_URL.format(JAPANESE)]


def test_other_isbns_are_not_looked_up_at_the_national_diet_library():
    fetcher = Fetcher({NDL_URL.format(PRINT): NDL_REPLY})

    assert online_title_lookup(PRINT, fetch=fetcher) is None
    assert fetcher.urls == [OPEN_LIBRARY_URL.format(PRINT)]


@pytest.mark.parametrize("reply", [b"", b"not json", b"[]", b'{"title": ""}', b'{"title": 5}'])
def test_unusable_replies_are_not_found(reply):
    assert online_title_lookup(PRINT, fetch=Fetcher({OPEN_LIBRARY_URL.format(PRINT): reply})) is None


@pytest.mark.parametrize("reply", [b"", b"<rss", b"<rss><channel></channel></rss>"])
def test_unusable_national_diet_library_replies_are_not_found(reply):
    assert online_title_lookup(JAPANESE, fetch=Fetcher({NDL_URL.format(JAPANESE): reply})) is None


def test_invisible_code_points_are_removed_from_a_looked_up_title():
    fetcher = Fetcher({OPEN_LIBRARY_URL.format(PRINT): '{"title": "Syn\\u200bthetic\\n Book"}'.encode()})

    found = online_title_lookup(PRINT, fetch=fetcher)

    assert found is not None and found.title == "Synthetic Book"


def test_a_catalog_is_written_when_the_network_is_down(make_catalog, repo):
    down = partial(online_title_lookup, fetch=lambda url: None)

    result = make_catalog(down)

    assert result.code == 0, result.err
    assert PRINT in formats_block(repo)
    assert "書名との一致は未確認" in memo(repo)


def test_fetch_sets_a_timeout_and_treats_a_network_error_as_not_found(monkeypatch):
    seen = {}

    def unreachable(request, timeout=None):
        seen["url"] = request.full_url
        seen["timeout"] = timeout
        raise URLError("offline")

    monkeypatch.setattr(urllib.request, "urlopen", unreachable)

    assert title_lookup.fetch(OPEN_LIBRARY_URL.format(PRINT)) is None
    assert seen["timeout"] == title_lookup.TIMEOUT_SECONDS
    assert seen["url"] == OPEN_LIBRARY_URL.format(PRINT)


@pytest.mark.parametrize("error", [TimeoutError("slow"), ConnectionResetError("reset")])
def test_fetch_treats_timeouts_and_resets_as_not_found(monkeypatch, error):
    def failing(request, timeout=None):
        raise error

    monkeypatch.setattr(urllib.request, "urlopen", failing)

    assert title_lookup.fetch(OPEN_LIBRARY_URL.format(PRINT)) is None


# --- --suggest ---------------------------------------------------------------------------


@pytest.fixture
def suggest(cli, tmp_path):
    from support.epub import build_epub

    def call(lookup, sections=FRONT_MATTER, *, title="Synthetic Book", **options):
        path = tmp_path / "downloads" / "downloaded.epub"
        build_epub(path, sections, title=title, **options)
        return cli("catalog", "--suggest", str(path), title_lookup=lookup)

    return call


def add_catalog_with_isbn(repo, source_id, isbn, title="Unrelated Title"):
    path = repo.root / "catalog" / "books" / f"{source_id}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "---\n"
        f"id: {source_id}\n"
        "status: undecided\n"
        "confirmed_on: 2026-12-11\n"
        "editions:\n"
        "  - lang: en\n"
        "    edition: 1\n"
        f'    title: "{title}"\n'
        "    reference: true\n"
        "    formats:\n"
        "      - format: print\n"
        f'        isbn: "{isbn}"\n'
        "---\n\n# Book\n",
        encoding="utf-8",
    )


def test_suggest_id_shows_the_isbn_and_the_result(suggest):
    result = suggest(FakeTitleLookup({PRINT: record("Synthetic Book")}))

    assert result.code == 0, result.err
    line = next(line for line in result.out.splitlines() if PRINT in line)
    assert "一致" in line and OPEN_LIBRARY in line and "format: print" in line
    assert "出典 ID の案: synthetic-book\n" in result.out


def test_suggest_id_warns_about_a_mismatch(suggest):
    result = suggest(FakeTitleLookup({PRINT: record("A Completely Different Book")}))

    assert result.code == 0, result.err
    assert "A Completely Different Book" in result.out
    assert "警告" in result.err


def test_suggest_id_says_when_no_isbn_was_found(suggest):
    result = suggest(FakeTitleLookup(), [Section("1: Introduction", ["Synthetic text."])])

    assert "ISBN: 見つからなかった" in result.out


def test_suggest_id_shows_the_catalog_whose_edition_has_the_same_isbn(suggest, repo, tmp_path):
    add_catalog_with_isbn(repo, "chosen-by-author", PRINT)
    # 書名は目録と一致しないので、一致の根拠は ISBN だけである。
    result = suggest(FakeTitleLookup({PRINT: record("Synthetic Book")}), title="Synthetic Book")

    assert result.code == 0, result.err
    source = tmp_path / "downloads" / "downloaded.epub"
    assert f"""cp '{source}' "$EXOCORTEX_CORPUS/books/chosen-by-author.epub\"""" in result.out
    assert result.out.count("cp ") == 1
    assert "chosen-by-author" in result.out and PRINT in result.out
    assert "出典 ID の案:" not in result.out


def test_suggest_id_matches_an_isbn_written_with_hyphens_in_the_catalog(suggest, repo):
    add_catalog_with_isbn(repo, "chosen-by-author", "978-1-7321022-1-7")

    result = suggest(FakeTitleLookup())

    assert '/books/chosen-by-author.epub"' in result.out


def test_suggest_id_shows_each_catalog_once_when_isbn_and_title_both_match(suggest, repo):
    add_catalog_with_isbn(repo, "chosen-by-author", PRINT, title="Synthetic Book")

    result = suggest(FakeTitleLookup())

    assert result.out.count("cp ") == 1


def test_suggest_id_ignores_catalogs_with_other_isbns(suggest, repo):
    add_catalog_with_isbn(repo, "someone-else", JAPANESE)

    result = suggest(FakeTitleLookup())

    assert "出典 ID の案: synthetic-book\n" in result.out
    assert "someone-else" not in result.out
