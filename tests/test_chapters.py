"""spec のテスト1「章の照合」とテスト8「前付けと後付け」。目次に沿った章の切り分け。"""
from __future__ import annotations

import pytest
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

from support.epub import Section
from support.fake_model import FakeModel
from support.outputs import Workdir


def prose(marker: str) -> list[str]:
    """章や前付けの本文にする段落。どこの本文かは marker で見分ける。"""
    return [f"{marker} sentence {i}. " + "Filler words make a paragraph long. " * 5
            for i in range(3)]


def chapter_texts(workdir) -> dict[str, str]:
    """メタデータの章ごとに、その行範囲の全文テキストを返す。"""
    return slice_chapters(workdir.metadata(), workdir.text().split("\n"))


def slice_chapters(metadata: dict, lines: list[str]) -> dict[str, str]:
    """章の行範囲（1から数え、両端を含む）で、全文テキストの行を切り出す。"""
    return {
        c["chapter"]: "\n".join(lines[c["lines"][0] - 1:c["lines"][1]])
        for c in metadata["chapters"]
    }


# 本文の見出しの書き方。1つの書籍の中では、同じ書き方にそろっている。
HEADING_STYLES = {
    "word-then-title": ["Chapter {n}", "{title}"],
    "word-and-title": ["Chapter {n}: {title}"],
    "number-then-title": ["{n}", "{title}"],
    "number-and-title": ["{n}. {title}"],
    "title-only": ["{title}"],
    "title-wrapped": ["Chapter {n}", "{first}", "{rest}"],
    "word-only": ["Chapter {n}"],
}


@pytest.mark.parametrize("style", HEADING_STYLES.values(), ids=HEADING_STYLES.keys())
def test_chapters_follow_the_catalog_toc(repo, corpus, extract, workdir, style):
    repo.add_catalog("synthetic-book", toc=[
        "- 1 Getting Started", "  - A Section", "- 2. Isn't It Further", "- Chapter 3: The End",
    ])
    titles = ["GETTING STARTED", "Isn’t It Further", "The  End"]  # 字形と空白の違いは無視する
    headings = [
        [line.format(n=n, title=title, first=title.split()[0], rest=" ".join(title.split()[1:]))
         for line in style]
        for n, title in enumerate(titles, 1)
    ]
    corpus.add_epub("synthetic-book", [
        Section(f"part {n}", body_html="".join(f"<p>{line}</p>" for line in [*heading, f"body{n}"]))
        for n, heading in enumerate(headings, 1)
    ])

    result = extract()

    assert result.code == 0, result.err
    assert chapter_texts(workdir) == {
        str(n): "\n".join([*heading, f"body{n}"]) for n, heading in enumerate(headings, 1)
    }
    assert workdir.metadata()["unread_chapters"] == []


TOC_WITH_MATTER = [
    "- Preface", "- 1 Getting Started", "- 2 Going Further", "- Index", "- Summary of Rules",
]
# 目次ページ。番号と見出しを1行に並べる、本文とは違う書き方にする。
CONTENTS = Section("Contents", body_html="".join(f"<p>{line}</p>" for line in [
    "Preface", "1 Getting Started", "1.1 First steps", "2 Going Further", "2.1 Next steps",
    "Index", "Summary of Rules",
]))


def chapter(number: int, title: str, paragraphs: list[str]) -> Section:
    body = f"<p>Chapter {number}</p><h1>{title}</h1>" + "".join(f"<p>{p}</p>" for p in paragraphs)
    return Section(title, body_html=body)


