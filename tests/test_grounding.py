"""spec のテスト5「接地検証」のうち抽出時の分。章ごとの候補と、句の照合。"""
from __future__ import annotations

import json
import re
import unicodedata

import pytest
from hypothesis import HealthCheck, assume, given, settings
from hypothesis import strategies as st

from extractor.normalize import line_break, normalize
from support.epub import Section
from support.fake_model import FakeModel, candidate, reply_json


def chapter(number: int, title: str, paragraphs: list[str]) -> Section:
    return Section(f"Chapter {number}", [title, *paragraphs])


# 全文テキストでの章1は、"Chapter 1" の行から始まる4段落。
CHAPTER_ONE = ["Deep modules hide detail.", "A module has an interface.",
               "Shallow modules leak 42 details."]
CHAPTER_TWO = ["Errors can be defined away.", "Masking handles exceptions low down."]


@pytest.fixture
def ground(cli, repo, corpus, claude_on_path, workdir):
    """章ごとの本文と、章ごとに返す候補を与えて抽出し、結果を返す。

    claims の i 番目は、i+1 章の呼び出しに返す。判定ではすべて落とすので、
    照合の結果は、すべての候補について候補ファイルに残る。
    """

    def call(claims: list[list[dict]], bodies=(CHAPTER_ONE, CHAPTER_TWO), extra=()):
        titles = [f"Topic {chr(65 + i)}" for i in range(len(bodies))]
        repo.add_catalog("synthetic-book", toc=[
            *(f"- {n} {t}" for n, t in enumerate(titles, 1)), "- Index",
        ])
        corpus.add_epub("synthetic-book", [
            *(chapter(n, t, list(body)) for n, (t, body) in enumerate(zip(titles, bodies), 1)),
            Section("Index", list(extra)),
        ])
        replies = iter([reply_json(*c) for c in claims])
        model = FakeModel(reply=lambda prompt, model_id: next(replies),
                          judge=lambda stage, item: False)
        return cli("extract", "--mode", "grounded", "--parallel", "1", "synthetic-book",
                   model=model)

    return call


def chapter_lines(workdir, ref: str) -> list[str]:
    start, end = next(c["lines"] for c in workdir.metadata()["chapters"] if c["chapter"] == ref)
    return workdir.text().split("\n")[start - 1:end]


def line_number(workdir, line: str) -> int:
    return workdir.text().split("\n").index(line) + 1


def test_anchors_in_the_chapter_are_supported_with_the_smallest_range(ground, workdir):
    result = ground([[candidate("Deep modules", "42 details", slug="deep", claim="深くする。")], []])

    assert result.code == 0, result.err
    assert workdir.candidates() == [{
        "chapter": "1", "slug": "deep", "claim": "深くする。",
        "anchors": ["Deep modules", "42 details"], "verdict": "supported",
        "low_confidence": False, "conflict": False,
        "dropped": "actionability", "reason": "偽物の理由",
        "lines": [line_number(workdir, CHAPTER_ONE[0]), line_number(workdir, CHAPTER_ONE[2])],
    }]


@pytest.mark.parametrize("anchors, verdict", [
    (["Errors can be defined away"], "wrong_chapter"),  # 章2にだけある
    (["Deep modules", "Masking handles"], "wrong_chapter"),  # 1つだけ章2にある
    (["no such phrase"], "unfound"),
    (["Masking handles", "no such phrase"], "unfound"),  # どの章にもない句がある
    (["zebra index entry"], "unfound"),  # 後付けにだけある
])
def test_candidates_outside_the_chapter_are_kept_with_a_reason(ground, workdir, anchors, verdict):
    result = ground([[candidate(*anchors)], []], extra=["zebra index entry"])

    assert result.code == 0, result.err
    [record] = workdir.candidates()
    assert record["verdict"] == verdict
    assert record["reason"]
    assert "lines" not in record
    # 理由には、原典の文も句も書かない。
    assert not any(anchor in record["reason"] for anchor in anchors)


