"""本物のモデル呼び出し。組み立てるコマンドと、出力の扱い。モデルは呼ばない。"""
from __future__ import annotations

import json
import os
from pathlib import Path

import pytest

from support.epub import Section
from support.fake_claude import FakeClaude, result
from support.fake_model import candidate, reply_json


@pytest.fixture
def claude(tmp_path, monkeypatch):
    fake = FakeClaude(tmp_path / "claude-bin")
    monkeypatch.setenv("PATH", f"{fake.directory}{os.pathsep}{os.environ['PATH']}")
    return fake


@pytest.fixture
def run(cli, repo, corpus):
    """2章の出典を置き、本物の部品を差したまま抽出する。"""
    repo.add_catalog("synthetic-book", toc=["- 1 Topic A", "- 2 Topic B"])
    corpus.add_epub("synthetic-book", [
        Section("Chapter 1", ["Topic A", "alpha first."]),
        Section("Chapter 2", ["Topic B", "delta second."]),
    ])
    return lambda: cli("extract", "--mode", "grounded", "--parallel", "1", "synthetic-book")


def chapter_reply(*claims: dict) -> dict:
    return result(json.loads(reply_json(*claims)))


def judgments(*passes: bool) -> dict:
    return result({"judgments": [
        {"number": n, "pass": ok, "reason": "理由"} for n, ok in enumerate(passes, 1)
    ]})


def option(argv: list[str], name: str) -> str:
    assert argv.count(name) == 1, argv
    return argv[argv.index(name) + 1]


def test_each_call_is_a_new_isolated_session_with_a_structured_output(claude, run, workdir, repo):
    claude.replies(chapter_reply(candidate("alpha")), chapter_reply(), judgments(True))

    done = run()

    assert done.code == 0, done.err
    assert [claim_id for claim_id, _, _ in workdir.claims_draft()[1]] == ["synthetic-book#a-slug"]
    calls = claude.calls()
    assert [option(c["argv"], "--model") for c in calls] == [
        "claude-sonnet-5-5", "claude-sonnet-5-5", "claude-sonnet-5-5", "claude-opus-5-5"]
    for call in calls:
        argv = call["argv"]
        assert "-p" in argv
        # 前の呼び出しの文脈を引き継がず、本文を会話の記録に残さない。
        assert "--no-session-persistence" in argv
        assert not {"-c", "--continue", "-r", "--resume", "--session-id"} & set(argv)
        # ファイルを読む道具も、作者の設定や指示文も持ち込まない。
        assert option(argv, "--tools") == ""
        assert option(argv, "--setting-sources") == ""
        assert {"--safe-mode", "--strict-mcp-config"} <= set(argv)
        assert option(argv, "--system-prompt")
        assert option(argv, "--output-format") == "json"
        assert call["cwd_files"] == []
        assert not Path(call["cwd"]).is_relative_to(repo.root)
        # 本文は引数に載せない。ほかのプロセスから見えるためである。
        assert not any("alpha first." in a or "delta second." in a for a in argv)
    schemas = [json.loads(option(c["argv"], "--json-schema")) for c in calls]
    assert [schema["required"] for schema in schemas] == [
        ["claims", "digest"], ["claims", "digest"], ["judgments"], ["judgments"]]
    assert "alpha first." in calls[0]["stdin"] and "delta" not in calls[0]["stdin"]
    assert "delta second." in calls[1]["stdin"] and "alpha" not in calls[1]["stdin"]


def test_api_billing_settings_are_not_handed_over(claude, run, monkeypatch):
    names = ["ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_BASE_URL",
             "CLAUDE_CODE_USE_BEDROCK", "CLAUDE_CODE_USE_VERTEX", "CLAUDE_CODE_USE_FOUNDRY",
             "CLAUDE_CODE_USE_ANTHROPIC_AWS", "CLAUDE_CODE_USE_GATEWAY"]
    for name in names:
        monkeypatch.setenv(name, "SECRET")
    monkeypatch.setenv("CLAUDE_CODE_OAUTH_TOKEN", "subscription")
    claude.replies(chapter_reply())

    done = run()

    assert done.code == 0, done.err
    env = claude.calls()[0]["env"]
    assert not set(names) & set(env)
    assert env["CLAUDE_CODE_OAUTH_TOKEN"] == "subscription"


@pytest.mark.parametrize("reply, shown", [
    (result(is_error=True, result="使用枠の上限に達した", api_error_status=429), "使用枠の上限"),
    ({"stderr": "error: unknown option\n", "exit": 1}, "unknown option"),
    ({"stdout": "not json", "exit": 0}, "終了コード 0"),
    (result({"claims": []}) | {"exit": 3}, "終了コード 3"),
])
def test_a_failed_call_stops_the_extraction(claude, run, workdir, reply, shown):
    claude.replies(reply)

    done = run()

    assert done.code != 0
    assert shown in done.err
    assert len(claude.calls()) == 1
    assert not workdir.claims_file.exists()


def test_a_call_that_takes_too_long_is_stopped(claude, run, workdir, monkeypatch):
    from extractor import model

    monkeypatch.setattr(model, "CALL_TIMEOUT_SECONDS", 1)
    claude.replies({"sleep": 30})

    done = run()

    assert done.code != 0
    assert "1 秒" in done.err
    assert not workdir.claims_file.exists()


@pytest.mark.parametrize("bad", [
    result(),  # 構造化した出力がない
    result(is_error=True, subtype="error_max_structured_output_retries", result="SECRET"),
    result({"claims": "SECRET"}),
])
def test_a_chapter_with_a_malformed_output_is_recorded_as_unread(claude, run, workdir, bad):
    claude.replies(bad, chapter_reply(candidate("delta")), judgments(True))

    done = run()

    # ほかの章の案は書いたうえで、エラーとして終わる。
    assert done.code != 0
    provenance, claims = workdir.claims_draft()
    assert provenance["unread_chapters"] == ["1"]
    assert [claim_id for claim_id, _, _ in claims] == ["synthetic-book#a-slug"]
    assert [d["chapter"] for d in workdir.digests()] == ["2"]
    assert "章 1" in done.err
    assert "SECRET" not in done.out + done.err


def test_no_drafts_when_no_chapter_could_be_read(claude, run, workdir):
    claude.replies(result())

    done = run()

    assert done.code != 0
    assert not workdir.claims_file.exists()
    assert not workdir.citations_file.exists()
