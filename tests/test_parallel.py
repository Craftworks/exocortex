"""モデルの呼び出しの並列。同時に走る数、出力の順序、失敗したときの扱い。"""
from __future__ import annotations

import re
import threading
import time

import pytest

from extractor.errors import ExtractError
from support.epub import Section
from support.fake_model import FakeModel, candidate, judged_items, reply_json, stage_of

CHAPTERS = 8
WAIT_SECONDS = 5
STAGES = ("候補", "actionability", "usefulness")


def what_is_asked(prompt: str) -> tuple[str, int]:
    """呼び出しの (工程, 章の番号)。章の本文の語 body<章>x で章を見分ける。"""
    [chapter] = {int(n) for n in re.findall(r"body(\d+)x", prompt)}
    return ("候補" if judged_items(prompt) is None else stage_of(prompt)), chapter


class ChapterModel(FakeModel):
    """章ごとに1件の候補を返す。before は、返答の前に (工程, 章) で呼ぶ。"""

    def __init__(self, before=lambda stage, chapter: None):
        super().__init__()
        self.before = before
        self.asked: list[tuple[str, int]] = []

    def ask(self, prompt, *, model_id, schema):
        stage, chapter = what_is_asked(prompt)
        self.asked.append((stage, chapter))
        self.before(stage, chapter)
        if stage != "候補":
            return super().ask(prompt, model_id=model_id, schema=schema)
        return reply_json(candidate(f"body{chapter}x", slug=f"slug{chapter}"))


@pytest.fixture
def run(cli, repo, corpus, claude_on_path):
    numbers = range(1, CHAPTERS + 1)
    repo.add_catalog("synthetic-book", toc=[f"- {n} Topic {n}" for n in numbers])
    corpus.add_epub("synthetic-book", [
        Section(f"Chapter {n}", [f"Topic {n}", f"body{n}x here."]) for n in numbers])

    def call(model, *options):
        return cli("extract", "--mode", "grounded", *options, "synthetic-book", model=model)

    return call


@pytest.mark.parametrize("options, limit", [
    ((), 4), (("--parallel", "2"), 2), (("--parallel", "1"), 1),
])
def test_calls_in_flight_reach_the_limit_and_never_exceed_it(run, options, limit):
    # limit 件がそろうまで、どの呼び出しも返らない。並列に呼ばなければ、時間切れになる。
    together = threading.Barrier(limit, timeout=WAIT_SECONDS)
    lock = threading.Lock()
    running: list[str] = []
    peaks = dict.fromkeys(STAGES, 0)

    def before(stage, chapter):
        with lock:
            running.append(stage)
            assert set(running) == {stage}  # 次の工程は、前の工程が終わってから呼ぶ
            peaks[stage] = max(peaks[stage], len(running))
        together.wait()
        time.sleep(0.02)  # 上限を超える呼び出しがあれば、この間に始まる
        with lock:
            running.remove(stage)

    done = run(ChapterModel(before), *options)

    assert done.code == 0, done.err
    assert peaks == dict.fromkeys(STAGES, limit)


@pytest.mark.parametrize("parallel", ["0", "-1", "many"])
def test_the_limit_must_be_a_positive_number(run, parallel):
    model = ChapterModel()

    with pytest.raises(SystemExit):
        run(model, "--parallel", parallel)

    assert model.asked == []


class Uneven(FakeModel):
    """後の章ほど早く返す。スラッグの重なり、照合で落ちる候補、読めない章を混ぜる。"""

    def ask(self, prompt, *, model_id, schema):
        stage, chapter = what_is_asked(prompt)
        time.sleep((CHAPTERS - chapter) * 0.02)
        if stage != "候補":
            return super().ask(prompt, model_id=model_id, schema=schema)
        if chapter in (3, 6):
            return "not json"
        return reply_json(
            candidate(f"body{chapter}x", slug="shared", claim=f"重なる{chapter}。"),
            candidate(f"body{chapter}x", slug=f"own{chapter}"),
            candidate("nowhere", slug=f"lost{chapter}"),
        )


def test_the_outputs_do_not_depend_on_the_limit(run, workdir):
    def outputs(parallel):
        done = run(Uneven(judge=lambda stage, item: "own5" not in item["claim"]),
                   "--parallel", parallel)
        assert done.code == 1
        files = {name: (workdir.path / name).read_text(encoding="utf-8")
                 for name in ("claims.md", "citations.md", "candidates.json", "digests.json")}
        for kept in (workdir.path / "replies").iterdir():
            kept.unlink()  # 次の実行も、すべて呼び直させる
        # 章を読めなかった知らせは、届いた順に出る。
        return files, done.out, sorted(done.err.splitlines())

    serial = outputs("1")
    parallel = outputs("4")

    assert parallel == serial
    assert [claim_id.partition("#")[2] for claim_id, _, _ in workdir.claims_draft()[1]] == [
        "shared", "own1", "own2", "own4", "own7", "own8"]
    assert [(r["chapter"], r["slug"]) for r in workdir.candidates() if r["dropped"] == "slug"] == [
        (n, "shared") for n in ("2", "4", "5", "7", "8")]


def failing_while_others_run(stage_to_fail: str, parallel: int, failure: BaseException):
    """stage_to_fail の第1章を、同じ工程の呼び出しが parallel 件走っている間に失敗させる。"""
    together = threading.Barrier(parallel, timeout=WAIT_SECONDS)
    failed = threading.Event()

    def before(stage, chapter):
        if stage != stage_to_fail or chapter > parallel:
            return
        together.wait()
        if chapter == 1:
            failed.set()
            raise failure
        assert failed.wait(WAIT_SECONDS)
        time.sleep(0.1)  # 失敗が伝わった後で返る

    return before


@pytest.mark.parametrize("stage", STAGES)
@pytest.mark.parametrize("failure", [ExtractError("使用枠の上限"), KeyboardInterrupt()])
def test_after_a_failure_nothing_new_starts_and_finished_calls_are_kept(run, stage, failure):
    first = ChapterModel(failing_while_others_run(stage, 4, failure))
    if isinstance(failure, KeyboardInterrupt):
        with pytest.raises(KeyboardInterrupt):
            run(first)
    else:
        stopped = run(first)
        assert stopped.code != 0
        assert "使用枠の上限" in stopped.err

    assert sorted(c for s, c in first.asked if s == stage) == [1, 2, 3, 4]
    assert {s for s, _ in first.asked} == set(STAGES[:STAGES.index(stage) + 1])

    second = ChapterModel()
    done = run(second)

    assert done.code == 0, done.err
    assert sorted(c for s, c in second.asked if s == stage) == [1, 5, 6, 7, 8]


def test_an_unreadable_chapter_is_reported_even_if_a_later_call_stops_the_extraction(run):
    class Both(ChapterModel):
        def ask(self, prompt, *, model_id, schema):
            reply = super().ask(prompt, model_id=model_id, schema=schema)
            _, chapter = what_is_asked(prompt)
            if chapter == 3:
                raise ExtractError("使用枠の上限")
            return "not json" if chapter == 2 else reply

    stopped = run(Both(), "--parallel", "1")

    assert stopped.code != 0
    assert "章 2 を読めなかった" in stopped.err