@pytest.mark.parametrize("body, anchor, verdict", [
    (["See the report."], "port", "unfound"),  # 語の後ろ側
    (["A portable tool."], "port", "unfound"),  # 語の前側
    (["It has 1420 rows."], "42", "unfound"),
    (["Deep modules."], "Deep module", "unfound"),  # 単数形は、複数形の中にあるとみなさない
    (["A café."], "caf", "unfound"),  # ASCII でない文字も語の一部
    (["A coun-", "ter example."], "coun", "unfound"),  # 行末ハイフンで分かれた語の一部
    (["See the report.", "Open a port."], "port", "supported"),  # 後ろに語としての出現がある
    (["Use (port) 42."], "port", "supported"),  # 記号は区切り
    (["The port's number."], "port", "supported"),
    (["設計はAPIを隠す。"], "API", "supported"),  # 日本語の文字は区切り
    (["深いモジュール。"], "モジュ", "supported"),  # 日本語には語の境界を求めない
    (["Call f(x) now."], "(x)", "supported"),  # 端が記号の句は、その側の境界を見ない
])
def test_alphanumeric_anchors_match_only_whole_words(ground, workdir, body, anchor, verdict):
    result = ground([[candidate(anchor)]], bodies=[body])

    assert result.code == 0, result.err
    assert workdir.candidates()[0]["verdict"] == verdict


def test_range_skips_occurrences_inside_a_longer_word(ground, workdir):
    result = ground([[candidate("port")]], bodies=[["A report.", "filler.", "A port."]])

    assert result.code == 0, result.err
    line = line_number(workdir, "A port.")
    assert workdir.candidates()[0]["lines"] == [line, line]


def test_part_of_a_word_in_another_chapter_is_not_wrong_chapter(ground, workdir):
    result = ground([[candidate("port")], []], bodies=[["filler."], ["A report."]])

    assert result.code == 0, result.err
    assert workdir.candidates()[0]["verdict"] == "unfound"


def test_range_is_the_narrowest_one_when_anchors_repeat(ground, workdir):
    body = ["alpha early.", "filler.", "filler too.", "beta here.", "alpha late."]

    result = ground([[candidate("alpha", "beta")]], bodies=[body])

    assert result.code == 0, result.err
    assert workdir.candidates()[0]["lines"] == [
        line_number(workdir, "beta here."), line_number(workdir, "alpha late."),
    ]


@pytest.mark.parametrize("body, anchor, spanned", [
    (["The author’s ‘view’ holds."], "author's 'view'", 1),  # アポストロフィの字形
    (["The author's view holds."], "author’s view", 1),
    (["A coun-", "ter example."], "counter example", 2),  # 行末ハイフン
    (["A coun- ter example."], "counter", 1),
    (["Deep   modules hide", "detail."], "Deep modules hide detail", 2),  # 空白
    (["A well-known rule."], "well-known", 1),  # 空白のないハイフンは残す
    (["A well\u2010known rule."], "well-known", 1),  # ハイフンの字形
    (["A coun\u2010", "ter example."], "counter", 2),
    (["設計の", "原則を守る。"], "設計の原則", 2),  # 日本語は、行の切れ目に空白を入れない
    (["設計の 原則を守る。"], "設計の原則", 1),
])
def test_typography_does_not_reject_a_real_phrase(ground, workdir, body, anchor, spanned):
    result = ground([[candidate(anchor)]], bodies=[body])

    assert result.code == 0, result.err
    record = workdir.candidates()[0]
    assert record["verdict"] == "supported", record
    first, last = record["lines"]
    assert last - first + 1 == spanned


# --- 入力の隔離（spec のテスト7） ---


