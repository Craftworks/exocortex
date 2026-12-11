"""原典の隣に残す、全文テキストとメタデータ。持ち主が読むためのもので、配布はしない。"""
from __future__ import annotations

import stat

import pytest

from support.epub import Section
from support.fake_model import FakeModel
from support.repo import Corpus


@pytest.fixture
def source(corpus):
    return corpus.add_epub("synthetic-book", [Section("Chapter 1", ["一章の本文。"])])


@pytest.fixture
def run(cli, repo, claude_on_path):
    """extract と同じ抽出を呼び、結果と、モデルが呼ばれたかを確かめるための偽物を返す。"""
    repo.add_catalog("synthetic-book")

    def call():
        model = FakeModel()
        return cli("extract", "--mode", "grounded", "synthetic-book", model=model), model

    return call


def test_full_text_and_metadata_are_kept_beside_the_source(source, extract, workdir):
    result = extract()

    assert result.code == 0, result.err
    assert source.with_name("synthetic-book.txt").read_bytes() == workdir.text_file.read_bytes()
    assert source.with_name("synthetic-book.json").read_bytes() == workdir.metadata_file.read_bytes()


def test_extracting_again_rewrites_the_files_without_creating_or_removing(source, corpus, extract,
                                                                          workdir):
    assert extract().code == 0
    folder = source.parent
    kept = [source.with_name("synthetic-book.txt"), source.with_name("synthetic-book.json")]
    inodes = [path.stat().st_ino for path in kept]
    # 新しい内容のほうが短いので、前の内容の後ろが残れば食い違う。
    kept[0].write_text("前の内容\n" * 1000, encoding="utf-8")
    kept[1].write_text("前の内容\n" * 1000, encoding="utf-8")

    # フォルダでファイルを消せないときは、別名で作って改名する書き方はできない。
    folder.chmod(0o500)
    try:
        result = extract()
    finally:
        folder.chmod(0o700)

    assert result.code == 0, result.err
    assert kept[0].read_bytes() == workdir.text_file.read_bytes()
    assert kept[1].read_bytes() == workdir.metadata_file.read_bytes()
    assert [path.stat().st_ino for path in kept] == inodes


def mode(path):
    return stat.S_IMODE(path.stat().st_mode)


@pytest.mark.parametrize("suffix", [".txt", ".json"])
@pytest.mark.parametrize("existing_mode", [None, 0o644])
def test_kept_files_are_for_the_owner_only(source, extract, suffix, existing_mode):
    kept = source.with_suffix(suffix)
    if existing_mode:
        kept.touch()
        kept.chmod(existing_mode)

    result = extract()

    assert result.code == 0, result.err
    assert mode(kept) == 0o600


@pytest.mark.parametrize("suffix", [".txt", ".json"])
@pytest.mark.parametrize("target_exists", [True, False])
def test_symlinked_kept_file_stops_without_writing_through_it(source, run, tmp_path, suffix,
                                                              target_exists):
    outside = tmp_path / "outside"
    if target_exists:
        outside.write_text("untouched", encoding="utf-8")
    source.with_suffix(suffix).symlink_to(outside)

    result, model = run()

    assert result.code != 0
    assert "シンボリックリンク" in result.err
    assert model.calls == []
    if target_exists:
        assert outside.read_text(encoding="utf-8") == "untouched"
    else:
        assert not outside.exists()


def test_symlinked_kind_folder_stops_without_writing_through_it(source, run, tmp_path):
    elsewhere = tmp_path / "elsewhere"
    source.parent.rename(elsewhere)
    source.parent.symlink_to(elsewhere, target_is_directory=True)

    result, model = run()

    assert result.code != 0
    assert "シンボリックリンク" in result.err
    assert model.calls == []
    assert [path.name for path in elsewhere.iterdir()] == ["synthetic-book.epub"]


def test_corpus_inside_the_repository_stops_without_writing(run, repo, monkeypatch):
    inside = repo.root / "corpus"
    Corpus(inside).add_epub("synthetic-book")
    monkeypatch.setenv("EXOCORTEX_CORPUS", str(inside))

    result, model = run()

    assert result.code != 0
    assert "リポジトリの中" in result.err
    assert model.calls == []
    assert [path.name for path in (inside / "books").iterdir()] == ["synthetic-book.epub"]


def test_folder_without_permission_to_add_files_stops_before_the_model(source, run):
    source.parent.chmod(0o500)
    try:
        result, model = run()
    finally:
        source.parent.chmod(0o700)

    assert result.code != 0
    assert "synthetic-book.txt に書けない" in result.err
    assert "Permission denied" in result.err
    assert model.calls == []


def test_unwritable_metadata_leaves_the_full_text_as_it_was(source, run):
    """全文テキストとメタデータは組なので、片方だけを新しくしない。"""
    text, metadata = source.with_suffix(".txt"), source.with_suffix(".json")
    text.write_text("前の内容", encoding="utf-8")
    metadata.mkdir()

    result, model = run()

    assert result.code != 0
    assert "synthetic-book.json に書けない" in result.err
    assert model.calls == []
    assert text.read_text(encoding="utf-8") == "前の内容"