def test_front_and_back_matter_stay_out_of_every_chapter(repo, corpus, extract, workdir):
    repo.add_catalog("synthetic-book", toc=TOC_WITH_MATTER)
    corpus.add_epub("synthetic-book", [
        CONTENTS,
        Section("Preface", prose("preface")),
        chapter(1, "Getting Started", prose("one")),
        chapter(2, "Going Further", prose("two")),
        Section("Index", prose("index")),
        Section("Summary of Rules", prose("summary")),
    ])

    result = extract()

    assert result.code == 0, result.err
    texts = chapter_texts(workdir)
    assert list(texts) == ["1", "2"]
    assert texts["1"].split("\n") == ["Chapter 1", "Getting Started", *prose("one")]
    # 最後の章は、後付けの手前で終わる。
    assert texts["2"].split("\n") == ["Chapter 2", "Going Further", *prose("two")]


def paragraphs(lines: list[str]) -> str:
    return "".join(f"<p>{line}</p>" for line in lines)


# 索引の項目。語の後にページ番号が続き、見出し文字の行や、ページ番号のない親の語が間に入る。
INDEX_ENTRIES = [
    "A", "abstraction, 12", "accuracy", "ensuring, 30–31", "single source, 31",
    "adapters, 45, 47–48", "B", "boundaries, 7", "bounded context, 101–104", "builds, 88",
]
INDEX_ENTRIES_JA = [
    "あ", "アジャイル 12", "依存 30-31", "か", "境界 7、45", "結合……88", "テスト 101",
]


def book_ending_with(repo, corpus, last_chapter: list[str], index: list[str] | None = None):
    """目次に索引のない2章の本を作る。index を渡すと、最後の章の後ろに置く。"""
    repo.add_catalog("synthetic-book", toc=["- 1 Getting Started", "- 2 Going Further"])
    corpus.add_epub("synthetic-book", [
        chapter(1, "Getting Started", prose("one")),
        chapter(2, "Going Further", last_chapter),
        *([Section("index", body_html=paragraphs(index))] if index else []),
    ])


@pytest.mark.parametrize("index", [
    ["Index", *INDEX_ENTRIES], ["INDEX", *INDEX_ENTRIES], ["索引", *INDEX_ENTRIES_JA],
])
def test_index_missing_from_the_toc_stays_out_of_the_last_chapter(repo, corpus, extract,
                                                                  workdir, index):
    book_ending_with(repo, corpus, prose("two"), index)

    result = extract()

    assert result.code == 0, result.err
    assert chapter_texts(workdir)["2"].split("\n") == ["Chapter 2", "Going Further", *prose("two")]


@pytest.mark.parametrize("body", [
    pytest.param(["Index", *prose("two"), "Index", "Chapter 3, 12", *prose("more")],
                 id="section-heading-before-the-index"),
    # 番号で終わる行や1文字の行が続いても、語とページ番号の形でなければ索引ではない。
    pytest.param([*prose("two"), "Index", "Id Operation Rows", "0 SELECT STATEMENT 1",
                  "1 TABLE ACCESS BY INDEX ROWID 1", "2 INDEX UNIQUE SCAN 1", "3", "•",
                  "The plan reads 3 blocks."], id="table-after-the-word"),
    pytest.param([*prose("two"), "Index", "Step 1", "Step 2", "Step 3", "Done."],
                 id="numbered-steps-after-the-word"),
])
def test_index_line_in_the_last_chapter_body_does_not_cut_it(repo, corpus, extract, workdir,
                                                             body):
    book_ending_with(repo, corpus, body, ["Index", *INDEX_ENTRIES])

    result = extract()

    assert result.code == 0, result.err
    assert chapter_texts(workdir)["2"].split("\n") == ["Chapter 2", "Going Further", *body]


ENTRY = "term, 12"
PARENT = "parent term"  # ページ番号のない親の語