def test_each_call_gets_only_the_output_shape_and_its_chapter(cli, repo, corpus, claude_on_path,
                                                              workdir):
    repo.add_catalog("synthetic-book", toc=["- 1 Topic A", "- 2 Topic B", "- Index"])
    repo.add_claims("synthetic-book", mode="research").write_text(
        "---\nmode: research\n---\n\nRESEARCH-CLAIM-MARKER\n", encoding="utf-8")
    citations = repo.root / "citations" / "books" / "synthetic-book.md"
    citations.parent.mkdir(parents=True)
    citations.write_text("CITATIONS-MARKER\n", encoding="utf-8")
    corpus.add_epub("synthetic-book", [
        chapter(1, "Topic A", CHAPTER_ONE), chapter(2, "Topic B", CHAPTER_TWO),
        Section("Index", ["zebra index entry"]),
    ])
    model = FakeModel()

    result = cli("extract", "--mode", "grounded", "--parallel", "1", "synthetic-book", model=model)

    assert result.code == 0, result.err
    texts = ["\n".join(chapter_lines(workdir, ref)) for ref in ("1", "2")]
    assert len(model.calls) == 2
    assert all(call.prompt.endswith(text) for call, text in zip(model.calls, texts))
    # 本文より前の文と出力の形は章によらず同じで、本文のほかの情報を含まない。
    [preamble] = {call.prompt[: -len(text)] for call, text in zip(model.calls, texts)}
    [shape] = {json.dumps(call.schema, ensure_ascii=False) for call in model.calls}
    for marker in ("RESEARCH-CLAIM", "CITATIONS", "synthetic-book", "Synthetic Book", "Topic",
                   "modules", "zebra"):
        assert marker not in preamble + shape
    # 1回の読みで拾えるように、5種の観点を本文より前に示す。
    for viewpoint in ("フレームワーク", "原則", "事例", "反例", "用語"):
        assert f"\n- {viewpoint}：" in preamble
    # 出力の形は呼び出しの引数で渡すので、プロンプトには写さない。
    assert set(model.calls[0].schema["properties"]) == {"claims"}
    for field in ("claim", "slug", "anchors", "low_confidence", "conflict"):
        assert f'"{field}"' in shape
        assert f'"{field}"' not in preamble
    assert {call.model_id for call in model.calls} == {"claude-sonnet-5-5"}


def test_no_digest_file_is_left_in_the_workdir(cli, repo, corpus, claude_on_path, workdir):
    repo.add_catalog("synthetic-book")
    corpus.add_epub("synthetic-book")
    run = lambda: cli("extract", "--mode", "grounded", "synthetic-book", model=FakeModel())
    digests = workdir.path / "digests.json"

    first = run()

    assert first.code == 0, first.err
    assert not digests.exists()

    digests.write_text("[]\n", encoding="utf-8")  # 前の版の実行が残したもの
    second = run()

    assert second.code == 0, second.err
    assert not digests.exists()


# --- 出力の検査（spec のテスト4のうち句の上限） ---


@pytest.mark.parametrize("anchors", [[], [""], ["  "]])
def test_a_candidate_without_any_phrase_leaves_the_chapter_unread(ground, workdir, anchors):
    result = ground([[candidate("Deep modules")], [candidate(*anchors)]])

    assert result.code != 0
    assert "anchors" in result.err and "章 2" in result.err
    assert workdir.claims_draft()[0]["unread_chapters"] == ["2"]
    assert [c["chapter"] for c in workdir.candidates()] == ["1"]


NINE_WORDS = "one two three four five six seven eight nine"


@pytest.mark.parametrize("anchor, kept", [
    (NINE_WORDS, "one two three four five six seven eight"),
    # 全角の文字を含む句は、40文字まで
    ("あ" * 41, "あ" * 40),
    # 英数字の語は、途中で切らない
    ("あ" * 36 + "module", "あ" * 36),
    # 切ると本文と照合できなくなる所では切らない（行末ハイフンは次の語と結合する）
    ("one two three four five six seven pre- and",
     "one two three four five six seven"),
    ("あ" * 36 + "pre- and", "あ" * 36),
    # ダッシュは語を区切る。区切りの字は、本文のとおりに残す
    ("one\u2014two three\u2013four five six seven eight nine",
     "one\u2014two three\u2013four five six seven eight"),
])
def test_a_phrase_over_the_limits_is_cut_to_its_head(ground, workdir, anchor, kept):
    result = ground([[candidate(anchor)]], bodies=[[f"{anchor}."]])

    assert result.code == 0, result.err
    [record] = workdir.candidates()
    assert record["anchors"] == [kept]
    assert record["verdict"] == "supported"


