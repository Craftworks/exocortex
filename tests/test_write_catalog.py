"""spec/catalog-command.md のテスト2「目録の書誌情報」とテスト3「目次」。

ISBN と書名との一致（test_isbn.py と test_title_match.py）、概要（test_summary.py）、原典との照合（test_compare.py）は含まない。
"""
from __future__ import annotations

from datetime import date

import pytest

from support.epub import Section


@pytest.fixture
def make_catalog(cli, corpus, repo):
    """corpus に合成の EPUB を置き、`catalog --create <出典ID>` を呼ぶ関数を返す。"""

    def call(sections=None, *, source_id="synthetic-book", **options):
        corpus.add_epub(source_id, sections, **options)
        return cli("catalog", "--create", source_id)

    return call


def catalog_text(repo, source_id="synthetic-book"):
    return (repo.root / "catalog" / "books" / f"{source_id}.md").read_text(encoding="utf-8")


def test_writes_bibliography_from_epub_metadata(make_catalog, repo):
    result = make_catalog(
        title="Synthetic Book, 2nd Edition: A Subtitle", authors=["Ada Example", "Bob Example"],
        publisher="Example Press", date="2021-07-25T00:00:00+00:00",
    )

    assert result.code == 0, result.err
    assert catalog_text(repo).startswith(
        "---\n"
        "id: synthetic-book\n"
        "status: undecided\n"
        f"confirmed_on: {date.today().isoformat()}\n"
        "editions:\n"
        "  - lang: en\n"
        "    edition: 2\n"
        '    title: "Synthetic Book, 2nd Edition: A Subtitle"\n'
        '    authors: ["Ada Example", "Bob Example"]\n'
        '    publisher: "Example Press"\n'
        "    year: 2021\n"
        "    reference: true\n"
        "    formats: []\n"
        "---\n\n"
        "# Synthetic Book, 2nd Edition: A Subtitle\n"
    )


def test_prefers_epub_when_pdf_exists_too(cli, corpus, repo):
    corpus.add("synthetic-book", "pdf", b"%PDF-1.4")
    corpus.add_epub("synthetic-book", title="From The EPUB")

    result = cli("catalog", "--create", "synthetic-book")

    assert result.code == 0, result.err
    assert "From The EPUB" in catalog_text(repo)


def test_stops_with_pdf_notice_when_only_pdf_exists(cli, corpus, repo):
    corpus.add("synthetic-book", "pdf", b"%PDF-1.4")

    result = cli("catalog", "--create", "synthetic-book")

    assert result.code == 2
    assert "PDF" in result.err
    assert repo.snapshot() == {}


def test_stops_when_no_source_exists(cli, corpus, repo):
    result = cli("catalog", "--create", "synthetic-book")

    assert result.code == 2
    assert "synthetic-book.epub" in result.err
    assert repo.snapshot() == {}


def test_stops_without_corpus_location(cli, repo):
    result = cli("catalog", "--create", "synthetic-book")

    assert result.code == 2
    assert "EXOCORTEX_CORPUS" in result.err


def test_does_not_rewrite_an_existing_catalog(cli, corpus, repo):
    path = repo.add_catalog("synthetic-book", status="adopted")
    before = path.read_bytes()
    corpus.add_epub("synthetic-book", title="Different Title")

    result = cli("catalog", "--create", "synthetic-book")

    assert result.code == 2
    assert "書き換えない" in result.err
    assert "--compare" in result.err
    assert path.read_bytes() == before


def test_stops_when_the_source_id_exists_in_another_kind(cli, corpus, repo):
    repo.add_catalog("synthetic-book", kind="community")
    corpus.add_epub("synthetic-book")

    result = cli("catalog", "--create", "synthetic-book")

    assert result.code == 2
    assert "books 以外" in result.err
    assert not (repo.root / "catalog" / "books" / "synthetic-book.md").exists()


@pytest.mark.parametrize("lang", ["en", "ja"])
def test_accepts_english_and_japanese(make_catalog, repo, lang):
    result = make_catalog(lang=lang)

    assert result.code == 0, result.err
    assert f"  - lang: {lang}\n" in catalog_text(repo)


