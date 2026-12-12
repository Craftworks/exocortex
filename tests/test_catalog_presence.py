"""spec/catalog-command.md のテスト8「コマンドの形」のうち、目録の有無が動作と合わない場合。

`--create` で目録がすでにあるとき、`--compare` で目録がないときに、何も書かず、
原典を読む前に終了コード 2 で止まること。
"""
from __future__ import annotations

import pytest

from support.fake_lookup import FakeTitleLookup, record
from support.fake_summary_model import FakeSummaryModel

ISBN = "9781732102217"
CATALOG_TEXT = "---\nid: synthetic-book\n---\n\n# 既存の目録\n"


@pytest.fixture
def lookup():
    return FakeTitleLookup({ISBN: record("Synthetic Book")})


@pytest.fixture
def model():
    return FakeSummaryModel()


@pytest.fixture
def original(corpus):
    """ISBN を持つ原典。読まれていれば、書名の問い合わせが起きる。"""
    return corpus.add_epub("synthetic-book", identifiers=[f"urn:isbn:{ISBN}"],
                           title="Synthetic Book")


@pytest.fixture
def existing_catalog(repo):
    path = repo.root / "catalog" / "books" / "synthetic-book.md"
    path.parent.mkdir(parents=True)
    path.write_text(CATALOG_TEXT, encoding="utf-8")
    return path


def run(cli, flag, lookup, model):
    return cli("catalog", flag, "synthetic-book", title_lookup=lookup, model=model)


def test_create_stops_when_the_catalog_exists_and_leaves_it_alone(
    cli, repo, original, existing_catalog, lookup, model
):
    before = repo.snapshot()

    result = run(cli, "--create", lookup, model)

    assert result.code == 2
    assert "書き換えない" in result.err
    assert "--compare" in result.err
    assert repo.snapshot() == before
    assert existing_catalog.read_text(encoding="utf-8") == CATALOG_TEXT


def test_compare_stops_when_there_is_no_catalog_and_writes_nothing(
    cli, repo, original, lookup, model
):
    before = repo.snapshot()

    result = run(cli, "--compare", lookup, model)

    assert result.code == 2
    assert "--create" in result.err
    assert repo.snapshot() == before
    assert not (repo.root / "catalog" / "books" / "synthetic-book.md").exists()


def test_create_with_an_existing_catalog_decides_before_reading_the_original(
    cli, original, existing_catalog, lookup, model
):
    run(cli, "--create", lookup, model)

    assert lookup.calls == []  # ネットワークへの問い合わせがない
    assert model.prompts == []  # claude -p を呼ばない


def test_compare_without_a_catalog_decides_before_reading_the_original(
    cli, original, lookup, model
):
    run(cli, "--compare", lookup, model)

    assert lookup.calls == []
    assert model.prompts == []


def test_the_mismatch_is_reported_even_when_the_original_is_missing(
    cli, corpus, lookup, model
):
    result = run(cli, "--compare", lookup, model)

    assert result.code == 2
    assert "--create" in result.err


def test_compare_tells_when_the_catalog_is_only_in_another_kind(cli, repo, original, lookup, model):
    repo.add_catalog("synthetic-book", kind="community")

    result = run(cli, "--compare", lookup, model)

    assert result.code == 2
    assert "books 以外" in result.err
    assert "--create を使う" not in result.err
