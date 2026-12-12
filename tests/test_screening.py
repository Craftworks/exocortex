"""重複の除去、主張 ID の確定、ふるい分け。"""
from __future__ import annotations

import json
import re
from collections import Counter

import pytest
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

from extractor.identify import drop_duplicates
from support.epub import Section
from support.fake_model import (FakeModel, candidate, evidence_of, handed_lines, instruction_of,
                                judged_items, reply_json, stage_of)

SONNET = "claude-sonnet-5-5"
OPUS = "claude-opus-5-5"

# 章ごとの本文。句は、この中の語を使う。
BODIES = (["alpha first.", "beta second.", "gamma third."], ["delta fourth.", "epsilon fifth."])


@pytest.fixture
def screen(cli, repo, corpus, claude_on_path):
    """章ごとに返す候補と、判定の仕方を与えて抽出し、(結果, 偽物のモデル) を返す。"""

    def call(claims: list[list[dict]], judge=None, bodies=BODIES):
        titles = [f"Topic {chr(65 + i)}" for i in range(len(bodies))]
        repo.add_catalog("synthetic-book", toc=[f"- {n} {t}" for n, t in enumerate(titles, 1)])
        corpus.add_epub("synthetic-book", [
            Section(f"Chapter {n}", [title, *body])
            for n, (title, body) in enumerate(zip(titles, bodies), 1)
        ])
        replies = iter([reply_json(*c) for c in [*claims, *[[]] * (len(bodies) - len(claims))]])
        model = FakeModel(reply=lambda prompt, model_id: next(replies))
        if judge:
            model.judge = judge
        return cli("extract", "--mode", "grounded", "--parallel", "1", "synthetic-book",
                   model=model), model

    return call


def claim_ids(workdir) -> list[str]:
    return [claim_id for claim_id, _, _ in workdir.claims_draft()[1]]


def dropped(workdir) -> list[tuple[str, str, str]]:
    return [(r["chapter"], r["slug"], r["dropped"]) for r in workdir.candidates()]


def judged(model) -> list[tuple[str, str, list[str]]]:
    """判定の呼び出しを、(工程, モデル, 渡した主張の文) にする。"""
    return [(stage_of(c.prompt), c.model_id, [i["claim"] for i in items])
            for c in model.calls if (items := judged_items(c.prompt)) is not None]


# --- 重複の除去と、主張 ID ---


def test_duplicates_are_removed_before_any_judgement(screen, workdir):
    result, model = screen([
        [candidate("alpha", slug="one", claim="Keep It Deep."),
         candidate("beta", slug="two", claim="keep  it deep")],
        [candidate("delta", slug="three", claim="Keep it deep。")],
    ])

    assert result.code == 0, result.err
    assert claim_ids(workdir) == ["synthetic-book#one"]
    assert dropped(workdir) == [("1", "two", "duplicate"), ("2", "three", "duplicate")]
    assert all("one" in r["reason"] for r in workdir.candidates())
    assert [claims for _, _, claims in judged(model)] == [["Keep It Deep."]] * 2


@pytest.mark.parametrize("mark", ["low_confidence", "conflict"])
def test_a_mark_on_a_removed_duplicate_stays_with_the_kept_one(screen, workdir, mark):
    result, model = screen([[
        candidate("alpha", slug="one", claim="同じ主張。"),
        candidate("beta", slug="two", claim="同じ主張。", **{mark: True}),
    ]])

    assert result.code == 0, result.err
    assert judged(model)[0] == ("actionability", OPUS, ["同じ主張。"])


def test_claims_that_differ_in_meaning_are_not_duplicates(screen, workdir):
    result, _ = screen([[
        candidate("alpha", slug="do", claim="上限を置く。"),
        candidate("alpha", slug="dont", claim="上限を置かない。"),
        candidate("alpha", slug="ratio", claim="比を1.5にする。"),
        candidate("alpha", slug="other-ratio", claim="比を15にする。"),
    ]])

    assert result.code == 0, result.err
    assert len(claim_ids(workdir)) == 4


@pytest.mark.parametrize("slug", [
    "Deep-Modules", "deep modules", "deep_modules", "-deep", "deep-", "deep--modules", "深い",
    "a#b", "a/b", "ａ",
])
def test_a_badly_formed_slug_is_not_made_into_a_claim_id(screen, workdir, slug):
    result, model = screen([[candidate("alpha", slug=slug)]])

    assert result.code == 0, result.err
    assert claim_ids(workdir) == []
    assert dropped(workdir) == [("1", slug, "slug")]
    assert judged(model) == []


