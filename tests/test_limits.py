"""spec のテスト3「上限」。入力サイズと処理時間の上限を超えたら止まる。"""
from __future__ import annotations

import time

import pytest

from extractor import textize
from support.epub import Section
from support.outputs import Workspace


@pytest.fixture
def workspace(exocortex_tmp):
    return Workspace(exocortex_tmp)


@pytest.fixture
def extract(cli, repo, claude_on_path):
    repo.add_catalog("synthetic-book")
    return lambda: cli("extract", "--mode", "grounded", "synthetic-book")


def assert_stopped(result, workspace, word):
    assert result.code != 0
    assert word in result.err
    assert "上限" in result.err
    assert not workspace.text_file.exists()
    assert not workspace.metadata_file.exists()


def test_oversized_source_file_stops_with_error(corpus, extract, workspace):
    source = corpus.add_epub("synthetic-book")
    with source.open("r+b") as f:
        f.truncate(2 * 1024 ** 3)  # 中身のない大きなファイル。ディスクは使わない

    started = time.monotonic()
    result = extract()

    assert_stopped(result, workspace, "サイズ")
    assert time.monotonic() - started < 5  # 読み込む前に止まる


def test_source_that_unpacks_too_large_stops_with_error(corpus, extract, workspace, monkeypatch):
    # 圧縮すると小さく、展開すると大きい原典。
    source = corpus.add_epub("synthetic-book", [Section("Chapter 1", ["a" * 200_000])])
    assert source.stat().st_size < 50_000
    monkeypatch.setattr(textize, "MAX_UNPACKED_BYTES", 100_000)

    result = extract()

    assert_stopped(result, workspace, "サイズ")


def test_conversion_that_takes_too_long_stops_with_error(corpus, extract, workspace, monkeypatch):
    corpus.add_epub("synthetic-book", [Section(f"Chapter {i}", ["word " * 500] * 20)
                                       for i in range(1, 40)])
    monkeypatch.setattr(textize, "TIME_LIMIT_SECONDS", 0.01)

    result = extract()

    assert_stopped(result, workspace, "時間")


def test_timer_is_cleared_after_conversion(corpus, extract, monkeypatch):
    corpus.add_epub("synthetic-book")
    monkeypatch.setattr(textize, "TIME_LIMIT_SECONDS", 1)

    result = extract()
    time.sleep(1.2)  # 解除し忘れたタイマーは、ここで鳴る

    assert result.code == 0, result.err