@pytest.mark.parametrize("unusable", [
    "x" * 41,  # 空白のない長い文字列は、切る所がない
    "see " + "x" * 41,  # 長い語を含む句は、手前で切らずに外す
    "x" * 41 + "あ",  # 全角の文字があっても同じ
    "設計の原則 " + "x" * 41,
])
def test_a_phrase_that_cannot_be_cut_is_left_out(ground, workdir, unusable):
    result = ground([[candidate("Deep modules", unusable)], []])

    assert result.code == 0, result.err
    [record] = workdir.candidates()
    assert record["anchors"] == ["Deep modules"]
    assert record["verdict"] == "supported"


def test_a_candidate_with_no_usable_phrase_is_dropped_with_a_reason(ground, workdir):
    result = ground([[candidate("x" * 41, slug="long"), candidate("Deep modules")], []])

    assert result.code == 0, result.err
    records = {r["slug"]: r for r in workdir.candidates()}
    assert records["a-slug"]["verdict"] == "supported"
    dropped = records["long"]
    assert dropped["dropped"] == "anchors"
    assert dropped["reason"]
    assert dropped["anchors"] == []
    # 照合していないので、照合の結果は書かない。
    assert "verdict" not in dropped and "lines" not in dropped
    assert "x" * 41 not in workdir.candidates_file.read_text(encoding="utf-8")


def test_the_model_is_not_held_to_the_limits_that_the_code_applies(cli, repo, corpus,
                                                                   claude_on_path):
    # 呼び出しの出力の形で句の数や長さを縛ると、超えた章が、切り詰める前に失われる。
    repo.add_catalog("synthetic-book")
    corpus.add_epub("synthetic-book")
    model = FakeModel()

    assert cli("extract", "--mode", "grounded", "synthetic-book", model=model).code == 0

    [call] = model.calls
    anchors = call.schema["properties"]["claims"]["items"]["properties"]["anchors"]
    assert "maxItems" not in anchors and "maxLength" not in anchors["items"]
    # 縛らない上限は、項目の説明でモデルに伝える。
    for limit in ("3つまで", "40文字以内", "8語以内"):
        assert limit in anchors["description"]


def test_only_the_first_three_phrases_are_used(ground, workdir):
    result = ground([[candidate("Deep modules", "interface", "42 details", "no such phrase")], []])

    assert result.code == 0, result.err
    [record] = workdir.candidates()
    assert record["anchors"] == ["Deep modules", "interface", "42 details"]
    assert record["verdict"] == "supported"


@pytest.mark.parametrize("anchors", [
    ["a"],
    ["a", "b", "c"],
    ["あ" * 40],
    ["one two three four five six seven eight"],  # 40文字を超えても、英語は8語まで
])
def test_anchors_at_the_limits_are_accepted(ground, workdir, anchors):
    result = ground([[candidate(*anchors)]], bodies=[["filler."]])

    assert result.code == 0, result.err
    assert workdir.candidates()[0]["anchors"] == anchors


def _reply(**overrides) -> str:
    data = json.loads(reply_json(candidate("a")))
    data.update(overrides)
    return json.dumps(data)


