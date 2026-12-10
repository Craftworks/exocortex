"""spec のテスト9「実行環境」。"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from support.cli import REPO_ROOT
from support.fake_model import FakeModel
from support.repo import install_executable


@pytest.fixture
def ready_source(repo, corpus):
    repo.add_catalog("synthetic-book")
    corpus.add("synthetic-book", "epub")


def test_claude_missing_from_path_stops_with_error(cli, ready_source, exocortex_tmp):
    result = cli("extract", "--mode", "grounded", "synthetic-book")

    assert result.code != 0
    assert "claude" in result.err
    assert "PATH" in result.err
    assert list(exocortex_tmp.iterdir()) == []


def test_claude_missing_from_path_names_the_directory_to_add(cli, ready_source, tmp_path):
    installed = install_executable(tmp_path / "home" / ".local" / "bin", "claude")

    result = cli("extract", "--mode", "grounded", "synthetic-book")

    assert result.code != 0
    assert str(installed.parent) in result.err


def test_claude_missing_without_known_install_suggests_where_to_look(cli, ready_source):
    result = cli("extract", "--mode", "grounded", "synthetic-book")

    assert result.code != 0
    assert "~/.local/bin" in result.err


def test_fake_model_replaces_claude(cli, ready_source):
    model = FakeModel(reply="[]")

    result = cli("extract", "--mode", "grounded", "synthetic-book", model=model)

    assert result.code == 0, result.err


# ここから下は、仮想環境で起動し直す処理を確かめる。起動し直しは main(argv) の手前で
# 起きるので、bin/exocortex をサブプロセスとして、仮想環境の外の Python で実行する。

BASE_PYTHON = Path(sys.base_prefix) / "bin" / "python3"


def run_entry(entry: Path, *args: str, cwd: Path) -> subprocess.CompletedProcess:
    env = {k: v for k, v in os.environ.items() if k not in ("VIRTUAL_ENV", "PYTHONPATH")}
    return subprocess.run(
        [str(BASE_PYTHON), str(entry), *args],
        cwd=cwd, env=env, capture_output=True, text=True, timeout=60,
    )


def copy_code(dest: Path) -> Path:
    """仮想環境を除いた、コマンドの実行に要るファイルだけを dest に写す。"""
    ignore = shutil.ignore_patterns("__pycache__", ".probe")
    shutil.copytree(REPO_ROOT / "bin", dest / "bin", ignore=ignore)
    shutil.copytree(REPO_ROOT / "scripts", dest / "scripts", ignore=ignore)
    shutil.copy2(REPO_ROOT / "requirements.txt", dest / "requirements.txt")
    return dest / "bin" / "exocortex"


def installed_distributions(venv: Path) -> list[str]:
    return sorted(p.name for p in venv.glob("lib/python*/site-packages/*.dist-info"))


def test_entry_reexecs_with_repo_venv(tmp_path):
    probe = subprocess.run([str(BASE_PYTHON), "-c", "import ebooklib"], capture_output=True)
    if probe.returncode == 0:
        pytest.skip("仮想環境の外の Python にも依存が入っていて、起動し直したかを見分けられない")

    result = run_entry(REPO_ROOT / "bin" / "exocortex", "show", "books", cwd=tmp_path)

    assert result.returncode == 0, result.stderr


def test_missing_venv_stops_with_install_steps(tmp_path):
    entry = copy_code(tmp_path / "repo")

    result = run_entry(entry, "show", "books", cwd=tmp_path)

    assert result.returncode != 0
    assert "-m venv .venv" in result.stderr
    assert "pip install -r requirements.txt" in result.stderr
    assert not (tmp_path / "repo" / ".venv").exists()


def test_missing_dependencies_stop_with_install_steps(tmp_path):
    root = tmp_path / "repo"
    entry = copy_code(root)
    subprocess.run([str(BASE_PYTHON), "-m", "venv", "--without-pip", str(root / ".venv")],
                   check=True, timeout=60)
    before = installed_distributions(root / ".venv")

    result = run_entry(entry, "show", "books", cwd=tmp_path)

    assert result.returncode != 0
    assert "EbookLib==0.21" in result.stderr
    assert "beautifulsoup4==4.15.0" in result.stderr
    assert "pip install -r requirements.txt" in result.stderr
    assert installed_distributions(root / ".venv") == before