@pytest.mark.parametrize("following, is_index", [
    # 見出しの後ろの20行のうち、6割が索引の項目か見出し文字の行なら索引とみなす。
    ([*[PARENT] * 8, *[ENTRY] * 12], True),
    ([*[PARENT] * 9, *[ENTRY] * 11], False),
    # 21行目より後ろは見ない。
    ([*[PARENT] * 9, *[ENTRY] * 11, *[ENTRY] * 30], False),
    ([*[PARENT] * 7, "A", *[ENTRY] * 12], True),
    # 見出し文字の行が多くても、索引の項目が3つより少なければ索引とみなさない。
    (["A", ENTRY, "B", ENTRY, "C"], False),
    (["A", ENTRY, "B", ENTRY, "C", ENTRY], True),
])
def test_index_needs_enough_entries_after_its_heading(repo, corpus, extract, workdir, following,
                                                      is_index):
    book_ending_with(repo, corpus, [*prose("two"), "Index", *following])

    result = extract()

    assert result.code == 0, result.err
    text = chapter_texts(workdir)["2"].split("\n")
    rest = [] if is_index else ["Index", *following]
    assert text == ["Chapter 2", "Going Further", *prose("two"), *rest]


def test_back_matter_in_the_toc_after_the_last_chapter_leaves_its_range_as_is(
    repo, corpus, extract, workdir
):
    repo.add_catalog("synthetic-book", toc=["- 1 Getting Started", "- Bibliography"])
    # 目次に区切りの項目があるときは、その手前までが章で、章の中の索引らしい行は探さない。
    body = [*prose("one"), "Index", *INDEX_ENTRIES]
    corpus.add_epub("synthetic-book", [
        chapter(1, "Getting Started", body),
        Section("Bibliography", body_html=paragraphs(["Bibliography", *prose("books")])),
    ])

    result = extract()

    assert result.code == 0, result.err
    assert chapter_texts(workdir)["1"].split("\n") == ["Chapter 1", "Getting Started", *body]


def test_part_headings_and_unnumbered_chapters_bound_chapters(repo, corpus, extract, workdir):
    repo.add_catalog("synthetic-book", toc=[
        "- Part I. Basics", "  - 1 Getting Started", "    - Index",
        "- Part II. More", "  - 2 Going Further", "- Appendix A: Tables",
    ])
    corpus.add_epub("synthetic-book", [
        Section("Part I. Basics", prose("part1")),
        # 章の下の節は、目次の区切りと同じ見出しでも、章を区切らない。
        chapter(1, "Getting Started", ["Index", *prose("one")]),
        Section("Part II. More", prose("part2")),
        chapter(2, "Going Further", prose("two")),
        Section("Appendix A: Tables", prose("appendix")),
    ])

    result = extract()

    assert result.code == 0, result.err
    texts = chapter_texts(workdir)
    assert "one sentence 2" in texts["1"]
    assert "part2" not in texts["1"]
    assert "appendix" not in texts["2"]


@pytest.mark.parametrize("heading", [
    ["Appendix A", "Tables"], ["Appendix A. Tables"], ["APPENDIX A — Tables"],
])
def test_back_matter_heading_punctuated_differently_still_bounds(repo, corpus, extract, workdir,
                                                                 heading):
    repo.add_catalog("synthetic-book", toc=["- 1 Getting Started", "- Appendix A: Tables"])
    corpus.add_epub("synthetic-book", [
        chapter(1, "Getting Started", prose("one")),
        Section("appendix", body_html="".join(f"<p>{p}</p>" for p in
                                              [*heading, *prose("appendix")])),
    ])

    result = extract()

    assert result.code == 0, result.err
    assert "appendix" not in chapter_texts(workdir)["1"].lower()


def test_section_named_like_back_matter_does_not_cut_the_chapter(repo, corpus, extract, workdir):
    repo.add_catalog("synthetic-book", toc=["- 1 Getting Started", "- 2 Going Further",
                                            "- Summary"])
    corpus.add_epub("synthetic-book", [
        chapter(1, "Getting Started", prose("one")),
        # 章の中の節 Summary の後に、後付けの Summary より長い本文が続く。
        chapter(2, "Going Further", ["Summary", *prose("two"), *prose("more")]),
        Section("Summary", ["back matter."]),
    ])

    result = extract()

    assert result.code == 0, result.err
    text = chapter_texts(workdir)["2"]
    assert "more sentence 2" in text
    assert "back matter" not in text