@pytest.mark.parametrize("reply", [
    "not json SECRET",
    "[]",
    "{}",
    "[" * 100_000,
    _reply(extra="SECRET"),
    _reply(claims="SECRET"),
    _reply(claims=[{"claim": "x", "slug": "y"}]),
    _reply(claims=[candidate("a") | {"low_confidence": "SECRET"}]),
    _reply(claims=[candidate("a") | {"conflict": 1}]),
    _reply(claims=[candidate("a") | {"lines": [1, 2]}]),  # 行範囲はモデルに書かせない
    _reply(claims=[candidate("a") | {"chapter": "9"}]),
    _reply(claims=[candidate("a", claim="SECRET" * 100)]),
    _reply(claims=[candidate("a", slug="SECRET" * 20)]),
    _reply(claims=[candidate("a", claim=" ")]),
    _reply(claims=[candidate("a", claim="\ud800")]),  # UTF-8 で書けない
])
def test_output_not_matching_the_shape_stops_without_echoing_it(cli, repo, corpus, claude_on_path,
                                                                workdir, reply):
    repo.add_catalog("synthetic-book")
    corpus.add_epub("synthetic-book")

    result = cli("extract", "--mode", "grounded", "synthetic-book", model=FakeModel(reply=reply))

    assert result.code != 0
    assert "章 1" in result.err
    assert "SECRET" not in result.err
    assert not workdir.candidates_file.exists()


def test_failed_run_does_not_leave_the_previous_candidates(cli, repo, corpus, claude_on_path,
                                                           workdir):
    repo.add_catalog("synthetic-book")
    corpus.add_epub("synthetic-book")
    assert cli("extract", "--mode", "grounded", "synthetic-book", model=FakeModel()).code == 0

    result = cli("extract", "--mode", "grounded", "synthetic-book", model=FakeModel(reply="x"))

    assert result.code != 0
    assert not workdir.candidates_file.exists()


# --- 性質 ---

# 本文と句に使う語。繰り返し、行末ハイフン、字形の違いが起きやすい字を混ぜる。
WORD = st.one_of(
    st.sampled_from(["alpha", "beta", "al-", "pha", "it’s", "it's", "-", "ß", "İ", "設計", "ΟΔΟΣ"]),
    st.text(st.sampled_from("abAB12- ’'あ漢"), min_size=1, max_size=5),
)
LINE = st.lists(WORD, min_size=1, max_size=5).map(" ".join)
# 章の本文。空白だけの章は、抽出器が本文のない章として読まないので、作らない。
BODY = st.lists(LINE, min_size=1, max_size=6).filter(lambda body: any(map(str.strip, body)))


@settings(max_examples=500, deadline=None)
@given(text=st.one_of(st.text(), st.lists(WORD, max_size=8).map("\n".join)))
def test_normalizing_twice_changes_nothing(text):
    assert normalize(normalize(text)) == normalize(text)


@settings(max_examples=500, deadline=None)
@given(lines=st.lists(st.one_of(LINE, st.text(max_size=6)), max_size=6))
def test_joining_line_by_line_matches_normalizing_at_once(lines):
    joined = ""
    for line in filter(None, map(normalize, lines)):
        head, separator = line_break(joined, line)
        joined = head + separator + line

    assert joined == normalize("\n".join(lines))


# 空白で分ける言語の、語を作る文字。\u0307 は İ を casefold すると現れる結合文字。
IN_WORD = r"(?:[^\W_ぁ-ヿ㐀-鿿]|\u0307)"


def holds(text: str, anchor: str) -> bool:
    """正規化した text に、anchor が語の途中で切れずに現れるか。"""
    phrase = normalize(anchor)
    left = f"(?<!{IN_WORD})" if re.match(IN_WORD, phrase[0]) else ""
    right = f"(?!{IN_WORD})" if re.match(IN_WORD, phrase[-1]) else ""
    return re.search(left + re.escape(phrase) + right, text) is not None


PROPERTY = settings(
    max_examples=100, deadline=None,
    # 合成のリポジトリと作業場所は、例ごとに上書きするので、使い回してよい。
    suppress_health_check=[HealthCheck.function_scoped_fixture],
)


