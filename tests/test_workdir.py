"""作業場所の置き場所と権限。"""
from __future__ import annotations

import stat

import pytest


@pytest.fixture(autouse=True)
def source(corpus):
    corpus.add_epub("synthetic-book")


def mode(path):
    return stat.S_IMODE(path.stat().st_mode)


def test_workdir_and_files_are_for_the_owner_only(extract, workdir):
    result = extract()

    assert result.code == 0, result.err
    assert mode(workdir.path.parent) == 0o700
    assert mode(workdir.path) == 0o700
    assert mode(workdir.text_file) == 0o600
    assert mode(workdir.metadata_file) == 0o600


def test_existing_loose_workdir_is_tightened(extract, workdir):
    workdir.path.mkdir(parents=True)
    workdir.path.chmod(0o755)
    workdir.path.parent.chmod(0o755)

    result = extract()

    assert result.code == 0, result.err
    assert mode(workdir.path.parent) == 0o700
    assert mode(workdir.path) == 0o700


@pytest.mark.parametrize("which", ["exocortex-work", "source"])
def test_symlinked_workdir_stops_without_writing_through_it(extract, workdir, tmp_path, which):
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    link = workdir.path if which == "source" else workdir.path.parent
    link.parent.mkdir(parents=True, exist_ok=True)
    link.symlink_to(elsewhere, target_is_directory=True)

    result = extract()

    assert result.code != 0
    assert "シンボリックリンク" in result.err
    assert list(elsewhere.iterdir()) == []


def test_symlinked_output_file_is_replaced_not_followed(extract, workdir, tmp_path):
    outside = tmp_path / "outside.txt"
    outside.write_text("untouched", encoding="utf-8")
    workdir.path.mkdir(parents=True)
    workdir.text_file.symlink_to(outside)

    result = extract()

    assert result.code == 0, result.err
    assert outside.read_text(encoding="utf-8") == "untouched"
    assert not workdir.text_file.is_symlink()


def test_missing_tmp_variable_stops_with_error(extract, monkeypatch):
    monkeypatch.delenv("EXOCORTEX_TMP")

    result = extract()

    assert result.code != 0
    assert "EXOCORTEX_TMP" in result.err


def test_tmp_inside_the_repository_stops_with_error(extract, repo, monkeypatch):
    inside = repo.root / "tmp"
    inside.mkdir()
    monkeypatch.setenv("EXOCORTEX_TMP", str(inside))

    result = extract()

    assert result.code != 0
    assert "リポジトリの中" in result.err
    assert list(inside.iterdir()) == []


def test_tmp_inside_the_repository_is_found_despite_letter_case(extract, repo, monkeypatch):
    inside = repo.root / "tmp"
    inside.mkdir()
    other_case = repo.root.parent / repo.root.name.upper() / "tmp"
    if not other_case.is_dir():
        pytest.skip("大文字と小文字を区別するファイルシステムでは起きない")
    monkeypatch.setenv("EXOCORTEX_TMP", str(other_case))

    result = extract()

    assert result.code != 0
    assert "リポジトリの中" in result.err
    assert list(inside.iterdir()) == []
