"""テストの土台そのものの確認。以降のチケットのテストが、この土台を前提にする。"""
from __future__ import annotations

from bs4 import BeautifulSoup
from ebooklib import epub

from support.epub import Section, build_epub
from support.fake_model import FakeModel


def _body_text(book: epub.EpubBook, idref: str) -> str:
    item = book.get_item_with_id(idref)
    assert item is not None
    body = BeautifulSoup(item.get_content(), "lxml").body
    assert body is not None
    return body.get_text("\n", strip=True)


def test_synthetic_epub_is_readable_in_spine_order(tmp_path):
    path = build_epub(
        tmp_path / "book.epub",
        [
            Section("Preface", ["Why this synthetic book exists."]),
            Section("Chapter 1 Alpha", ["Alpha keeps the 'quoted' word & ampersand."]),
            Section("Chapter 2 Beta", ["第2章の本文は日本語でもよい。"]),
            Section("Index", ["alpha, 1"], in_nav=False),
        ],
    )

    book = epub.read_epub(str(path))
    documents = [_body_text(book, idref) for idref, _ in book.spine]
    nav_titles = [link.title for link in book.toc]

    assert len(documents) == 4
    assert documents == [
        "Preface\nWhy this synthetic book exists.",
        "Chapter 1 Alpha\nAlpha keeps the 'quoted' word & ampersand.",
        "Chapter 2 Beta\n第2章の本文は日本語でもよい。",
        "Index\nalpha, 1",
    ]
    assert nav_titles == ["Preface", "Chapter 1 Alpha", "Chapter 2 Beta"]


def test_same_sections_build_byte_identical_epub(tmp_path):
    sections = [Section("Chapter 1 Alpha", ["Same text."])]

    first = build_epub(tmp_path / "a.epub", sections).read_bytes()
    second = build_epub(tmp_path / "b.epub", sections).read_bytes()

    assert first == second


def test_fake_model_returns_fixed_reply_and_records_calls():
    model = FakeModel(reply='[{"slug": "alpha"}]')

    reply = model.ask("chapter body", model_id="claude-sonnet-5-5", schema={})

    assert reply == '[{"slug": "alpha"}]'
    assert [(c.prompt, c.model_id) for c in model.calls] == [("chapter body", "claude-sonnet-5-5")]


def test_fake_model_can_reply_per_prompt():
    model = FakeModel(reply=lambda prompt, model_id: f"{model_id}:{prompt.upper()}")

    assert model.ask("beta", model_id="m", schema={}) == "m:BETA"