def test_a_slug_used_twice_in_the_source_keeps_the_first_only(screen, workdir):
    result, model = screen([
        [candidate("alpha", slug="deep", claim="一つ目。")],
        [candidate("delta", slug="deep", claim="二つ目。")],
    ])

    assert result.code == 0, result.err
    assert claim_ids(workdir) == ["synthetic-book#deep"]
    assert dropped(workdir) == [("2", "deep", "slug")]
    assert [claims for _, _, claims in judged(model)] == [["一つ目。"]] * 2


# --- ふるい分け ---


def test_usefulness_is_judged_only_for_the_actionable(screen, workdir):
    def judge(stage, item):
        return item["claim"] != {"actionability": "実行できない。", "usefulness": "役に立たない。"}[stage]

    result, model = screen([
        [candidate("alpha", slug="good", claim="良い主張。"),
         candidate("beta", slug="vague", claim="実行できない。"),
         candidate("gamma", slug="idle", claim="役に立たない。")],
        [candidate("delta", slug="fine", claim="別の良い主張。")],
    ], judge=judge)

    assert result.code == 0, result.err
    assert judged(model) == [
        ("actionability", SONNET, ["良い主張。", "実行できない。", "役に立たない。"]),
        ("actionability", SONNET, ["別の良い主張。"]),
        ("usefulness", OPUS, ["良い主張。", "役に立たない。"]),
        ("usefulness", OPUS, ["別の良い主張。"]),
    ]
    assert claim_ids(workdir) == ["synthetic-book#good", "synthetic-book#fine"]
    assert [row[0] for row in workdir.citations_draft()] == claim_ids(workdir)
    assert dropped(workdir) == [("1", "vague", "actionability"), ("1", "idle", "usefulness")]
    assert [r["reason"] for r in workdir.candidates()] == ["偽物の理由"] * 2
    assert {r["verdict"] for r in workdir.candidates()} == {"supported"}
    assert workdir.claims_draft()[0]["models"] == {
        "candidates": SONNET, "actionability": SONNET, "usefulness": OPUS,
    }


@pytest.mark.parametrize("mark", ["low_confidence", "conflict"])
def test_marked_candidates_are_judged_by_the_upper_model(screen, workdir, mark):
    result, model = screen([[
        candidate("alpha", slug="plain", claim="印のない主張。"),
        candidate("beta", slug="marked", claim="印のある主張。", **{mark: True}),
    ]])

    assert result.code == 0, result.err
    assert judged(model) == [
        ("actionability", SONNET, ["印のない主張。"]),
        ("actionability", OPUS, ["印のある主張。"]),
        ("usefulness", OPUS, ["印のない主張。", "印のある主張。"]),
    ]
    assert claim_ids(workdir) == ["synthetic-book#plain", "synthetic-book#marked"]
    assert workdir.claims_draft()[0]["models"] == {
        "candidates": SONNET, "actionability": SONNET, "usefulness": OPUS, "escalation": OPUS,
    }


def test_the_upper_model_can_reject_a_marked_candidate(screen, workdir):
    result, model = screen(
        [[candidate("alpha", slug="marked", conflict=True), candidate("beta", slug="plain")]],
        judge=lambda stage, item: "marked" not in item["claim"])

    assert result.code == 0, result.err
    assert claim_ids(workdir) == ["synthetic-book#plain"]
    assert dropped(workdir) == [("1", "marked", "actionability")]


@pytest.mark.parametrize("claims, passes, models", [
    ([], True, {"candidates": SONNET}),
    ([candidate("no such phrase")], True, {"candidates": SONNET}),
    ([candidate("alpha")], False, {"candidates": SONNET, "actionability": SONNET}),
    ([candidate("alpha", conflict=True)], True,
     {"candidates": SONNET, "usefulness": OPUS, "escalation": OPUS}),
])
def test_models_records_only_the_steps_that_ran(screen, workdir, claims, passes, models):
    result, _ = screen([claims], judge=lambda stage, item: passes)

    assert result.code == 0, result.err
    assert workdir.claims_draft()[0]["models"] == models


def test_the_judge_gets_the_output_shape_only_as_an_argument(screen):
    result, model = screen([[candidate("alpha")]])

    assert result.code == 0, result.err
    judging = [c for c in model.calls if judged_items(c.prompt) is not None]
    assert len(judging) == 2
    for call in judging:
        assert call.schema["required"] == ["judgments"]
        # 項目の名前が引用符つきで現れるのは、末尾のデータだけである。
        instruction = instruction_of(call.prompt)
        for field in ("judgments", "properties", "reason"):
            assert f'"{field}"' not in instruction


