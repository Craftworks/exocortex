"""spec のテスト6「抽出の前提」。"""
from __future__ import annotations

import pytest

from support.fake_model import FakeModel


@pytest.mark.parametrize("mode", ["grounded", "research"])
@pytest.mark.parametrize("status", ["undecided", "rejected"])
def test_source_not_adopted_stops_with_error(cli, repo, corpus, claude_on_path, mode, status):
    repo.add_catalog("synthetic-book", status=status)
    corpus.add("synthetic-book", "epub")

    result = cli("extract", "--mode", mode, "synthetic-book")

    assert result.code != 0
    assert "adopted" in result.err
    assert status in result.err


def test_research_over_grounded_claims_stops_with_error(cli, repo, corpus, claude_on_path):
    repo.add_catalog("synthetic-book")
    claims = repo.add_claims("synthetic-book", mode="grounded")
    before = claims.read_bytes()

    result = cli("extract", "--mode", "research", "synthetic-book")

    assert result.code != 0
    assert "grounded" in result.err
    assert "claims/books/synthetic-book.md" in result.err
    assert claims.read_bytes() == before


def test_grounded_without_source_in_corpus_stops_with_error(cli, repo, corpus, claude_on_path):
    repo.add_catalog("synthetic-book")
    corpus.add("another-book", "epub")

    result = cli("extract", "--mode", "grounded", "synthetic-book")

    assert result.code != 0
    assert "corpus" in result.err
    assert "books/synthetic-book.epub" in result.err


def test_grounded_without_corpus_variable_stops_with_error(cli, repo, claude_on_path):
    repo.add_catalog("synthetic-book")

    result = cli("extract", "--mode", "grounded", "synthetic-book")

    assert result.code != 0
    assert "EXOCORTEX_CORPUS" in result.err


def test_preconditions_met_ends_normally_without_touching_the_repository(
    cli, repo, corpus, claude_on_path
):
    repo.add_catalog("synthetic-book")
    corpus.add_epub("synthetic-book")
    before = repo.snapshot()

    result = cli("extract", "--mode", "grounded", "synthetic-book", model=FakeModel())

    assert result.code == 0, result.err
    assert repo.snapshot() == before


def test_epub_is_chosen_over_pdf(cli, repo, corpus, claude_on_path):
    repo.add_catalog("synthetic-book")
    corpus.add("synthetic-book", "pdf")
    corpus.add_epub("synthetic-book")

    result = cli("extract", "--mode", "grounded", "synthetic-book", model=FakeModel())

    assert result.code == 0, result.err
    assert "corpus:books/synthetic-book.epub" in result.out
    assert ".pdf" not in result.out


def test_pdf_only_source_stops_with_error(cli, repo, corpus, claude_on_path):
    repo.add_catalog("synthetic-book")
    corpus.add("synthetic-book", "pdf")

    result = cli("extract", "--mode", "grounded", "synthetic-book")

    assert result.code != 0
    assert "books/synthetic-book.pdf" in result.err
    assert "EPUB" in result.err


def test_source_missing_from_catalog_stops_with_error(cli, repo, corpus, claude_on_path):
    corpus.add("synthetic-book", "epub")

    result = cli("extract", "--mode", "grounded", "synthetic-book")

    assert result.code != 0
    assert "catalog" in result.err


@pytest.mark.parametrize("source_id", ["../books/synthetic-book", "books/synthetic-book", ".hidden"])
def test_source_id_with_path_parts_stops_with_error(cli, repo, corpus, claude_on_path, source_id):
    repo.add_catalog("synthetic-book")
    (repo.root / "catalog" / "books" / ".hidden.md").write_text(
        "---\nid: .hidden\nstatus: adopted\n---\n", encoding="utf-8"
    )
    (repo.root / "catalog" / "standards").mkdir()
    corpus.add("synthetic-book", "epub")

    result = cli("extract", "--mode", "grounded", source_id)

    assert result.code != 0
    assert "出典 ID" in result.err