def test_unnumbered_items_listed_in_the_catalog_are_read_as_chapters(repo, corpus, extract,
                                                                     workdir):
    repo.add_catalog("synthetic-book", extra_chapters='["Conclusion", "Appendix A: Tables"]', toc=[
        "- Preface", "- 1 Getting Started", "- Conclusion", "- Appendix A: Tables",
        "- Appendix B: Answers", "- Index",
    ])
    corpus.add_epub("synthetic-book", [
        Section("Preface", prose("preface")),
        # 章の中の節 Conclusion は、読むと指定した項目の Conclusion の始まりではない。
        chapter(1, "Getting Started", ["Conclusion", *prose("one"), *prose("more")]),
        Section("Conclusion", prose("closing")),
        Section("Appendix A: Tables", prose("tables")),
        Section("Appendix B: Answers", prose("answers")),
        Section("Index", prose("index")),
    ])

    result = extract()

    assert result.code == 0, result.err
    texts = chapter_texts(workdir)
    assert list(texts) == ["1", "Conclusion", "Appendix A: Tables"]
    assert "more sentence 2" in texts["1"]
    assert texts["Conclusion"].split("\n") == ["Conclusion", *prose("closing")]
    assert texts["Appendix A: Tables"].split("\n") == ["Appendix A: Tables", *prose("tables")]


def test_listed_item_not_found_in_the_body_is_unread(repo, corpus, extract, workdir):
    repo.add_catalog("synthetic-book", extra_chapters='["Epilogue"]',
                     toc=["- 1 Getting Started", "- Epilogue"])
    corpus.add_epub("synthetic-book", [chapter(1, "Getting Started", prose("one"))])

    result = extract()

    assert result.code == 0, result.err
    assert workdir.metadata()["unread_chapters"] == ["Epilogue"]


@pytest.mark.parametrize("value", [
    '["Epilog"]',  # 目次にない
    '["A Section"]',  # 章の下の節
    '["Part I"]',  # 章を束ねる部
    '["1 Getting Started"]',  # 番号のある章
    "Epilogue",  # 一覧ではない
    "",  # 値が次の行に続く書き方は読まない
])
def test_wrong_extra_chapters_stop_with_error(repo, corpus, extract, workdir, value):
    repo.add_catalog("synthetic-book", extra_chapters=value, toc=[
        "- Part I", "  - 1 Getting Started", "    - A Section", "- Epilogue",
    ])
    corpus.add_epub("synthetic-book")

    result = extract()

    assert result.code != 0
    assert "extra_chapters" in result.err
    assert not workdir.text_file.exists()


def test_heading_missing_from_the_toc_is_not_a_chapter(repo, corpus, extract, workdir):
    repo.add_catalog("synthetic-book", toc=["- 1 Getting Started", "- 2 Going Further"])
    corpus.add_epub("synthetic-book", [
        chapter(1, "Getting Started", prose("one")),
        chapter(7, "Bonus Material", prose("bonus")),
        chapter(2, "Going Further", prose("two")),
    ])

    result = extract()

    assert result.code == 0, result.err
    texts = chapter_texts(workdir)
    assert list(texts) == ["1", "2"]
    assert "bonus" in texts["1"]


def test_chapter_not_found_in_the_body_is_recorded_as_unread(repo, corpus, extract, workdir):
    repo.add_catalog("synthetic-book", toc=[
        "- Preface", "- 1 Getting Started", "- 2 Going Further", "- 3 Wrapping Up",
    ])
    corpus.add_epub("synthetic-book", [
        # 目次ページには、本文にない章の見出しも載っている。
        Section("Contents", body_html="<p>1 Getting Started</p><p>2 Going Further</p>"
                                      "<p>3 Wrapping Up</p>"),
        Section("Preface", prose("preface")),
        chapter(2, "Going Further", prose("two")),
        chapter(3, "Wrapping Up", prose("three")),
    ])

    result = extract()

    assert result.code == 0, result.err
    assert list(chapter_texts(workdir)) == ["2", "3"]
    assert workdir.metadata()["unread_chapters"] == ["1"]