def test_the_judge_reads_only_the_lines_around_the_evidence(screen):
    body = [f"line {n}." for n in range(1, 21)]

    result, model = screen([[candidate("line 10")]], bodies=[body])

    assert result.code == 0, result.err
    for call in model.calls[1:]:
        [item] = judged_items(call.prompt) or []
        assert set(item) == {"number", "claim", "evidence"}
        assert handed_lines(call.prompt) == body[7:12]
        assert evidence_of(call.prompt) == [body[7:12]]


def test_a_line_shared_by_candidates_is_handed_over_once(screen):
    body = [f"line {n}." for n in range(1, 21)]

    result, model = screen(
        [[candidate("line 9", slug="later"), candidate("line 7", slug="earlier")]], bodies=[body])

    assert result.code == 0, result.err
    for call in model.calls[1:]:
        assert handed_lines(call.prompt) == body[4:11]
        assert evidence_of(call.prompt) == [body[6:11], body[4:9]]
        # データの別の場所や指示の文にも、本文を重ねて書かない。
        assert [call.prompt.count(line) for line in body] == [0] * 4 + [1] * 7 + [0] * 9


def test_a_call_does_not_get_the_evidence_of_another_call(screen):
    body = [f"line {n}." for n in range(1, 21)]

    result, model = screen(
        [[candidate("line 3", slug="plain"), candidate("line 18", slug="marked", conflict=True)]],
        bodies=[body])

    assert result.code == 0, result.err
    plain, marked, both = [handed_lines(c.prompt) for c in model.calls[1:]]
    assert (plain, marked) == (body[0:5], body[15:20])
    assert both == [*body[0:5], *body[15:20]]


def test_anchors_far_apart_do_not_hand_over_what_lies_between(screen):
    body = [f"line {n}." for n in range(1, 21)]

    result, model = screen([[candidate("line 18", "line 3")]], bodies=[body])

    assert result.code == 0, result.err
    prompt = model.calls[1].prompt
    assert handed_lines(prompt) == evidence_of(prompt)[0] == [*body[0:5], *body[15:20]]
    # 省いた所は、行番号が飛ぶことで分かる。
    [item] = judged_items(prompt) or []
    numbers = item["evidence"]
    assert [b - a for a, b in zip(numbers, numbers[1:])] == [1, 1, 1, 1, 11, 1, 1, 1, 1]


def test_the_evidence_does_not_leave_the_chapter(screen):
    result, model = screen([[candidate("gamma")], [candidate("delta", slug="d")]])

    assert result.code == 0, result.err
    first, second = [handed_lines(c.prompt) for c in model.calls[2:4]]
    assert first[-1] == "gamma third." and not any("delta" in line for line in first)
    assert second[0] == "Chapter 2" and not any("gamma" in line for line in second)


def _judgments(*items) -> str:
    return json.dumps({"judgments": list(items)})


GOOD = {"number": 1, "pass": True, "reason": "ok"}


@pytest.mark.parametrize("reply", [
    "not json SECRET",
    "{}",
    _judgments(),  # 判定の漏れ
    _judgments(GOOD, GOOD),  # 同じ候補が2回
    _judgments(GOOD | {"number": 2}),  # 渡していない番号
    _judgments(GOOD | {"number": True}),
    _judgments(GOOD | {"pass": "SECRET"}),
    _judgments(GOOD | {"reason": "SECRET" * 100}),  # 長い引用が入らないようにする
    _judgments(GOOD | {"claim": "SECRET"}),
])
def test_a_judgement_not_matching_the_shape_stops_without_drafts(cli, repo, corpus, claude_on_path,
                                                                 workdir, reply):
    repo.add_catalog("synthetic-book")
    corpus.add_epub("synthetic-book", [Section("Chapter 1", ["Topic A", "alpha."])])

    class Broken(FakeModel):
        def ask(self, prompt, *, model_id, schema):
            return reply if judged_items(prompt) else reply_json(candidate("alpha"))

    result = cli("extract", "--mode", "grounded", "synthetic-book", model=Broken())

    assert result.code != 0
    assert "章 1" in result.err
    assert "SECRET" not in result.err
    assert not workdir.claims_file.exists()
    assert not workdir.citations_file.exists()
    assert not workdir.candidates_file.exists()


# --- 性質 ---

# 重なりやすい主張の文とスラッグ。形式に合わないスラッグも混ぜる。
STATEMENT = st.sampled_from(["甲。", "甲", "乙。", "A b.", "a  B", "c- d", "cd", "。"])
SLUG = st.one_of(st.sampled_from(["x", "y", "x-1", "X", "x y", "-"]), st.from_regex(
    r"[a-z0-9]{1,3}(-[a-z0-9]{1,3})?", fullmatch=True))
