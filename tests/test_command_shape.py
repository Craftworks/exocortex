"""spec/catalog-command.md のテスト8「コマンドの形」のうち、指定の個数と旧形式。

目録の有無が動作と合わない場合は、別のテストで確かめる。
"""
from __future__ import annotations

import importlib.metadata

import pytest

from support.epub import Section, build_epub


@pytest.fixture
def original(corpus, tmp_path):
    """corpus に合成の EPUB を置き、corpus の外にも同じ EPUB を置く。"""
    build_epub(corpus.root / "books" / "synthetic-book.epub",
               [Section("Chapter 1", ["Synthetic text."])], title="Synthetic Book")
    outside = tmp_path / "downloads" / "downloaded.epub"
    build_epub(outside, [Section("Chapter 1", ["Synthetic text."])], title="Synthetic Book")
    return outside


def assert_usage_error_and_nothing_written(cli, repo, *argv):
    before = repo.snapshot()

    result = cli("catalog", *argv)

    assert result.code == 2
    assert "使い方" in result.err or "usage" in result.err.lower()
    assert repo.snapshot() == before


def test_no_flag_stops_with_exit_2(cli, repo, original):
    assert_usage_error_and_nothing_written(cli, repo)


@pytest.mark.parametrize("argv", [
    ("--create", "synthetic-book", "--compare", "synthetic-book"),
    ("--create", "synthetic-book", "--suggest", "{outside}"),
    ("--compare", "synthetic-book", "--suggest", "{outside}"),
    ("--create", "synthetic-book", "--compare", "synthetic-book", "--suggest", "{outside}"),
    ("--create", "synthetic-book", "--create", "other-book"),
    ("--compare", "synthetic-book", "--compare", "other-book"),
    ("--suggest", "{outside}", "--suggest", "{outside}"),
])
def test_two_or_more_flags_stop_with_exit_2(cli, repo, original, argv):
    argv = tuple(a.replace("{outside}", str(original)) for a in argv)

    assert_usage_error_and_nothing_written(cli, repo, *argv)


def test_source_id_alone_stops_with_exit_2(cli, repo, original):
    assert_usage_error_and_nothing_written(cli, repo, "synthetic-book")


def test_source_id_with_a_flag_stops_with_exit_2(cli, repo, original):
    assert_usage_error_and_nothing_written(cli, repo, "synthetic-book", "--create", "synthetic-book")


def test_the_old_suggest_id_flag_is_gone(cli, repo, original):
    assert_usage_error_and_nothing_written(cli, repo, "--suggest-id", str(original))


@pytest.mark.parametrize("flag", ["--create", "--compare", "--suggest"])
def test_a_flag_without_a_value_stops_with_our_usage_and_exit_2(cli, repo, original, flag):
    result = cli("catalog", flag)

    assert result.code == 2
    assert "使い方" in result.err
    assert repo.snapshot() == {}


def test_usage_errors_come_before_the_dependency_check(cli, repo, original, monkeypatch):
    def not_installed(name):
        raise importlib.metadata.PackageNotFoundError(name)

    monkeypatch.setattr(importlib.metadata, "version", not_installed)

    result = cli("catalog", "synthetic-book")

    assert result.code == 2
    assert "使い方" in result.err
    assert "pip install" not in result.err
