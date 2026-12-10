"""作業場所の置き場所と権限。"""
from __future__ import annotations

import stat

import pytest

from support.outputs import Workspace


@pytest.fixture
def workspace(exocortex_tmp):
    return Workspace(exocortex_tmp)


@pytest.fixture
def extract(cli, repo, corpus, claude_on_path):
    repo.add_catalog("synthetic-book")
    corpus.add_epub("synthetic-book")
    return lambda: cli("extract", "--mode", "grounded", "synthetic-book")


def mode(path):
    return stat.S_IMODE(path.stat().st_mode)


def test_workdir_and_files_are_for_the_owner_only(extract, workspace):
    result = extract()

    assert result.code == 0, result.err
    assert mode(workspace.path.parent) == 0o700
    assert mode(workspace.path) == 0o700
    assert mode(workspace.text_file) == 0o600
    assert mode(workspace.metadata_file) == 0o600


def test_existing_loose_workdir_is_tightened(extract, workspace):
    workspace.path.mkdir(parents=True)
    workspace.path.chmod(0o755)
    workspace.path.parent.chmod(0o755)

    result = extract()

    assert result.code == 0, result.err
    assert mode(workspace.path.parent) == 0o700
    assert mode(workspace.path) == 0o700


@pytest.mark.parametrize("which", ["exocortex-work", "source"])
def test_symlinked_workdir_stops_without_writing_through_it(extract, workspace, tmp_path, which):
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    link = workspace.path if which == "source" else workspace.path.parent
    link.parent.mkdir(parents=True, exist_ok=True)
    link.symlink_to(elsewhere, target_is_directory=True)

    result = extract()

    assert result.code != 0
    assert "シンボリックリンク" in result.err
    assert list(elsewhere.iterdir()) == []


def test_symlinked_output_file_is_replaced_not_followed(extract, workspace, tmp_path):
    outside = tmp_path / "outside.txt"
    outside.write_text("untouched", encoding="utf-8")
    workspace.path.mkdir(parents=True)
    workspace.text_file.symlink_to(outside)

    result = extract()

    assert result.code == 0, result.err
    assert outside.read_text(encoding="utf-8") == "untouched"
    assert not workspace.text_file.is_symlink()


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
