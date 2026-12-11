"""主張ファイルと citations の案。spec のテスト4「記録の検査」とテスト7「入力の隔離」。"""
from __future__ import annotations

import shutil

import pytest
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

from extractor.drafts import Claim, render_claims
from extractor.errors import ExtractError
from support.epub import Section
from support.fake_model import FakeModel, candidate, reply_json


def chapter(number: int, title: str, paragraphs: list[str]) -> Section:
    return Section(f"Chapter {number}", [title, *paragraphs])


@pytest.fixture
def draft(cli, repo, corpus, claude_on_path):
    """目次と原典の章を与え、呼び出しの順に候補を返す偽物のモデルで抽出する。"""

    def call(claims: list[list[dict]], toc=("- 1 Topic A",),
             sections=(chapter(1, "Topic A", ["Deep modules hide detail."]),)):
        repo.add_catalog("synthetic-book", toc=list(toc))
        corpus.add_epub("synthetic-book", list(sections))
        replies = iter([reply_json(*c) for c in claims])
        model = FakeModel(reply=lambda prompt, model_id: next(replies))
        return cli("extract", "--mode", "grounded", "--parallel", "1", "synthetic-book",
                   model=model)

    return call


def test_claims_draft_records_how_it_was_made(draft, repo, workdir):
    result = draft([[candidate("Deep modules")]], toc=["- 1 Topic A", "- 2 Topic B"])

    assert result.code == 0, result.err
    provenance, _ = workdir.claims_draft()
    metadata = workdir.metadata()
    assert provenance == {
        "id": "synthetic-book",
        "mode": "grounded",
        "inputs": ["corpus:books/synthetic-book.epub", "repo:catalog/books/synthetic-book.md"],
        "framework_commit": repo.head(),
        "source_sha256": metadata["source_sha256"],
        "text_sha256": metadata["text_sha256"],
        "unread_chapters": ["2"],
        "models": {"candidates": "claude-sonnet-5-5", "actionability": "claude-sonnet-5-5",
                   "usefulness": "claude-opus-5-5"},
    }


def test_claims_draft_holds_supported_candidates_only(draft, workdir):
    result = draft([[
        candidate("Deep modules", slug="deep", claim="モジュールは深くする。"),
        candidate("no such phrase", slug="ghost", claim="原典にない主張。"),
    ]])

    assert result.code == 0, result.err
    [record] = workdir.candidates()
    assert (record["slug"], record["dropped"]) == ("ghost", "grounding")
    _, claims = workdir.claims_draft()
    line = workdir.text().split("\n").index("Deep modules hide detail.") + 1
    assert claims == [(
        "synthetic-book#deep",
        {"id": "synthetic-book#deep", "status": "adopted",
         "anchors": ["Deep modules"], "lines": [line, line]},
        "モジュールは深くする。",
    )]


# --- citations の案 ---

SECTIONED_TOC = ["- 1 Topic A", "  - Deep Modules", "  - Information Hiding", "  - Layers",
                 "- 2 Topic B"]
SECTIONED = (
    Section("Chapter 1", body_html=(
        "<h1>Chapter 1</h1><p>Topic A</p><p>An opening remark.</p>"
        "<h2>Deep Modules</h2><p>Interfaces stay small.</p>"
        "<h2>Information Hiding</h2><p>Knowledge stays private.</p>"
        "<h2>Layers</h2><p>Each layer differs.</p>"
    )),
    chapter(2, "Topic B", ["Errors can be defined away."]),
)


def rows(workdir) -> dict[str, tuple[str, str]]:
    return {claim_id.split("#")[1]: (ref, section)
            for claim_id, ref, section in workdir.citations_draft()}


