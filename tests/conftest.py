from __future__ import annotations

import os
import sys

import pytest

from support.cli import REPO_ROOT, run_main

# 上限の値を小さくして確かめるテストが、main と同じ extractor モジュールを読めるようにする。
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from support.fake_lookup import FakeTitleLookup  # noqa: E402
from support.fake_model import FakeModel  # noqa: E402
from support.fake_summary_model import FakeSummaryModel  # noqa: E402
from support.outputs import Workdir  # noqa: E402
from support.repo import GIT, Corpus, KnowledgeRepo, install_executable  # noqa: E402


@pytest.fixture
def repo(tmp_path):
    root = tmp_path / "repo"
    root.mkdir()
    return KnowledgeRepo(root)


@pytest.fixture
def corpus(tmp_path, monkeypatch):
    root = tmp_path / "corpus"
    root.mkdir()
    monkeypatch.setenv("EXOCORTEX_CORPUS", str(root))
    return Corpus(root)


@pytest.fixture
def exocortex_tmp(tmp_path):
    """環境変数 EXOCORTEX_TMP が指す、一時的な場所。"""
    return tmp_path / "tmp"


@pytest.fixture(autouse=True)
def isolated_env(tmp_path, monkeypatch):
    """作者の環境変数とホームディレクトリと PATH を、テストに持ち込まない。"""
    work = tmp_path / "tmp"
    work.mkdir()
    monkeypatch.setenv("EXOCORTEX_TMP", str(work))
    monkeypatch.delenv("EXOCORTEX_CORPUS", raising=False)
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    # 抽出器が使う git だけを置く。
    bare_bin = tmp_path / "bare-bin"
    bare_bin.mkdir()
    (bare_bin / "git").symlink_to(GIT)
    monkeypatch.setenv("PATH", str(bare_bin))


@pytest.fixture
def claude_on_path(tmp_path, monkeypatch):
    """PATH に、何もしない `claude` を置く。前提の確認だけを通すのに使う。"""
    exe = install_executable(tmp_path / "claude-bin", "claude")
    monkeypatch.setenv("PATH", f"{exe.parent}{os.pathsep}{os.environ['PATH']}")
    return exe


@pytest.fixture
def cli(capsys, repo):
    """main(argv) をプロセスの中から呼ぶ。既定では合成のリポジトリを使う。"""

    def call(*argv, model=None, repo_root=None, title_lookup=None):
        # 書名を引く部品を渡さないテストが、ネットワークを使わないようにする。
        lookup = FakeTitleLookup() if title_lookup is None else title_lookup
        # 概要を書くモデルも同じで、渡さなければ決まった概要を返す偽物にする。
        if model is None and argv[:1] == ("catalog",):
            model = FakeSummaryModel()
        return run_main(capsys, list(argv), repo_root=repo_root or repo.root, model=model,
                        title_lookup=lookup)

    return call


@pytest.fixture
def workdir(exocortex_tmp):
    """synthetic-book の作業場所。"""
    return Workdir(exocortex_tmp)


@pytest.fixture
def extract(cli, repo, claude_on_path):
    """採用した出典 synthetic-book を目録に置き、grounded 方式の抽出を呼ぶ関数を返す。

    呼ばれた内容を確かめるテストは、偽物のモデルを渡す。
    """
    repo.add_catalog("synthetic-book")
    return lambda model=None: cli(
        "extract", "--mode", "grounded", "synthetic-book", model=model or FakeModel())
