"""spec のテスト2「サニタイズ」。不可視コードポイントの除去と、その記録。"""
from __future__ import annotations

import unicodedata

import pytest
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

from support.epub import Section
from support.fake_model import FakeModel
from support.outputs import Workdir

# 除去されるべきコードポイント。実装の一覧を読み込まずに、攻撃の形ごとに代表を挙げる。
INVISIBLE = (
    "​‌‍⁠﻿­͏⁣"  # ゼロ幅
    "‎‏؜‪‮⁦⁩"        # 双方向制御
    "ᅟㅤﾠ"                                # 空白に見える文字
    "⁪￹￻\U0001d173"                      # 書式制御
    "︀️\U000e0100"                            # 字形選択子
    "\U000e0001\U000e0041\U000e007f"                    # タグブロック
)

# 目に見える文字と空白。XML に書けない制御文字と、行を分ける文字は含めない。
VISIBLE = st.one_of(
    st.characters(min_codepoint=0x20, max_codepoint=0x7E),   # 英語
    st.characters(min_codepoint=0x3041, max_codepoint=0x30FF,
                  exclude_categories=["Cn"]),                # かな
    st.characters(min_codepoint=0x4E00, max_codepoint=0x9FFF),  # 漢字
    st.sampled_from("、。「」（）　！？ａＡ１①㈱⼒é ゙👍"),
    st.characters(categories=["L", "N", "P", "S"], exclude_characters=INVISIBLE),
)
visible_text = st.text(VISIBLE, max_size=60)
dirty_text = st.lists(st.one_of(VISIBLE, st.sampled_from(INVISIBLE)), max_size=60).map("".join)

PROPERTY = settings(
    max_examples=60, deadline=None,
    # 合成のリポジトリと作業場所は、例ごとに上書きするので、使い回してよい。
    suppress_health_check=[HealthCheck.function_scoped_fixture],
)


@pytest.fixture
def run(cli, repo, corpus, claude_on_path, exocortex_tmp):
    """段落を1つ持つ書籍を抽出して、全文テキストの中のその段落と、メタデータを返す。"""
    repo.add_catalog("synthetic-book")
    workdir = Workdir(exocortex_tmp)

    def call(paragraph: str):
        # 前後の印で、全文テキストの中の段落を取り出す。
        corpus.add_epub("synthetic-book", [Section("Chapter 1", [f"<{paragraph}>"])])
        result = cli("extract", "--mode", "grounded", "synthetic-book", model=FakeModel())
        assert result.code == 0, result.err
        line = next(line for line in workdir.text().split("\n") if line.startswith("<"))
        assert line.endswith(">")
        return line[1:-1], workdir.metadata()

    return call


def test_invisible_codepoints_are_removed_and_counted(run):
    hidden = "".join(f"a{c}" for c in INVISIBLE)

    paragraph, metadata = run(hidden)

    assert paragraph == "a" * len(INVISIBLE)
    assert metadata["invisible_removed"] == len(INVISIBLE)


def test_ordinary_japanese_and_english_are_untouched(run):
    ordinary = "設計の複雑さ（complexity）を抑える。ﾊﾝｶｸ　全角１２３ — “quotes” é ⼒"
    assert unicodedata.normalize("NFKC", ordinary) != ordinary  # 正規化されていないことも確かめる

    paragraph, metadata = run(ordinary)

    assert paragraph == ordinary
    assert metadata["invisible_removed"] == 0


def test_source_without_visible_content_stops_with_error(cli, repo, corpus, claude_on_path,
                                                         exocortex_tmp):
    repo.add_catalog("synthetic-book")
    corpus.add_epub("synthetic-book", [Section("​", ["​‮ \U000e0041"])],
                    title="​")

    result = cli("extract", "--mode", "grounded", "synthetic-book")

    assert result.code != 0
    assert "見える文字" in result.err
    assert not Workdir(exocortex_tmp).text_file.exists()


@PROPERTY
@given(dirty=dirty_text)
def test_removal_keeps_visible_characters(run, dirty):
    visible = "".join(c for c in dirty if c not in INVISIBLE)

    paragraph, metadata = run(dirty)

    assert paragraph == visible
    assert metadata["invisible_removed"] == len(dirty) - len(visible)


@PROPERTY
@given(dirty=dirty_text)
def test_removing_twice_changes_nothing(run, dirty):
    once, _ = run(dirty)

    twice, metadata = run(once)

    assert twice == once
    assert metadata["invisible_removed"] == 0


@PROPERTY
@given(paragraphs=st.lists(dirty_text.map(lambda s: f"x{s}"), min_size=1, max_size=4))
def test_same_epub_always_gives_the_same_text_hash(cli, repo, corpus, claude_on_path,
                                                   exocortex_tmp, paragraphs):
    repo.add_catalog("synthetic-book")
    corpus.add_epub("synthetic-book", [Section("Chapter 1", paragraphs)])
    hashes = []

    for _ in range(2):
        result = cli("extract", "--mode", "grounded", "synthetic-book", model=FakeModel())
        assert result.code == 0, result.err
        hashes.append(Workdir(exocortex_tmp).metadata()["text_sha256"])

    assert hashes[0] == hashes[1]