def test_citations_draft_gives_chapter_and_section_from_the_matched_lines(draft, workdir):
    result = draft([
        [candidate("Interfaces stay small", slug="deep"),
         candidate("Knowledge stays private", slug="hiding"),
         candidate("Each layer differs", slug="layers"),
         candidate("Information Hiding", slug="heading-itself"),
         candidate("An opening remark", slug="before-sections"),
         candidate("Interfaces stay small", "Knowledge stays private", slug="two-sections"),
         candidate("no such phrase", slug="ghost")],
        [candidate("defined away", slug="errors")],
    ], toc=SECTIONED_TOC, sections=SECTIONED)

    assert result.code == 0, result.err
    assert rows(workdir) == {
        "deep": ("1", "Deep Modules"),
        "hiding": ("1", "Information Hiding"),
        "layers": ("1", "Layers"),
        "heading-itself": ("1", "Information Hiding"),
        "before-sections": ("1", "未確認"),
        "two-sections": ("1", "未確認"),
        "errors": ("2", "—"),  # 目次に節がない章
    }
    _, claims = workdir.claims_draft()
    assert [row[0] for row in workdir.citations_draft()] == [heading for heading, _, _ in claims]
    # 章・節は citations にだけ書く。
    assert all(set(block) == {"id", "status", "anchors", "lines"} for _, block, _ in claims)


def test_section_is_unconfirmed_when_its_end_cannot_be_found(draft, workdir):
    toc = ["- 1 Topic A", "  - Deep Modules", "  - Renamed In The Book", "  - Layers"]

    result = draft([[
        candidate("Interfaces stay small", slug="maybe-deep"),
        candidate("Knowledge stays private", slug="renamed"),
        candidate("Each layer differs", slug="layers"),
    ]], toc=toc, sections=SECTIONED[:1])

    assert result.code == 0, result.err
    assert rows(workdir) == {
        # 節の見出しが1つ見つからないと、その手前の節がどこで終わるかは分からない。
        "maybe-deep": ("1", "未確認"),
        "renamed": ("1", "未確認"),
        "layers": ("1", "Layers"),
    }


def test_list_of_section_names_at_the_chapter_start_is_not_the_headings(draft, workdir):
    body = ["Topic A", "Deep Modules", "Layers", "An opening remark that is long enough to matter.",
            "Deep Modules", "Interfaces stay small. " * 5, "Layers", "Each layer differs. " * 5]

    result = draft([[candidate("An opening remark", slug="opening"),
                     candidate("Interfaces stay small", slug="deep")]],
                   toc=["- 1 Topic A", "  - Deep Modules", "  - Layers"],
                   sections=[Section("Chapter 1", body)])

    assert result.code == 0, result.err
    assert rows(workdir) == {"opening": ("1", "未確認"), "deep": ("1", "Deep Modules")}


@pytest.mark.parametrize("body", [
    # 節の見出しと同じ行が2つあり、どちらが見出しか分からない
    ["Deep Modules", "Interfaces stay small.", "Layers", "Each layer differs.",
     "Layers", "A long closing passage. " * 20],
    # 本物の見出しは改名されていて、本文の短い行が節の名前に似ている
    ["Deep Modules", "Interfaces stay small.", "layers.", "Each layer differs."],
    # 節の名前の一覧があるだけで、見出しがない
    ["Deep Modules", "Layers", "Interfaces stay small.", "Each layer differs."],
], ids=["repeated", "similar-line", "list-only"])
def test_section_is_not_guessed_from_a_line_that_may_not_be_the_heading(draft, workdir, body):
    result = draft([[candidate("Interfaces stay small", slug="deep"),
                     candidate("Each layer differs", slug="layers")]],
                   toc=["- 1 Topic A", "  - Deep Modules", "  - Layers"],
                   sections=[Section("Chapter 1", ["Topic A", *body])])

    assert result.code == 0, result.err
    assert rows(workdir) == {"deep": ("1", "未確認"), "layers": ("1", "未確認")}


# --- 入力の隔離と、書き先 ---


def test_existing_artifacts_are_neither_read_nor_changed(draft, repo, workdir):
    repo.add_claims("synthetic-book", mode="research")
    citations = repo.root / "citations" / "books" / "synthetic-book.md"
    citations.parent.mkdir(parents=True)
    citations.write_text("old\n", encoding="utf-8")
    before = {name: data for name, data in repo.snapshot().items() if not name.startswith("catalog")}

    result = draft([[candidate("Deep modules")]])

    assert result.code == 0, result.err
    after = {name: data for name, data in repo.snapshot().items() if not name.startswith("catalog")}
    assert after == before
    provenance, _ = workdir.claims_draft()
    assert provenance["inputs"] == [
        "corpus:books/synthetic-book.epub", "repo:catalog/books/synthetic-book.md",
    ]