@PROPERTY
@given(bodies=st.lists(BODY, min_size=2, max_size=3), data=st.data())
def test_supported_range_is_inside_the_chapter_and_holds_every_anchor(ground, workdir, bodies,
                                                                      data):
    # 句は、本文のどこかの切れ端か、でたらめな語にする。
    joined = " ".join(" ".join(body) for body in bodies)
    piece = st.tuples(st.integers(0, len(joined) - 1), st.integers(1, 20)).map(
        lambda p: joined[p[0]:p[0] + p[1]])
    anchor = st.one_of(piece, WORD).filter(
        lambda a: a.strip() and len(a) <= 40 and len(a.split()) <= 8)
    claims = [[candidate(*data.draw(st.lists(anchor, min_size=1, max_size=3)))] for _ in bodies]

    result = ground(claims, bodies=bodies)

    assert result.code == 0, result.err
    lines = workdir.text().split("\n")
    ranges = {c["chapter"]: c["lines"] for c in workdir.metadata()["chapters"]}
    for record in workdir.candidates():
        first, last = ranges[record["chapter"]]
        chapter_text = normalize("\n".join(lines[first - 1:last]))
        everywhere = all(holds(chapter_text, a) for a in record["anchors"])
        assert (record["verdict"] == "supported") == everywhere, record
        if everywhere:
            start, end = record["lines"]
            assert first <= start <= end <= last
            held = normalize("\n".join(lines[start - 1:end]))
            assert all(holds(held, a) for a in record["anchors"]), record
            # 最小の範囲なので、どちらの端を1行削っても、句がそろわなくなる。行末ハイフンの
            # ある章は除く。範囲を切り出すと、章の中では結合されていた行が分かれるためである。
            hyphenated = any(line.endswith("-") for line in lines[first - 1:last])
            for shorter in () if hyphenated else (lines[start:end], lines[start - 1:end - 1]):
                rest = normalize("\n".join(shorter))
                assert not all(holds(rest, a) for a in record["anchors"]), record


@PROPERTY
@given(words=st.lists(st.sampled_from(["alpha", "beta", "it’s", "ß", "設計", "の", "原則", "12"]),
                      min_size=1, max_size=8),
       before=st.lists(LINE, max_size=4), after=st.lists(LINE, max_size=4),
       home=st.integers(0, 1), data=st.data())
def test_a_phrase_planted_in_a_chapter_is_always_supported_there(ground, workdir, words, before,
                                                                 after, home, data):
    phrase = " ".join(words)
    assume(len(phrase) <= 40)
    # 句は、語の切れ目で何行かに折り返して埋め込む。
    wrapped = words[0]
    for word in words[1:]:
        wrapped += data.draw(st.sampled_from([" ", "\n"])) + word
    bodies = [["filler."], ["filler."]]
    # 前後の行末ハイフンが句と結合しないよう、区切りの行で挟む。
    bodies[home] = [*before, ".", *wrapped.split("\n"), ".", *after]
    claims: list[list[dict]] = [[], []]
    claims[home] = [candidate(phrase)]

    result = ground(claims, bodies=bodies)

    assert result.code == 0, result.err
    assert workdir.candidates()[0]["verdict"] == "supported"


# 上限を超える句を作る語。切る所の判断が難しくなるものを混ぜる。
LONG_WORD = st.sampled_from(
    ["alpha", "it’s", "pre-", "and", "-", "a\u2014b", "設計", "の", "原則", "ＡＰＩ", "x" * 41, "y" * 20])


@PROPERTY
@given(words=st.lists(LONG_WORD, min_size=1, max_size=30),
       gaps=st.lists(st.sampled_from([" ", ""]), min_size=29, max_size=29))
def test_any_phrase_from_the_text_is_supported_after_cutting(ground, workdir, words, gaps):
    phrase = words[0] + "".join(gap + word for gap, word in zip(gaps, words[1:]))

    result = ground([[candidate(phrase)]], bodies=[[phrase]])

    assert result.code == 0, result.err
    [record] = workdir.candidates()
    if record["anchors"]:
        [anchor] = record["anchors"]
        assert phrase.startswith(anchor)
        assert record["verdict"] == "supported", record
        # 記録の上限（日本語などは文字数、英語は語数）に収まっている。
        if any(unicodedata.east_asian_width(c) in "WF" for c in anchor):
            assert len(anchor) <= 40
        else:
            parts = re.split(r"[\s\u2013\u2014]+", anchor)
            assert len(parts) <= 8 and max(map(len, parts)) <= 40
    else:
        assert record["dropped"] == "anchors"