@pytest.mark.parametrize("lang", ["fr", "de", "en-US", "zh"])
def test_stops_on_other_languages(make_catalog, repo, lang):
    result = make_catalog(lang=lang)

    assert result.code == 2
    assert lang in result.err
    assert repo.snapshot() == {}


def section(text, name):
    """「## <name>」の節の中身。次の見出しまで。"""
    body = text.split(f"\n## {name}\n", 1)[1]
    return body.split("\n## ", 1)[0].strip()


def test_has_undecided_judgement_and_summary_without_claim_summary(
    make_catalog, repo
):
    make_catalog()

    text = catalog_text(repo)
    assert section(text, "概要") == "合成の概要。"  # 偽物のモデルの既定の返答
    assert section(text, "判定") == "未判定"
    assert "章ごとの主張要約" not in text
    headings = [line for line in text.splitlines() if line.startswith("## ")]
    assert headings == ["## 概要", "## 判定", "## 書誌メモ", "## 目次 (en)"]


def test_unobtainable_items_are_null_and_noted_as_unconfirmed(make_catalog, repo):
    make_catalog(title="Synthetic Book")

    text = catalog_text(repo)
    assert "    edition: null\n" in text
    assert "    authors: null\n" in text
    assert "    publisher: null\n" in text
    assert "    year: null\n" in text
    memo = section(text, "書誌メモ")
    for item in ("authors", "publisher", "year"):
        assert f"{item}" in memo
    assert "未確認" in memo
    # 版が取れなかった理由
    assert "版の表記がない" in memo


def test_known_items_are_not_noted_as_unconfirmed(make_catalog, repo):
    make_catalog(
        title="Synthetic Book, 3rd Edition", authors=["Ada Example"], publisher="Example Press",
        date="2020",
    )

    memo = section(catalog_text(repo), "書誌メモ")
    assert "未確認の項目" not in memo
    assert "版の表記がない" not in memo
    assert "EPUB のメタデータ" in memo
    assert date.today().isoformat() in memo


def test_edition_one_is_not_null(make_catalog, repo):
    make_catalog(title="Synthetic Book, 1st Edition")

    assert "    edition: 1\n" in catalog_text(repo)


def test_special_characters_in_title_stay_valid(make_catalog, repo):
    make_catalog(title='Quote " and \\ backslash: 日本語')

    text = catalog_text(repo)
    assert '    title: "Quote \\" and \\\\ backslash: 日本語"\n' in text
    assert '# Quote " and \\ backslash: 日本語\n' in text


def test_only_authors_are_listed_as_authors(make_catalog, repo):
    make_catalog(metadata_xml=(
        '<dc:creator id="a">Ada Author</dc:creator>'
        '<meta refines="#a" property="role" scheme="marc:relators">aut</meta>'
        '<dc:creator id="e">Ed Editor</dc:creator>'
        '<meta refines="#e" property="role" scheme="marc:relators">edt</meta>'
        '<dc:creator>Norole Writer</dc:creator>'
        '<dc:creator xmlns:opf="http://www.idpf.org/2007/opf" opf:role="aut">Opf Author</dc:creator>'
        '<dc:creator xmlns:opf="http://www.idpf.org/2007/opf" opf:role="trl">Opf Translator</dc:creator>'
    ))

    assert '    authors: ["Ada Author", "Norole Writer", "Opf Author"]\n' in catalog_text(repo)


def test_year_comes_from_the_date_year(make_catalog, repo):
    make_catalog(date="2018-03-05T00:00:00+00:00")

    assert "    year: 2018\n" in catalog_text(repo)


def test_invisible_code_points_are_removed_from_the_title(make_catalog, repo):
    make_catalog(title="Synthetic​ Book‮")

    text = catalog_text(repo)
    assert '    title: "Synthetic Book"\n' in text
    assert "​" not in text and "‮" not in text


def toc_lines(repo, lang="en"):
    """「目次 (lang)」の節の、リストの行。"""
    body = section(catalog_text(repo), f"目次 ({lang})")
    return [line for line in body.splitlines() if line.lstrip().startswith("- ")]


