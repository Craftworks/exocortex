"""照合し直す処理。spec のテスト5「接地検証」のうち、照合し直す分。"""
from __future__ import annotations

from pathlib import Path

import pytest
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

import extractor.textize
from support.epub import Section
from support.fake_model import FakeModel, candidate, reply_json

DRAFT = "tmp:exocortex-work/synthetic-book/claims.md"


def chapter(number: int, title: str, paragraphs: list[str]) -> Section:
    return Section(f"Chapter {number}", [title, *paragraphs])


TOC = ("- 1 Topic A", "- 2 Topic B")
SECTIONS = (
    chapter(1, "Topic A", ["Deep modules hide detail.", "Interfaces stay small."]),
    chapter(2, "Topic B", ["Errors can be defined away."]),
)


@pytest.fixture
def draft(cli, repo, corpus, claude_on_path):
    """2章の原典から、章ごとに1件の主張がある案を作る。"""

    def call(claims=None, sections=SECTIONS):
        repo.add_catalog("synthetic-book", toc=list(TOC))
        corpus.add_epub("synthetic-book", list(sections))
        claims = claims or [[candidate("Deep modules", slug="deep")],
                            [candidate("defined away", slug="errors")]]
        replies = iter([reply_json(*c) for c in claims])
        model = FakeModel(reply=lambda prompt, model_id: next(replies))
        result = cli("extract", "--mode", "grounded", "--parallel", "1", "synthetic-book",
                     model=model)
        assert result.code == 0, result.err

    return call


def test_fresh_drafts_have_no_findings(draft, cli):
    draft()

    result = cli("check")

    assert result.code == 0, result.out + result.err
    assert f"{DRAFT}: 接地検証 2 件、所見 0 件" in result.out


