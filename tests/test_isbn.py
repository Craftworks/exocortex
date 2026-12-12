"""spec/catalog-command.md のテスト4「ISBN」。

見つけた ISBN が書名と一致するかどうか（チケット 03 のテスト5）は test_title_match.py にある。
ここでは、どの ISBN を見つけて、どれを捨てるかを確かめる。書名を引く部品は、見つけた ISBN を
そのまま一致にする偽物である。
"""
from __future__ import annotations

import re

import pytest

from support.epub import Section
from support.fake_lookup import FakeTitleLookup, record

PRINT = "9781732102217"  # ISBN-10 は 173210221X
JAPANESE = "9784274067495"  # ISBN-10 は 4274067491
OTHER = "9780306406157"
CHAPTER_TEXT = "ISBN 978-0-306-40615-7"


class EveryIsbnMatches(FakeTitleLookup):
    def __call__(self, isbn):
        self.calls.append(isbn)
        return record("Synthetic Book")


@pytest.fixture
def lookup():
    return EveryIsbnMatches()


@pytest.fixture
def make_catalog(cli, corpus, repo, lookup):
    def call(sections=None, **options):
        corpus.add_epub("synthetic-book", sections, title="Synthetic Book", **options)
        return cli("catalog", "--create", "synthetic-book", title_lookup=lookup)

    return call


def catalog_text(repo):
    return (repo.root / "catalog" / "books" / "synthetic-book.md").read_text(encoding="utf-8")


def isbns_in_formats(repo):
    return re.findall(r'^        isbn: "(\w+)"$', catalog_text(repo), re.MULTILINE)


def memo(repo):
    return catalog_text(repo).split("\n## 書誌メモ\n", 1)[1].split("\n## ", 1)[0]


@pytest.mark.parametrize("identifier", [
    f"urn:isbn:{PRINT}", f"isbn:{PRINT}", PRINT, "978-1-7321022-1-7", "ISBN 978-1-7321022-1-7",
])
def test_finds_an_isbn_in_the_metadata_identifiers(make_catalog, repo, lookup, identifier):
    result = make_catalog(identifiers=[identifier])

    assert result.code == 0, result.err
    assert isbns_in_formats(repo) == [PRINT]
    assert lookup.calls == [PRINT]
    assert "メタデータ" in memo(repo)


@pytest.mark.parametrize("text", [
    f"ISBN-13: 978-1-7321022-1-7",
    f"ISBN {PRINT}",
    "ISBN978-1-7321022-1-7",
    "ＩＳＢＮ９７８‐１‐７３２１０２２‐１‐７",
    "ISBN 978-1-7321022-1-7.",
])
def test_finds_an_isbn_in_the_front_matter(make_catalog, repo, text):
    result = make_catalog([
        Section("Cover Page"),
        Section("Copyright", ["Copyright 2021 Example Press.", text]),
        Section("1: Introduction", ["Synthetic text."]),
    ])

    assert result.code == 0, result.err
    assert isbns_in_formats(repo) == [PRINT]
    assert "「Copyright」" in memo(repo)


def test_finds_an_isbn_in_the_back_matter(make_catalog, repo):
    result = make_catalog([
        Section("1: Introduction", ["Synthetic text."]),
        Section("奥付", ["初版発行", "ISBN978-4-274-06749-5 C3055"]),
    ], lang="ja")

    assert result.code == 0, result.err
    assert isbns_in_formats(repo) == [JAPANESE]
    assert "「奥付」" in memo(repo)


def test_does_not_pick_an_isbn_in_a_numbered_chapter(make_catalog, repo, lookup):
    result = make_catalog([
        Section("Copyright", [f"ISBN {PRINT}"]),
        Section("1: Introduction", ["See the book.", CHAPTER_TEXT]),
        Section("1.1 A Section", [CHAPTER_TEXT], depth=1),
        Section("Part I: Basics"),
        Section("2: Basics", [CHAPTER_TEXT], depth=1),
        Section("Chapter 3 Third", [CHAPTER_TEXT]),
        Section("第4章 四つ目", [CHAPTER_TEXT]),
    ])

    assert result.code == 0, result.err
    assert isbns_in_formats(repo) == [PRINT]
    assert lookup.calls == [PRINT]