def test_toc_copies_chapters_and_sections_but_not_deeper_items(make_catalog, repo):
    make_catalog([
        Section("Cover Page"),
        Section("Preface"),
        Section("1: Introduction"),
        Section("1.1 Overview", depth=1),
        Section("1.1.1 Too Deep", depth=2),
        Section("2: Next Chapter"),
        Section("2.1 Details", depth=1),
        Section("Index"),
    ])

    assert toc_lines(repo) == [
        "- Cover Page",
        "- Preface",
        "- 1: Introduction",
        "  - 1.1 Overview",
        "- 2: Next Chapter",
        "  - 2.1 Details",
        "- Index",
    ]


def test_toc_copies_chapters_of_a_part_one_level_deeper(make_catalog, repo):
    make_catalog([
        Section("Preface"),
        Section("Part I — Create Stability"),
        Section("1. Living in Production", depth=1),
        Section("Timeouts", depth=2),
        Section("Too Deep", depth=3),
        Section("Part II: Design"),
        Section("2. Foundations", depth=1),
        Section("第3部 日本語の部"),
        Section("3. 第3部の章", depth=1),
        Section("Appendix"),
    ])

    assert toc_lines(repo) == [
        "- Preface",
        "- Part I — Create Stability",
        "  - 1. Living in Production",
        "    - Timeouts",
        "- Part II: Design",
        "  - 2. Foundations",
        "- 第3部 日本語の部",
        "  - 3. 第3部の章",
        "- Appendix",
    ]


def test_part_like_heading_without_children_is_an_ordinary_item(make_catalog, repo):
    make_catalog([
        Section("Part Two"),
        Section("1 Chapter"),
        Section("1.1 Section", depth=1),
        Section("1.1.1 Too Deep", depth=2),
    ])

    assert toc_lines(repo) == ["- Part Two", "- 1 Chapter", "  - 1.1 Section"]


def test_toc_headings_are_copied_as_written(make_catalog, repo):
    make_catalog([
        Section("1: Don’t  Panic?"),
        Section("Zero\u200bWidth\u202e Title"),
        Section("Line\nbreak\tand tab"),
        Section("Copyright"),
    ])

    # 空白の違いは、原典との照合でそろえる。写すときは、リストの1行に収まる範囲だけを変える。
    assert toc_lines(repo) == [
        "- 1: Don’t  Panic?", "- ZeroWidth Title", "- Line break and tab", "- Copyright",
    ]


def test_toc_section_starts_with_where_it_was_copied_from(make_catalog, repo):
    make_catalog(
        title="Synthetic Book, 2nd Edition", publisher="Example Press", date="2021-07-25",
    )

    first = section(catalog_text(repo), "目次 (en)").split("\n\n")[0]
    assert first == (
        "英語第2版（Example Press, 2021）の EPUB の目次から、機械で写した。"
        "印刷版の目次とは照合していない。"
    )


def test_japanese_toc_is_headed_with_its_language(make_catalog, repo):
    make_catalog([Section("第1章 はじめに")], lang="ja", title="日本語の本")

    text = catalog_text(repo)
    assert "## 目次 (ja)\n" in text
    assert "日本語（" in section(text, "目次 (ja)")
    assert toc_lines(repo, "ja") == ["- 第1章 はじめに"]


def test_toc_intro_says_when_edition_publisher_and_year_are_unknown(make_catalog, repo):
    make_catalog()

    first = section(catalog_text(repo), "目次 (en)").split("\n\n")[0]
    assert first.startswith("英語（版は未確認）（出版社未確認, 年未確認）の EPUB の目次から")


def test_epub_without_toc_items_still_gets_a_catalog_with_a_note(make_catalog, repo):
    result = make_catalog([Section("Chapter 1", in_nav=False)])

    assert result.code == 0, result.err
    assert toc_lines(repo) == []
    assert "目次は未確認" in section(catalog_text(repo), "書誌メモ")


def test_stops_when_corpus_location_is_not_a_directory(cli, repo, tmp_path, monkeypatch):
    monkeypatch.setenv("EXOCORTEX_CORPUS", str(tmp_path / "missing"))

    result = cli("catalog", "--create", "synthetic-book")

    assert result.code == 2
    assert "ディレクトリ" in result.err
