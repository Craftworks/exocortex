"""解説ファイルの検査。継ぎ目は `exocortex check` の終了コードと出力だけ。

解説ファイルの検査は corpus を要さないので、どのテストも corpus を用意しない。
"""
from __future__ import annotations

import pytest

HASH = "a" * 64
OTHER_HASH = "b" * 64
LABEL = "repo:claims/books/synthetic-book.explanations.md"


def claims_text(*ids: str, mode: str = "grounded", text_sha256: str = HASH) -> str:
    head = f"---\nid: synthetic-book\nmode: {mode}\ntext_sha256: {text_sha256}\n---\n"
    return head + "".join(
        f"\n## {i}\n\n```yaml\nid: synthetic-book#{i}\nlines: [1, 2]\n```\n\n合成の主張。\n"
        for i in ids
    )


def explanations_text(*ids: str, text_sha256: str = HASH, frontmatter: str = "",
                      block: str = "") -> str:
    head = f"---\nid: synthetic-book\ntext_sha256: {text_sha256}\n{frontmatter}---\n"
    return head + "".join(
        f"\n## {i}\n\n```yaml\nid: synthetic-book#{i}\nlines: [3, 4]\nmodel: author\n{block}```\n\n"
        "### 理由\n\n合成の解説。\n"
        for i in ids
    )


@pytest.fixture
def place(repo):
    def call(claims: str | None, explanations: str):
        base = repo.root / "claims" / "books"
        base.mkdir(parents=True, exist_ok=True)
        if claims is not None:
            (base / "synthetic-book.md").write_text(claims, encoding="utf-8")
        (base / "synthetic-book.explanations.md").write_text(explanations, encoding="utf-8")

    return call


def findings(out: str) -> dict[str, str]:
    rows = [line[2:].split(": ", 1) for line in out.splitlines() if line.startswith("  ")]
    return {claim_id.split("#")[-1]: reason for claim_id, reason in rows}


def test_explanations_file_is_not_read_as_a_claims_file(cli, repo, place):
    repo.add_catalog("synthetic-book")
    place(None, explanations_text("deep"))

    result = cli("check")

    assert "出典が目録にない" not in result.out
    assert "synthetic-book.explanations: " not in result.out
    assert "照合し直す主張ファイルがない" in result.out


def test_clean_explanations_have_no_findings(cli, repo, place):
    repo.add_catalog("synthetic-book")
    place(claims_text("deep", "errors"), explanations_text("deep"))

    result = cli("check")

    assert f"{LABEL}: 解説 1 件、所見 0 件" in result.out
    assert findings(result.out) == {}
    assert "synthetic-book.md: 接地検証を省略" in result.out  # 主張ファイルの検査は変わらない


def test_claims_check_output_is_the_same_with_or_without_explanations(cli, repo, place):
    repo.add_catalog("synthetic-book")
    place(claims_text("deep"), explanations_text("deep"))
    with_it = cli("check")
    (repo.root / "claims" / "books" / "synthetic-book.explanations.md").unlink()
    without = cli("check")

    claims_lines = [line for line in with_it.out.splitlines() if "explanations" not in line
                    and "解説" not in line]
    assert claims_lines == without.out.splitlines()
    assert with_it.code == without.code


def test_no_explanations_keeps_the_output(cli, repo):
    result = cli("check")

    assert result.code == 0
    assert result.out.strip() == "check: 照合し直す主張ファイルがない"


def test_different_text_hash_invalidates_lines(cli, repo, place):
    place(claims_text("deep"), explanations_text("deep", text_sha256=OTHER_HASH))

    result = cli("check")

    assert result.code == 1
    assert f"{LABEL}: 解説 1 件、所見 1 件" in result.out
    assert "text_sha256" in findings(result.out)["deep"]
    assert "lines は無効" in findings(result.out)["deep"]


@pytest.mark.parametrize("case", ["missing_id", "research", "no_claims_file"])
def test_explanation_without_a_grounded_claim_is_a_finding(cli, repo, place, case):
    claims = {
        "missing_id": claims_text("errors"),
        "research": claims_text("deep", mode="research"),
        "no_claims_file": None,
    }[case]
    place(claims, explanations_text("deep"))

    result = cli("check")

    assert result.code == 1
    assert "grounded 方式の主張として存在しない" in findings(result.out)["deep"]


def test_explanation_block_without_id_is_a_finding(cli, repo, place):
    place(claims_text("deep"), explanations_text("deep").replace("```yaml", "``` yaml"))

    result = cli("check")

    assert result.code == 1
    assert "id を持つ YAML のブロックが読めない" in result.out


@pytest.mark.parametrize("where", ["block", "frontmatter"])
@pytest.mark.parametrize("key", ["text", "quote"])
def test_body_key_in_explanations_is_an_error_without_its_value(cli, repo, place, where, key):
    line = f"{key}: SECRET-VALUE\n"
    text = (explanations_text("deep", block=line) if where == "block"
            else explanations_text("deep", frontmatter=line))
    place(claims_text("deep"), text)

    result = cli("check")

    assert result.code == 1
    assert f"{LABEL}: エラー: 記録に本文系のキー {key} がある" in result.out
    assert "SECRET-VALUE" not in result.out + result.err


def test_a_failing_explanations_file_does_not_stop_the_others(cli, repo, place):
    repo.add_claims("another-book", mode="grounded").write_bytes(b"\xff\xfe")
    place(claims_text("deep"), explanations_text("deep", frontmatter="text: x\n"))

    result = cli("check")

    assert result.code == 1
    assert "another-book.md: エラー" in result.out
    assert f"{LABEL}: エラー" in result.out


def test_yaml_example_under_a_subheading_is_not_an_attribute_block(cli, repo, place):
    repo.add_catalog("synthetic-book")
    example = "\n```yaml\ncontent: 自分で書いた例\n```\n"
    place(claims_text("deep"), explanations_text("deep") + example)

    result = cli("check")

    assert f"{LABEL}: 解説 1 件、所見 0 件" in result.out
    assert "エラー: 記録に本文系のキー" not in result.out


def test_unreadable_claims_file_is_named_as_the_cause(cli, repo, place):
    repo.add_catalog("synthetic-book")
    place(claims_text("deep"), explanations_text("deep"))
    (repo.root / "claims" / "books" / "synthetic-book.md").write_bytes(b"\xff\xfe")

    result = cli("check")

    assert result.code == 1
    assert f"{LABEL}: エラー: 主張ファイル synthetic-book.md を読めない" in result.out


def test_body_key_in_a_block_before_the_first_heading_is_an_error(cli, repo, place):
    place(claims_text("deep"), explanations_text("deep").replace(
        "---\n\n## ", "---\n\n```yaml\ncontent: SECRET-VALUE\n```\n\n## ", 1))

    result = cli("check")

    assert result.code == 1
    assert f"{LABEL}: エラー: 記録に本文系のキー content がある" in result.out
    assert "SECRET-VALUE" not in result.out