def edit(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert text.count(old) == 1, (old, text)
    path.write_text(text.replace(old, new), encoding="utf-8")


def findings(out: str) -> dict[str, str]:
    """所見の行を、主張 ID ごとの理由にする。"""
    rows = [line[2:].split(": ", 1) for line in out.splitlines() if line.startswith("  ")]
    return {claim_id.split("#")[-1]: reason for claim_id, reason in rows}


def import_drafts(repo, workdir) -> tuple[Path, Path]:
    """突き合わせの後のように、案を claims/ と citations/ に置いて、作業場所の案を消す。"""
    placed = []
    for name, draft_file in (("claims", workdir.claims_file), ("citations", workdir.citations_file)):
        path = repo.root / name / "books" / "synthetic-book.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        draft_file.replace(path)
        placed.append(path)
    return placed[0], placed[1]


# --- claims/ の主張ファイル ---


def test_imported_claims_are_checked_with_chapters_from_citations(draft, cli, repo, workdir):
    draft()
    _, citations = import_drafts(repo, workdir)
    edit(citations, "| synthetic-book#deep | 1 |", "| synthetic-book#deep | 2 |")

    result = cli("check")

    assert result.code == 1
    assert "repo:claims/books/synthetic-book.md: 接地検証 2 件、所見 1 件" in result.out
    assert findings(result.out) == {"deep": "wrong_chapter: 章 2 にない句が、章 1 にある"}


def test_research_claims_are_not_checked(cli, repo):
    repo.add_catalog("synthetic-book")
    repo.add_claims("synthetic-book", mode="research")

    result = cli("check")

    assert result.code == 0, result.out + result.err
    assert "照合し直す主張ファイルがない" in result.out


def test_claims_file_with_unreadable_mode_is_not_skipped_silently(cli, repo):
    repo.add_catalog("synthetic-book")
    repo.add_claims("synthetic-book", mode="grouded")

    result = cli("check")

    assert result.code == 1
    assert "mode" in result.out


# --- ハッシュ ---


@pytest.mark.parametrize("key, what", [("source_sha256", "原典ファイル"),
                                       ("text_sha256", "全文テキスト")])
def test_hash_mismatch_invalidates_lines_without_matching(draft, cli, workdir, key, what):
    draft()
    recorded = workdir.metadata()[key]
    edit(workdir.claims_file, recorded, "0" * 64)
    # 照合していれば、この句は unfound になる。
    edit(workdir.claims_file, '["Deep modules"]', '["no such phrase"]')

    result = cli("check")

    reason = f"{what}の SHA-256 が来歴記録と違う。行範囲は無効（照合していない）"
    assert result.code == 1
    assert findings(result.out) == {"deep": reason, "errors": reason}


def test_replaced_source_file_is_reported_even_when_it_cannot_be_read(draft, cli, corpus):
    draft()
    corpus.add("synthetic-book", "epub", b"broken")

    result = cli("check")

    assert result.code == 1
    assert findings(result.out)["deep"].startswith("原典ファイルの SHA-256")


# --- 照合の所見 ---


def test_findings_name_the_claim_and_the_reason_only(draft, cli, workdir):
    draft([[candidate("Deep modules", slug="moved"),
            candidate("Interfaces stay small", slug="gone"),
            candidate("hide detail", slug="no-row"),
            candidate("stay small", slug="kept")],
           [candidate("defined away", slug="too-many")]])
    line = workdir.text().split("\n").index("Deep modules hide detail.") + 1
    edit(workdir.claims_file, f'anchors: ["Deep modules"]\nlines: [{line}, {line}]',
         f'anchors: ["Deep modules"]\nlines: [{line}, {line + 1}]')
    edit(workdir.claims_file, '["Interfaces stay small"]', '["SECRET phrase"]')
    edit(workdir.claims_file, '["defined away"]', '["a", "b", "c", "d"]')
    edit(workdir.citations_file, "| synthetic-book#no-row | 1 | — |\n", "")

    result = cli("check")

    assert result.code == 1
    assert findings(result.out) == {
        "moved": f"lines が記録と違う。照合し直すと [{line}, {line}]",
        "gone": "unfound: anchors の 1 番目が、どの章にもない",
        "no-row": "citations に行がなく、章が分からない",
        "too-many": "anchors は、1つ以上3つまでの一覧にする",
    }
    printed = result.out + result.err
    for body in ("SECRET", "Deep modules", "hide detail", "defined away", "合成の主張"):
        assert body not in printed


def test_claim_listed_in_citations_but_unreadable_is_a_finding(draft, cli, workdir):
    draft()
    edit(workdir.claims_file, "```yaml\nid: synthetic-book#errors", "```yml\nid: synthetic-book#errors")

    result = cli("check")

    assert result.code == 1
    assert findings(result.out) == {
        "2 番目の主張": "id を持つ YAML のブロックが読めない",
        "errors": "citations にあるが、主張ファイルから読めない",
    }


@pytest.mark.parametrize("anchor", [
    "one two three four five six seven eight nine",
    "あ" * 41,
    "x" * 41,
])
def test_a_phrase_over_the_limits_in_a_record_is_a_finding(draft, cli, workdir, anchor):
    # モデルの出力と違い、記録の句は切り詰めない。
    draft()
    edit(workdir.claims_file, '["defined away"]', f'["{anchor}"]')

    result = cli("check")

    assert result.code == 1
    assert findings(result.out) == {
        "errors": "anchors の 1 番目が長すぎる。40文字以内（英語は8語以内）にする",
    }


# --- 原典がない環境 ---


@pytest.mark.parametrize("absent", ["file", "variable"])
def test_check_is_skipped_without_the_source(draft, cli, corpus, monkeypatch, absent):
    draft()
    if absent == "file":
        (corpus.root / "books" / "synthetic-book.epub").unlink()
    else:
        monkeypatch.delenv("EXOCORTEX_CORPUS")

    result = cli("check")

    assert result.code == 0, result.out + result.err
    assert f"{DRAFT}: 接地検証を省略" in result.out


# --- 性質 ---

PHRASES = ["Deep modules", "hide detail. Interfaces", "stay small", "defined away",
           'say "hi"', "x | y", "back\\slash", "設計の原則", "no such phrase"]
CLAIMS = st.lists(st.lists(st.sampled_from(PHRASES), min_size=1, max_size=3), max_size=4)
REUSED_FIXTURES = settings(
    max_examples=50, deadline=None,
    # 合成のリポジトリと作業場所は、例ごとに上書きするので、使い回してよい。
    suppress_health_check=[HealthCheck.function_scoped_fixture],
)
PLANTED = (
    chapter(1, "Topic A", ["Deep modules hide detail.", "Interfaces stay small.",
                           'say "hi"', "x | y", "back\\slash"]),
    chapter(2, "Topic B", ["Errors can be defined away.", "設計の原則", "stay small"]),
)


@REUSED_FIXTURES
@given(first=CLAIMS, second=CLAIMS)
def test_rechecking_fresh_drafts_finds_nothing(draft, cli, first, second):
    draft([[candidate(*anchors, slug=f"c{n}-{i}") for i, anchors in enumerate(claims)]
           for n, claims in enumerate((first, second))], sections=PLANTED)

    result = cli("check")

    assert result.code == 0, result.out + result.err
    assert "所見 0 件" in result.out


@REUSED_FIXTURES
@given(data=st.data())
def test_any_changed_character_of_the_full_text_is_detected(draft, cli, workdir, data):
    draft()
    at = data.draw(st.integers(0, len(workdir.text()) - 1))
    sanitize = extractor.textize.sanitize_extracted_text

    def altered(raw):
        text, removed = sanitize(raw)
        if at < len(text):
            text = text[:at] + ("y" if text[at] == "x" else "x") + text[at + 1:]
        return text, removed

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(extractor.textize, "sanitize_extracted_text", altered)
        result = cli("check")

    assert result.code == 1
    assert all(r.startswith("全文テキストの SHA-256") for r in findings(result.out).values())
    assert len(findings(result.out)) == 2


# --- 手で編集して読めなくなったファイル ---


@pytest.mark.parametrize("hash_changed", [False, True])
def test_claim_with_an_unreadable_block_is_not_skipped_silently(draft, cli, workdir, hash_changed):
    draft()
    text = workdir.claims_file.read_text(encoding="utf-8")
    workdir.claims_file.write_text(text.replace("```yaml", "``` yaml"), encoding="utf-8")
    if hash_changed:
        edit(workdir.claims_file, workdir.metadata()["text_sha256"], "0" * 64)
    workdir.citations_file.unlink()

    result = cli("check")

    assert result.code == 1, result.out
    assert "所見 2 件" in result.out
    assert "1 番目の主張" in result.out and "2 番目の主張" in result.out


def test_one_unreadable_file_does_not_stop_the_others(draft, cli, repo):
    draft()
    broken = repo.add_claims("another-book", mode="grounded")
    broken.write_bytes(b"\xff\xfe")

    result = cli("check")

    assert result.code == 1
    assert "repo:claims/books/another-book.md: エラー" in result.out
    assert f"{DRAFT}: 接地検証 2 件、所見 0 件" in result.out