def test_does_not_search_documents_outside_the_table_of_contents(make_catalog, repo, lookup):
    make_catalog([
        Section("Copyright", [f"ISBN {PRINT}"], in_nav=False),
        Section("1: Introduction", ["Synthetic text."]),
    ])

    assert isbns_in_formats(repo) == []
    assert lookup.calls == []


@pytest.mark.parametrize("text", [
    "ISBN 978-1-7321022-1-8",  # ISBN-13 のチェックディジットが違う
    "ISBN 1732102202",  # ISBN-10 のチェックディジットが違う
    "Order 2021 12345 67890",
    "ISBN 97817321022170",  # 14桁
    "No. 9781732102217X",  # 数字の後ろに文字が続く
    "A9781732102217",  # 数字の前に文字が続く（ISBN の表記でない）
])
def test_discards_strings_that_fail_the_check_digit_or_are_not_standalone(
    make_catalog, repo, lookup, text
):
    make_catalog([Section("Copyright", [text]), Section("1: Introduction", ["Text."])])

    assert isbns_in_formats(repo) == []
    assert lookup.calls == []
    assert "formats: []" in catalog_text(repo)


def test_a_uuid_is_not_taken_for_an_isbn(make_catalog, repo, lookup):
    make_catalog(identifiers=["urn:uuid:00000000-0000-4000-8000-000000000000"])

    assert lookup.calls == []


def test_isbn_10_is_converted_to_13_digits_and_duplicates_are_removed(make_catalog, repo, lookup):
    make_catalog(
        [
            Section("Copyright", ["ISBN-10: 1-7321022-1-X", "ISBN-13: 978-1-7321022-1-7",
                                  "ISBN 080442957X"]),
            Section("Colophon", [f"ISBN {PRINT}"]),
        ],
        identifiers=["173210221X"],
    )

    assert isbns_in_formats(repo) == [PRINT, "9780804429573"]
    assert lookup.calls == [PRINT, "9780804429573"]


def test_notes_where_each_isbn_was_found(make_catalog, repo):
    make_catalog(
        [Section("Copyright", [f"ISBN {PRINT}"]), Section("1: Introduction", ["Text."])],
        identifiers=[f"urn:isbn:{PRINT}", f"urn:isbn:{JAPANESE}"],
    )

    notes = [line for line in memo(repo).splitlines() if PRINT in line]
    assert len(notes) == 1
    assert "メタデータ" in notes[0] and "「Copyright」" in notes[0]


def test_identifiers_that_are_not_isbns_are_written_in_the_memo_only(make_catalog, repo, lookup):
    make_catalog(identifiers=["B09B8LFKQL", "calibre:abc-123"])

    text = catalog_text(repo)
    assert "B09B8LFKQL" in memo(repo)
    assert "calibre:abc-123" in memo(repo)
    assert "00000000-0000-4000-8000-000000000000" in memo(repo)
    assert "B09B8LFKQL" not in text.split("\n## 書誌メモ\n")[0]
    assert lookup.calls == []


def test_invisible_code_points_do_not_hide_or_split_an_isbn(make_catalog, repo):
    make_catalog([
        Section("Copyright", ["ISBN 978​-1-7321022‮-1-7"]),
        Section("1: Introduction", ["Text."]),
    ])

    assert isbns_in_formats(repo) == [PRINT]


def test_the_text_that_was_searched_is_not_written_to_the_output(make_catalog, repo):
    result = make_catalog([
        Section("Copyright", ["A distinctive synthetic sentence.", f"ISBN {PRINT}"]),
        Section("1: Introduction", ["Text."]),
    ])

    assert "distinctive synthetic sentence" not in catalog_text(repo)
    assert "distinctive synthetic sentence" not in result.out + result.err


@pytest.mark.parametrize("written", ["ISBN 1301234567", "ISBN1301234567", "ISBN-10: 1301234567",
                                     "ISBN 1001234561", "ISBN 13 9781301234561"])
def test_an_isbn_10_that_starts_like_a_label_suffix_is_still_found(make_catalog, repo, written):
    # `ISBN 13...` の `13` は、ラベルの一部ではなく、ISBN の先頭かもしれない。
    make_catalog([Section("Copyright", [written]), Section("1: Introduction", ["Text."])])

    assert len(isbns_in_formats(repo)) == 1
