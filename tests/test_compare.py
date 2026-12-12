"""spec/catalog-command.md のテスト7「原典との照合」。

目録がある出典に `catalog --compare <出典ID>` を実行したときの、終了コード、報告、目録が変わらないこと。
"""
from __future__ import annotations

import pytest

from support.epub import Section
from support.fake_lookup import FakeTitleLookup, record
from support.fake_summary_model import FakeSummaryModel

PRINT = "9781732102217"
EBOOK = "9780306406157"

SECTIONS = [
    Section("Cover Page", ["cover."]),
    Section("1: Introduction", ["BODY-ONE secret text."]),
    Section("Isn’t  It   Odd", ["BODY-TWO secret text."]),
    Section("2. Second Chapter", ["BODY-THREE secret text."]),
]
OPTIONS = dict(
    title="Synthetic Book", authors=["Ada Example"], publisher="Example Press",
    date="2021-07-25T00:00:00+00:00",
)


def catalog_path(repo, source_id="synthetic-book"):
    return repo.root / "catalog" / "books" / f"{source_id}.md"


def write_catalog(
    repo, *, toc=("Cover Page", "1 Introduction", "Isn't It Odd", "2 Second Chapter"),
    title="Synthetic Book", authors='["Ada Example"]', publisher='"Example Press"', year="2021",
    isbns=(PRINT,), toc_section=True, extra_editions="",
):
    formats = "    formats:\n" + "".join(
        f'      - format: print\n        isbn: "{i}"\n' for i in isbns
    ) if isbns else "    formats: []\n"
    text = (
        "---\nid: synthetic-book\nstatus: adopted\nconfirmed_on: 2026-12-11\neditions:\n"
        f"{extra_editions}"
        f'  - lang: en\n    edition: 1\n    title: "{title}"\n    authors: {authors}\n'
        f"    publisher: {publisher}\n    year: {year}\n    reference: true\n{formats}"
    )
    text += "---\n\n# Synthetic Book\n\n## 概要\n\n概要。\n\n## 判定\n\n採用。\n\n"
    if toc_section:
        text += "## 目次 (en)\n\n合成の目次。\n\n" + "".join(f"- {t}\n" for t in toc)
    path = catalog_path(repo)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


@pytest.fixture
def lookup():
    return FakeTitleLookup({PRINT: record("Synthetic Book"), EBOOK: record("Synthetic Book")})


@pytest.fixture
def compare(cli, corpus, repo, lookup):
    """合成の EPUB（ISBN は PRINT）を置き、目録がある出典に catalog を実行する関数を返す。"""
    model = FakeSummaryModel()

    def call(sections=SECTIONS, **options):
        corpus.add_epub("synthetic-book", sections, **{
            "identifiers": [f"urn:isbn:{PRINT}"], **OPTIONS, **options})
        result = cli("catalog", "--compare", "synthetic-book", title_lookup=lookup, model=model)
        assert model.prompts == []  # 照合では概要を書かせない
        return result

    return call


def test_reports_no_difference_with_exit_0_and_leaves_the_catalog_alone(compare, repo):
    path = write_catalog(repo)
    before = path.read_bytes()

    result = compare()

    assert result.code == 0, result.out + result.err
    assert "違いはなかった" in result.out
    assert path.read_bytes() == before
    assert repo.snapshot().keys() == {"catalog/books/synthetic-book.md"}


def test_does_not_report_delimiter_apostrophe_or_whitespace_differences(compare, repo):
    # 原典は「1: Introduction」「Isn’t  It   Odd」「2. Second Chapter」、
    # 目録は「1 Introduction」「Isn't It Odd」「2 Second Chapter」と書いている。
    write_catalog(repo)

    result = compare()

    assert result.code == 0
    assert "1: Introduction" not in result.out
    assert "Isn" not in result.out


def test_reports_toc_entries_that_differ_even_after_normalizing(compare, repo):
    write_catalog(repo, toc=("Cover Page", "1 Introduction", "Isnt It Odd", "2 Second Chapter"))

    result = compare()

    assert result.code == 1
    assert "違う項目：原典「Isn’t  It   Odd」、目録「Isnt It Odd」" in result.out


def test_reports_entries_found_on_only_one_side(compare, repo):
    write_catalog(repo, toc=("1 Introduction", "Isn't It Odd", "2 Second Chapter", "Appendix Z"))

    result = compare()

    assert result.code == 1
    assert "原典にしかない項目：Cover Page" in result.out
    assert "目録にしかない項目：Appendix Z" in result.out


def test_reports_entries_in_a_different_order(compare, repo):
    write_catalog(repo, toc=("Cover Page", "2 Second Chapter", "1 Introduction", "Isn't It Odd"))

    result = compare()

    assert result.code == 1
    assert "順番の違う項目" in result.out
    assert "原典にしかない" not in result.out
    assert "目録にしかない" not in result.out


def test_reports_a_missing_toc_section_of_the_compared_edition(compare, repo):
    write_catalog(repo, toc_section=False)

    result = compare()

    assert result.code == 1
    assert "目次 (en)" in result.out
    assert "ない" in result.out


