"""主張ファイルと citations の本文系キーの検査。継ぎ目は `exocortex check` の終了コードと出力だけ。

検査は原典を要さないので、どのテストも corpus を用意しない。
"""
from __future__ import annotations

import pytest

CLAIMS = "repo:claims/books/synthetic-book.md"
CITATIONS = "repo:citations/books/synthetic-book.md"


def claims_text(*, mode: str = "grounded", frontmatter: str = "", block: str = "") -> str:
    return (
        f"---\nid: synthetic-book\nmode: {mode}\n{frontmatter}---\n"
        f"\n## synthetic-book#deep\n\n```yaml\nid: synthetic-book#deep\nlines: [1, 2]\n{block}```\n\n"
        "合成の主張。\n"
    )


def citations_text(frontmatter: str = "") -> str:
    return (
        f"---\nid: synthetic-book\n{frontmatter}---\n\n# synthetic-book\n\n"
        "| 主張 ID | 章 | 節 |\n|---|---|---|\n| synthetic-book#deep | 1 | — |\n"
    )


@pytest.fixture
def place(repo):
    repo.add_catalog("synthetic-book")

    def call(claims: str, citations: str | None = None, name: str = "synthetic-book"):
        for folder, text in (("claims", claims), ("citations", citations)):
            if text is not None:
                path = repo.root / folder / "books" / f"{name}.md"
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")

    return call


def test_clean_files_keep_the_output(cli, place):
    place(claims_text(), citations_text())

    result = cli("check")

    assert result.code == 0, result.out + result.err
    assert "エラー" not in result.out
    assert "synthetic-book.md: 接地検証を省略" in result.out


@pytest.mark.parametrize("where", ["frontmatter", "block"])
@pytest.mark.parametrize("key", ["text", "quote", "Text"])
def test_body_key_in_claims_is_an_error_without_its_value(cli, place, where, key):
    line = f"{key}: SECRET-VALUE\n"
    place(claims_text(**{where: line}), citations_text())

    result = cli("check")

    assert result.code == 1
    assert f"{CLAIMS}: エラー: 記録に本文系のキー {key} がある" in result.out
    assert "SECRET-VALUE" not in result.out + result.err


def test_body_key_in_a_later_block_is_an_error(cli, place):
    second = "\n## synthetic-book#more\n\n```yaml\nid: synthetic-book#more\nexcerpt: x\n```\n\n主張。\n"
    place(claims_text() + second, citations_text())

    result = cli("check")

    assert result.code == 1
    assert f"{CLAIMS}: エラー: 記録に本文系のキー excerpt がある" in result.out


@pytest.mark.parametrize("key", ["content", "Quote"])
def test_body_key_in_citations_is_an_error_without_its_value(cli, place, key):
    place(claims_text(), citations_text(f"{key}: SECRET-VALUE\n"))

    result = cli("check")

    assert result.code == 1
    assert f"{CITATIONS}: エラー: 記録に本文系のキー {key} がある" in result.out
    assert f"{CLAIMS}: エラー" not in result.out
    assert "SECRET-VALUE" not in result.out + result.err


def test_citations_without_a_claims_file_are_not_inspected(cli, repo, place):
    place(claims_text(), None)
    path = repo.root / "citations" / "books"
    path.mkdir(parents=True)
    (path / "orphan.md").write_text(citations_text("text: x\n"), encoding="utf-8")

    result = cli("check")

    assert result.code == 0, result.out + result.err


def test_the_other_files_are_still_checked(cli, repo, place):
    place(claims_text(frontmatter="text: x\n"), citations_text())
    repo.add_catalog("another-book")
    place(claims_text().replace("synthetic-book", "another-book"), None, name="another-book")
    (repo.root / "claims" / "books" / "another-book.md").write_bytes(b"\xff\xfe")

    result = cli("check")

    assert result.code == 1
    assert f"{CLAIMS}: エラー: 記録に本文系のキー text がある" in result.out
    assert "another-book.md: エラー: ファイルを読めない" in result.out
    assert "synthetic-book.md: 接地検証を省略" in result.out  # 本文系のキーがあっても照合は続く


def test_research_claims_and_their_citations_are_not_inspected(cli, place):
    place(claims_text(mode="research", frontmatter="text: x\n", block="quote: y\n"),
          citations_text("content: z\n"))

    result = cli("check")

    assert result.code == 0, result.out + result.err
    assert "エラー" not in result.out


def test_claims_without_a_mode_are_still_inspected(cli, place):
    place(claims_text().replace("mode: grounded\n", "").replace("synthetic-book#deep\nlines", "synthetic-book#deep\ntext: x\nlines"),
          citations_text())

    result = cli("check")

    assert result.code == 1
    assert f"{CLAIMS}: エラー: 記録に本文系のキー text がある" in result.out
    assert "mode が、grounded でも research でもない" in result.out


def test_unreadable_citations_are_reported(cli, repo, place):
    place(claims_text(), citations_text())
    (repo.root / "citations" / "books" / "synthetic-book.md").write_bytes(b"\xff\xfe")

    result = cli("check")

    assert result.code == 1
    assert f"{CLAIMS}: エラー: ファイルを読めない" in result.out
