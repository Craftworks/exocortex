"""途中で止まった抽出の再開。形に合った応答は、呼び直さない。"""
from __future__ import annotations

import stat

import pytest

from extractor.errors import ExtractError
from support.epub import Section
from support.fake_model import FakeModel, candidate, judged_items, reply_json, stage_of

BODIES = ("alpha first.", "delta second.")


@pytest.fixture
def book(repo, corpus, claude_on_path):
    """2章の出典を置く関数。呼び直すと、原典の本文を差し替える。"""

    def put(*bodies: str):
        repo.add_catalog("synthetic-book", toc=["- 1 Topic A", "- 2 Topic B"])
        corpus.add_epub("synthetic-book", [
            Section(f"Chapter {n}", [f"Topic {t}", body])
            for n, t, body in zip((1, 2), "AB", bodies)
        ])

    put(*BODIES)
    return put


class Scripted(FakeModel):
    """章ごとに決まった候補を返す。fail が真になる呼び出しは、fail の返すものにする。"""

    def __init__(self, fail=lambda what: None):
        super().__init__()
        self.fail = fail
        self.asked: list[str] = []

    def ask(self, prompt, *, model_id, schema):
        items = judged_items(prompt)
        chapter = "1" if "alpha" in prompt else "2"
        what = f"章{chapter}" if items is None else f"{stage_of(prompt)} 章{chapter}"
        self.asked.append(what)
        failure = self.fail(what)
        if isinstance(failure, BaseException):
            raise failure
        if failure is not None:
            return failure
        if items is not None:
            return super().ask(prompt, model_id=model_id, schema=schema)
        word = "alpha" if chapter == "1" else "delta"
        return reply_json(candidate(word, slug=word))


ALL_CALLS = ["章1", "章2", "actionability 章1", "actionability 章2",
             "usefulness 章1", "usefulness 章2"]


@pytest.fixture
def run(cli, book):
    return lambda model: cli("extract", "--mode", "grounded", "--parallel", "1", "synthetic-book",
                             model=model)


def claim_ids(workdir) -> list[str]:
    return [claim_id for claim_id, _, _ in workdir.claims_draft()[1]]


BOTH = ["synthetic-book#alpha", "synthetic-book#delta"]


@pytest.mark.parametrize("stopped_at", ["章2", "actionability 章2", "usefulness 章2"])
@pytest.mark.parametrize("failure", [ExtractError("使用枠の上限"), KeyboardInterrupt()])
def test_rerunning_after_a_stop_asks_only_what_is_left(run, workdir, stopped_at, failure):
    first = Scripted(fail=lambda what: failure if what == stopped_at else None)
    if isinstance(failure, KeyboardInterrupt):
        with pytest.raises(KeyboardInterrupt):
            run(first)
    else:
        stopped = run(first)
        assert stopped.code != 0
        assert "同じコマンド" in stopped.err
    second = Scripted()

    done = run(second)

    assert done.code == 0, done.err
    assert second.asked == ALL_CALLS[ALL_CALLS.index(stopped_at):]
    assert claim_ids(workdir) == BOTH
    assert [d["chapter"] for d in workdir.digests()] == ["1", "2"]


@pytest.mark.parametrize("what, retried", [
    ("章1", ["章1", "actionability 章1", "usefulness 章1"]),
    ("usefulness 章1", ["usefulness 章1", "usefulness 章2"]),
])
def test_a_malformed_output_is_not_kept(run, workdir, what, retried):
    assert run(Scripted(fail=lambda w: "not json" if w == what else None)).code != 0
    second = Scripted()

    done = run(second)

    assert done.code == 0, done.err
    assert second.asked == retried
    assert claim_ids(workdir) == BOTH
    assert workdir.claims_draft()[0]["unread_chapters"] == []


def test_a_finished_extraction_starts_over_next_time(run):
    assert run(Scripted()).code == 0
    second = Scripted()

    assert run(second).code == 0
    assert second.asked == ALL_CALLS


def test_a_changed_chapter_is_asked_again(run, book):
    stop = lambda what: ExtractError("止める") if what == "actionability 章1" else None
    assert run(Scripted(fail=stop)).code != 0
    book("alpha first.", "delta rewritten.")
    second = Scripted()

    assert run(second).code == 0
    assert second.asked == ALL_CALLS[1:]


def test_kept_replies_are_private_and_hold_no_chapter_text(run, workdir):
    stop = lambda what: ExtractError("止める") if what == "usefulness 章2" else None
    assert run(Scripted(fail=stop)).code != 0

    kept = [p for p in workdir.path.rglob("*") if p.name not in ("full_text.txt", "metadata.json")]

    files = [p for p in kept if p.is_file()]
    assert len(list((workdir.path / "replies").iterdir())) == 5
    for path in kept:
        assert stat.S_IMODE(path.stat().st_mode) == (0o700 if path.is_dir() else 0o600)
    assert not any(body in p.read_text(encoding="utf-8") for p in files for body in BODIES)