def test_later_repeats_of_chapter_headings_are_not_chapter_starts(repo, corpus, extract, workdir):
    repo.add_catalog("synthetic-book", toc=["- 1 Getting Started", "- 2 Going Further", "- Notes"])
    corpus.add_epub("synthetic-book", [
        chapter(1, "Getting Started", prose("one")),
        chapter(2, "Going Further", prose("two")),
        Section("Notes", body_html="<h1>Notes</h1><p>Chapter 1</p><p>a note</p>"
                                   "<p>Chapter 2</p><p>another note</p>"),
    ])

    result = extract()

    assert result.code == 0, result.err
    texts = chapter_texts(workdir)
    assert "one sentence 0" in texts["1"]
    assert "two sentence 0" in texts["2"]
    assert "note" not in texts["2"]


def test_headings_without_numbers_and_in_japanese(repo, corpus, extract, workdir):
    repo.add_catalog("synthetic-book", toc=["- 第1章：はじめに", "- 第2章：複雑さ"])
    corpus.add_epub("synthetic-book", [
        Section("はじめに", ["最初の本文。"]), Section("複雑さ", ["次の本文。"]),
    ])

    result = extract()

    assert result.code == 0, result.err
    texts = chapter_texts(workdir)
    assert "最初の本文。" in texts["1"] and "次の本文。" in texts["2"]


def test_chapter_with_nothing_but_its_heading_is_unread(repo, corpus, extract, workdir):
    repo.add_catalog("synthetic-book", toc=["- 1 Getting Started", "- 2 Going Further"])
    corpus.add_epub("synthetic-book", [
        chapter(1, "Getting Started", prose("one")),
        chapter(2, "Going Further", []),
    ])

    result = extract()

    assert result.code == 0, result.err
    assert list(chapter_texts(workdir)) == ["1"]
    assert workdir.metadata()["unread_chapters"] == ["2"]


@pytest.mark.parametrize("sections", [
    pytest.param([chapter(1, "Getting Started", []), chapter(2, "Going Further", [])],
                 id="image-only-body"),
    pytest.param([Section("Other", prose("other"))], id="no-heading-matches"),
])
def test_book_with_no_readable_chapter_stops_before_the_model(repo, corpus, cli, claude_on_path,
                                                              workdir, sections):
    repo.add_catalog("synthetic-book", toc=["- 1 Getting Started", "- 2 Going Further"])
    corpus.add_epub("synthetic-book", sections)
    model = FakeModel()

    result = cli("extract", "--mode", "grounded", "synthetic-book", model=model)

    assert result.code != 0
    assert "読める章がない" in result.err
    assert model.calls == []
    assert workdir.metadata()["unread_chapters"] == ["1", "2"]


def test_catalog_without_a_toc_stops_with_error(repo, corpus, extract, workdir):
    repo.add_catalog("synthetic-book", toc=["- Preface"])
    corpus.add_epub("synthetic-book")

    result = extract()

    assert result.code != 0
    assert "目次" in result.err
    assert not workdir.text_file.exists()


PROPERTY = settings(
    max_examples=150, deadline=None,
    # 合成のリポジトリと作業場所は、例ごとに上書きするので、使い回してよい。
    suppress_health_check=[HealthCheck.function_scoped_fixture],
)

TITLES = ["Alpha", "Beta", "Gamma", "Index", "Notes", "Summary"]
# 見出しに紛らわしい行と、ふつうの行。
BODY_LINE = st.one_of(
    st.sampled_from(TITLES),
    st.builds("{}{}{}".format, st.sampled_from(["Chapter ", "第", ""]), st.integers(1, 5),
              st.sampled_from(["", " Alpha", ". Beta", "章", ".1 Gamma"])),
    st.sampled_from(["", "plain words", "二つ目の本文", "word word", "a\x0cb", "x" * 200]),
)