RECORD = st.fixed_dictionaries({"chapter": st.sampled_from(["1", "2"]), "claim": STATEMENT,
                                "slug": SLUG})


@settings(max_examples=300, deadline=None)
@given(records=st.lists(RECORD, max_size=8))
def test_removing_duplicates_twice_changes_nothing(records):
    kept, removed = drop_duplicates(records)

    assert drop_duplicates(kept) == (kept, [])
    assert len(kept) + len(removed) == len(records)


GENERATED = st.lists(
    st.builds(
        candidate, st.sampled_from(["alpha", "delta", "no such phrase"]),
        claim=STATEMENT, slug=SLUG, low_confidence=st.booleans(), conflict=st.booleans(),
    ),
    max_size=6,
)


@settings(
    max_examples=100, deadline=None,
    # 合成のリポジトリと作業場所は、例ごとに上書きするので、使い回してよい。
    suppress_health_check=[HealthCheck.function_scoped_fixture],
)
@given(claims=st.tuples(GENERATED, GENERATED),
       rejected=st.sets(st.tuples(st.sampled_from(["actionability", "usefulness"]), STATEMENT)))
def test_every_candidate_ends_up_in_exactly_one_place_with_a_unique_id(screen, workdir, claims,
                                                                       rejected):
    result, _ = screen(list(claims), judge=lambda stage, item: (stage, item["claim"]) not in rejected)

    assert result.code == 0, result.err
    _, drafted = workdir.claims_draft()
    ids = [claim_id for claim_id, _, _ in drafted]
    assert len(ids) == len(set(ids))
    assert all(re.fullmatch(r"synthetic-book#[a-z0-9]+(-[a-z0-9]+)*", i) for i in ids)

    def key(slug, claim, anchors):
        return slug, " ".join(claim.split()), tuple(anchors)

    placed = Counter(key(i.split("#")[1], text, block["anchors"]) for i, block, text in drafted)
    placed += Counter(key(r["slug"], r["claim"], r["anchors"]) for r in workdir.candidates())
    generated = [c for chapter in claims for c in chapter]
    assert placed == Counter(
        key(" ".join(c["slug"].split()), c["claim"], c["anchors"]) for c in generated)
    assert all(r["dropped"] and r["reason"] for r in workdir.candidates())


# --- 対立の印がある候補を落とさない例外 ---


def instructions_by_stage(model):
    return {stage_of(c.prompt): instruction_of(c.prompt) for c in model.calls
            if judged_items(c.prompt) is not None}


def test_both_judgements_state_the_exception_for_conflicting_candidates_only(screen):
    result, model = screen([[candidate("alpha")]])

    assert result.code == 0, result.err
    instructions = instructions_by_stage(model)
    assert set(instructions) == {"actionability", "usefulness"}
    for instruction in instructions.values():
        for word in ("conflict が true", "代わりの手順", "抽象的", "根拠が本文",
                     "判断の粒度"):
            assert word in instruction
        # 批判や評価という言葉で守ると、定義の説明まで当たる。範囲は印だけで決める。
        assert "批判" not in instruction


def test_usefulness_does_not_drop_what_the_reader_already_knows(screen):
    result, model = screen([[candidate("alpha")]])

    assert result.code == 0, result.err
    instructions = instructions_by_stage(model)
    for word in ("知っているかどうかは問わない", "事例を紹介するだけ", "定義や利点を説明するだけ"):
        assert word in instructions["usefulness"]
    assert "当然そうする" not in instructions["usefulness"]
    # 例外などで周知を挙げると、挙げていない候補は周知で落としてよいと読める。
    assert all("周知" not in instruction for instruction in instructions.values())


def test_the_judge_is_told_which_candidates_conflict(screen):
    result, model = screen([[
        candidate("alpha", slug="plain", claim="対立しない主張。"),
        candidate("beta", slug="against", claim="対立する主張。", conflict=True),
        candidate("gamma", slug="unsure", claim="確信の低い主張。", low_confidence=True),
    ]])

    assert result.code == 0, result.err
    handed = [item for c in model.calls for item in judged_items(c.prompt) or []]
    # 実行可能性と有用性の2回とも、対立の印がある候補にだけ付く。
    assert sorted((i["claim"], i.get("conflict", False)) for i in handed) == sorted(
        [("対立しない主張。", False), ("対立する主張。", True), ("確信の低い主張。", False)] * 2)
