"""テキスト化：作業場所に出る原典の全文テキストとメタデータ。"""
from __future__ import annotations

import hashlib

import pytest

from support.epub import Section
from support.outputs import Workspace


@pytest.fixture
def workspace(exocortex_tmp):
    return Workspace(exocortex_tmp)


@pytest.fixture
def extract(cli, repo, claude_on_path):
    repo.add_catalog("synthetic-book")
    return lambda: cli("extract", "--mode", "grounded", "synthetic-book")


def test_full_text_follows_the_reading_order(corpus, extract, workspace):
    corpus.add_epub("synthetic-book", [
        Section("Chapter 1", ["First chapter body."]),
        Section("Chapter 2", ["二章の本文。"]),
    ])

    result = extract()

    assert result.code == 0, result.err
    text = workspace.text()
    assert text.index("First chapter body.") < text.index("二章の本文。")


def test_metadata_tells_which_source_and_which_route(corpus, extract, workspace):
    source = corpus.add_epub("synthetic-book")

    result = extract()

    assert result.code == 0, result.err
    text_bytes = workspace.text_file.read_bytes()
    assert workspace.metadata() == {
        "source": "corpus:books/synthetic-book.epub",
        "extraction_method": "ebooklib",
        "fallback_reason": None,
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "text_sha256": hashlib.sha256(text_bytes).hexdigest(),
        "chars": len(text_bytes.decode("utf-8")),
        "images_dropped": 0,
        "invisible_removed": 0,
    }


def test_images_are_counted_as_dropped(corpus, extract, workspace):
    corpus.add_epub("synthetic-book", extra_files={
        "OEBPS/images/a.png": b"png", "OEBPS/images/b.JPG": b"jpg", "OEBPS/style.css": b"p{}",
    })

    result = extract()

    assert result.code == 0, result.err
    assert workspace.metadata()["images_dropped"] == 2


def test_blocks_become_lines_and_table_cells_stay_on_one_line(corpus, extract, workspace):
    corpus.add_epub("synthetic-book", [Section("Chapter 1", body_html=(
        "<h2>Heading</h2><div>After <em>in</em>line heading.</div>"
        "<table><tr><th>name</th><th>value</th></tr><tr><td>limit</td><td>10</td></tr></table>"
        "<script>var hidden = 1;</script><style>p { color: red }</style>"
    ))])

    result = extract()

    assert result.code == 0, result.err
    lines = workspace.text().splitlines()
    for expected in ["Heading", "After inline heading.", "name\tvalue", "limit\t10"]:
        assert expected in lines
    assert "hidden" not in workspace.text()
    assert "color" not in workspace.text()


def test_body_text_is_not_printed(corpus, extract):
    corpus.add_epub("synthetic-book", [Section("Chapter 1", ["Do not log this sentence."])])

    result = extract()

    assert "Do not log" not in result.out + result.err


def test_broken_epub_stops_with_error(corpus, extract, workspace):
    corpus.add("synthetic-book", "epub", b"not a zip file")

    result = extract()

    assert result.code != 0
    assert "EPUB" in result.err
    assert not workspace.text_file.exists()