def test_stops_reading_the_toc_at_the_next_heading(compare, repo):
    path = write_catalog(repo)
    path.write_text(path.read_text(encoding="utf-8") + "\n### 注記\n\n- 目次ではないリスト\n",
                    encoding="utf-8")

    result = compare()

    assert result.code == 0, result.out


@pytest.mark.parametrize("field, catalog, expected", [
    ("title", "Another Book", "書名：原典は「Synthetic Book」、目録は「Another Book」"),
    ("authors", '["Bob Example"]', "著者：原典は「Ada Example」、目録は「Bob Example」"),
    ("publisher", '"Other Press"', "出版社：原典は「Example Press」、目録は「Other Press」"),
    ("year", "2019", "出版年：原典は「2021」、目録は「2019」"),
])
def test_reports_bibliography_differences(compare, repo, field, catalog, expected):
    write_catalog(repo, **{field: catalog})

    result = compare()

    assert result.code == 1
    assert expected in result.out.split("書誌情報：")[1].split("ISBN：")[0]


def test_accepts_a_subtitle_difference_in_the_title(compare, repo):
    write_catalog(repo, title="Synthetic Book: A Subtitle")

    assert compare().code == 0


def test_reports_a_missing_publisher_in_the_catalog(compare, repo):
    write_catalog(repo, publisher="null")

    result = compare()

    assert result.code == 1
    assert "出版社：原典は「Example Press」、目録はなし" in result.out


def test_reports_isbn_differences_in_both_directions(compare, repo):
    write_catalog(repo, isbns=(PRINT, EBOOK))

    result = compare()

    assert result.code == 1
    assert f"目録の formats にあるが、原典で見つからない：{EBOOK}" in result.out


def test_reports_an_isbn_found_in_the_original_but_not_in_the_catalog(
        compare, repo, lookup):
    write_catalog(repo, isbns=(PRINT,))

    result = compare(identifiers=[f"urn:isbn:{PRINT}", f"urn:isbn:{EBOOK}"])

    assert result.code == 1
    assert f"原典で見つけたが、目録の formats にない：{EBOOK}" in result.out


def test_reports_the_title_match_result_of_each_isbn(compare, repo, lookup):
    write_catalog(repo, isbns=(PRINT, EBOOK))
    lookup.records[EBOOK] = record("Completely Different Title")

    result = compare(identifiers=[f"urn:isbn:{PRINT}", f"urn:isbn:{EBOOK}"])

    assert result.code == 1
    assert f"ISBN {PRINT}：書名との一致は一致" in result.out
    assert f"ISBN {EBOOK}：書名が一致しない（引いた書名「Completely Different Title」）" in result.out


def test_an_unconfirmed_title_match_is_reported_but_is_not_a_difference(compare, repo, lookup):
    write_catalog(repo)
    lookup.records.clear()

    result = compare()

    assert result.code == 0
    assert f"ISBN {PRINT}：書名との一致は未確認" in result.out


# ISBN が原典と一致するが、reference: true ではなく、出版社が違う版。
MATCHING_EDITION = (
    "  - lang: en\n    edition: 1\n    title: \"Synthetic Book\"\n"
    "    authors: [\"Ada Example\"]\n    publisher: \"Other Press\"\n    year: 2021\n"
    f"    reference: false\n    formats:\n      - format: print\n        isbn: \"{PRINT}\"\n"
)


def test_compares_with_the_edition_whose_isbn_matches_the_original(compare, repo):
    # reference: true の版の ISBN は一致しない。ISBN が一致する版と比べて、出版社の違いが出る。
    write_catalog(repo, isbns=("9784274067495",), extra_editions=MATCHING_EDITION)

    result = compare()

    assert "ISBN が一致する版がない" not in result.out
    assert "出版社：原典は「Example Press」、目録は「Other Press」" in result.out


def test_falls_back_to_the_reference_edition_when_no_isbn_matches(compare, repo):
    write_catalog(repo, isbns=("9784274067495",))

    result = compare()

    assert result.code == 1
    assert "ISBN が一致する版がない" in result.out
    assert "reference: true の版" in result.out


def test_falls_back_to_the_reference_edition_when_the_original_has_no_isbn(compare, repo):
    write_catalog(repo)

    result = compare(identifiers=[])

    assert result.code == 1
    assert "ISBN が一致する版がない" in result.out


def test_never_prints_the_body_of_the_original(compare, repo):
    write_catalog(repo, toc=("1 Introduction",))

    result = compare()

    assert "secret text" not in result.out + result.err
    assert "BODY-" not in result.out + result.err


def test_stops_with_exit_2_when_the_original_is_missing(cli, corpus, repo):
    path = write_catalog(repo)
    before = path.read_bytes()

    result = cli("catalog", "--compare", "synthetic-book")

    assert result.code == 2
    assert path.read_bytes() == before


def test_stops_with_exit_2_when_the_catalog_has_no_edition(compare, repo):
    path = catalog_path(repo)
    path.parent.mkdir(parents=True)
    path.write_text("---\nid: synthetic-book\nstatus: adopted\n---\n\n# x\n", encoding="utf-8")

    result = compare()

    assert result.code == 2