@pytest.fixture
def split_book(cli, repo, corpus, claude_on_path, exocortex_tmp):
    """目次と章立ての本文から抽出を呼び、章の行範囲と全文テキストの行を返す。"""
    workdir = Workdir(exocortex_tmp)

    def call(toc: list[str], sections: list[list[str]]):
        repo.add_catalog("synthetic-book", toc=toc)
        corpus.add_epub("synthetic-book", [
            Section(f"part {i}", body_html="".join(
                # XML に書けない制御文字は、参照にしても読めないので、除いて書く。
                f"<p>{line.replace(chr(12), ' ')}</p>" for line in lines
            ) or "<p></p>")
            for i, lines in enumerate(sections)
        ])
        workdir.metadata_file.unlink(missing_ok=True)
        result = cli("extract", "--mode", "grounded", "synthetic-book", model=FakeModel())
        metadata = workdir.metadata()
        assert (result.code == 0) == bool(metadata["chapters"]), result.err
        return metadata, workdir.text().split("\n")

    return call


@PROPERTY
@given(
    items=st.lists(st.tuples(st.booleans(), st.sampled_from(TITLES), st.booleans()),
                   max_size=6),
    sections=st.lists(st.lists(BODY_LINE, max_size=8), min_size=1, max_size=4),
)
def test_ranges_are_ordered_disjoint_and_inside_the_text(split_book, items, sections):
    toc, numbers = ["- 1 Alpha"], ["1"]
    for numbered, title, nested in items:
        indent = "  " if nested else ""
        if numbered:
            numbers.append(str(len(numbers) + 1))
            toc.append(f"{indent}- {numbers[-1]} {title}")
        else:
            toc.append(f"{indent}- {title}")

    metadata, lines = split_book(toc, [["body"], *sections])

    previous_end = 0
    for c in metadata["chapters"]:
        start, end = c["lines"]
        assert previous_end < start < end <= len(lines)
        previous_end = end
    read = [c["chapter"] for c in metadata["chapters"]]
    assert read == [n for n in numbers if n in read]
    # 章の下に置いた番号の項目は節なので、章として数えない。
    assert set(read).isdisjoint(metadata["unread_chapters"])
    assert set(read) | set(metadata["unread_chapters"]) <= set(numbers)


@PROPERTY
@given(
    chapters=st.lists(st.sampled_from(["present", "empty", "missing"]), min_size=1, max_size=5),
    style=st.sampled_from([HEADING_STYLES[name] for name in (
        "word-then-title", "word-and-title", "number-then-title", "number-and-title", "title-only",
    )]),
    contents=st.booleans(),
)
def test_front_and_back_matter_are_never_in_a_chapter(split_book, chapters, style, contents):
    titles = [f"Topic {chr(65 + i)}" for i in range(len(chapters))]
    toc = ["- Preface", *(f"- {n} {t}" for n, t in enumerate(titles, 1)), "- Index"]
    sections = []
    if contents:
        sections.append(["Preface", *(f"{n} {t}" for n, t in enumerate(titles, 1)), "Index"])
    sections.append(["Preface", *prose("front")])
    for n, (title, state) in enumerate(zip(titles, chapters), 1):
        if state != "missing":
            heading = [line.format(n=n, title=title) for line in style]
            sections.append([*heading, *(prose(f"body{n}") if state == "present" else [])])
    sections.append(["Index", *prose("back")])

    metadata, lines = split_book(toc, sections)

    for number, text in slice_chapters(metadata, lines).items():
        assert "front" not in text and "back" not in text
        assert f"body{number} sentence 0" in text
    assert [c["chapter"] for c in metadata["chapters"]] == [
        str(n) for n, state in enumerate(chapters, 1) if state == "present"
    ]