def test_extraction_stops_before_the_model_when_the_commit_is_unknown(draft, repo, workdir):
    shutil.rmtree(repo.root / ".git")

    result = draft([])  # モデルを呼ぶと、返す候補がなくて失敗する

    assert result.code != 0
    assert "コミット" in result.err
    assert not workdir.claims_file.exists()


def test_failed_run_does_not_leave_the_previous_drafts(draft, workdir):
    assert draft([[candidate("Deep modules")]]).code == 0

    result = draft([[candidate()]])  # 句のない候補は、出力の形に合わない

    assert result.code != 0
    assert not workdir.claims_file.exists()
    assert not workdir.citations_file.exists()


# --- 記録の検査（spec のテスト4） ---

BODY_KEYS = ["text", "content", "excerpt", "full_text", "snippet", "quote", "Quote"]


@pytest.mark.parametrize("key", BODY_KEYS)
@pytest.mark.parametrize("where", ["provenance", "nested", "block"])
def test_body_text_keys_stop_before_writing(key, where):
    provenance: dict = {"id": "synthetic-book", "models": {}}
    block = {"id": "synthetic-book#a"}
    {"provenance": provenance, "nested": provenance["models"], "block": block}[where][key] = "SECRET"

    with pytest.raises(ExtractError) as error:
        render_claims(provenance, [Claim(block, "主張。", "1", "—")])

    assert key in str(error.value)
    assert "SECRET" not in str(error.value)


# --- 性質 ---

# 照合を通る句。YAML と Markdown の表で意味を持つ字を混ぜる。ANC は、citations に漏れたら
# 分かるための印である。
PLANTED = [f"ANC {tail}" for tail in (
    'say "hi"', "back\\slash", "[list]", "key: value # note", "x | y", "it’s", "```", "設計の原則",
)]
FREE = st.text(max_size=30).filter(str.strip)
MARKUP = st.sampled_from(["## 見出し", "```yaml", "---", "- 一覧", "1. 番号", "\\", "> 引用",
                          "一行目\n\n## 二行目", "a | b", "true", "x\x7f\u2028y"])
CANDIDATES = st.lists(
    st.tuples(
        st.one_of(MARKUP, FREE),
        st.lists(st.sampled_from([*PLANTED, "no such phrase"]), min_size=1, max_size=3),
    ),
    max_size=5,
)


@settings(
    max_examples=100, deadline=None,
    # 合成のリポジトリと作業場所は、例ごとに上書きするので、使い回してよい。
    suppress_health_check=[HealthCheck.function_scoped_fixture],
)
@given(given_candidates=CANDIDATES)
def test_drafts_read_back_as_written_and_citations_hold_no_body(draft, workdir, given_candidates):
    # 番号を付けて、重複の除去とスラッグの一意性で落ちないようにする。
    numbered = [(f"{claim} CLM{i}", f"slug-{i}", anchors)
                for i, (claim, anchors) in enumerate(given_candidates)]

    result = draft(
        [[candidate(*anchors, claim=claim, slug=slug) for claim, slug, anchors in numbered]],
        sections=[chapter(1, "Topic A", PLANTED)],
    )

    assert result.code == 0, result.err
    # 空白の並びは1つにまとめて記録する。
    expected = [
        (f"synthetic-book#{slug}", anchors, " ".join(claim.split()))
        for claim, slug, anchors in numbered if "no such phrase" not in anchors
    ]
    provenance, claims = workdir.claims_draft()
    assert provenance["text_sha256"] == workdir.metadata()["text_sha256"]
    assert provenance["unread_chapters"] == []
    # 埋め込んだ句は1行に1つなので、行範囲は句の行の最初と最後になる。
    full_text = workdir.text().split("\n")

    def span(anchors):
        numbers = [full_text.index(anchor) + 1 for anchor in anchors]
        return [min(numbers), max(numbers)]

    assert claims == [
        (claim_id, {"id": claim_id, "status": "adopted", "anchors": anchors,
                    "lines": span(anchors)}, text)
        for claim_id, anchors, text in expected
    ]
    assert workdir.citations_draft() == [[claim_id, "1", "—"] for claim_id, _, _ in expected]
    published = workdir.citations_file.read_text(encoding="utf-8")
    assert "CLM" not in published and "ANC" not in published
