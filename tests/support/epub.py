"""合成テキストから EPUB を組み立てる。

著作物をテストに入れずに、本物の原典と同じ形式で確かめるために使う。
同じ引数からは、いつも同じバイト列の EPUB ができる（ZIP の日時を固定する）。
"""
from __future__ import annotations

import zipfile
from collections.abc import Sequence
from dataclasses import dataclass, field
from html import escape
from pathlib import Path

FIXED_DATE = (1980, 1, 1, 0, 0, 0)


@dataclass
class Section:
    """EPUB の1つの XHTML 文書。読む順番（spine）の1項目になる。

    - title：EPUB の目次（nav と NCX）に載る名前
    - paragraphs：本文の段落。HTML のエスケープをしてから <p> に入れる
    - heading：本文の見出し。省くと title と同じになる。None 以外の空文字列なら見出しを置かない
    - body_html：本文をそのまま書くときの XHTML。指定すると heading と paragraphs は使わない
    - in_nav：False なら、EPUB の目次に載せない
    """

    title: str
    paragraphs: list[str] = field(default_factory=list)
    heading: str | None = None
    body_html: str | None = None
    in_nav: bool = True

    def body(self) -> str:
        if self.body_html is not None:
            return self.body_html
        heading = self.title if self.heading is None else self.heading
        parts = [f"<h1>{escape(heading)}</h1>"] if heading else []
        parts += [f"<p>{escape(p)}</p>" for p in self.paragraphs]
        return "\n".join(parts)


def build_epub(
    path: Path,
    sections: list[Section],
    *,
    title: str = "Synthetic Book",
    lang: str = "en",
    authors: Sequence[str] = (),
    publisher: str | None = None,
    date: str | None = None,
    identifiers: Sequence[str] = (),
    extra_files: dict[str, bytes] | None = None,
) -> Path:
    """sections を読む順番に並べた EPUB 3 を path に書く。EPUB 2 の NCX も添える。

    identifiers は、組み立てる EPUB が必ず持つ UUID のほかに足す識別子である。
    extra_files は、画像のように manifest に載せないファイルを、ZIP の中の名前で足す。
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    elements = [("identifier", value) for value in identifiers]
    elements += [("creator", author) for author in authors]
    elements += [("publisher", publisher)] if publisher is not None else []
    elements += [("date", date)] if date is not None else []
    extra_metadata = "".join(f"\n    <dc:{tag}>{escape(value)}</dc:{tag}>" for tag, value in elements)
    names = [f"section-{i:03d}.xhtml" for i in range(1, len(sections) + 1)]
    with zipfile.ZipFile(path, "w") as zf:
        _add(zf, "mimetype", "application/epub+zip", compress=False)
        _add(zf, "META-INF/container.xml", _CONTAINER)
        _add(zf, "OEBPS/content.opf", _opf(title, lang, names, extra_metadata))
        _add(zf, "OEBPS/nav.xhtml", _nav(title, lang, sections, names))
        _add(zf, "OEBPS/toc.ncx", _ncx(title, sections, names))
        for section, name in zip(sections, names):
            _add(zf, f"OEBPS/{name}", _xhtml(section.title, lang, section.body()))
        for name, data in (extra_files or {}).items():
            _add(zf, name, data)
    return path


def _add(zf: zipfile.ZipFile, name: str, data: str | bytes, *, compress: bool = True) -> None:
    info = zipfile.ZipInfo(name, date_time=FIXED_DATE)
    info.compress_type = zipfile.ZIP_DEFLATED if compress else zipfile.ZIP_STORED
    zf.writestr(info, data.encode("utf-8") if isinstance(data, str) else data)


_CONTAINER = """<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>
  </rootfiles>
</container>
"""


def _opf(title: str, lang: str, names: list[str], extra_metadata: str) -> str:
    items = "\n".join(
        f'    <item id="s{i}" href="{n}" media-type="application/xhtml+xml"/>'
        for i, n in enumerate(names, 1)
    )
    refs = "\n".join(f'    <itemref idref="s{i}"/>' for i in range(1, len(names) + 1))
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="bookid">urn:uuid:00000000-0000-4000-8000-000000000000</dc:identifier>
    <dc:title>{escape(title)}</dc:title>
    <dc:language>{lang}</dc:language>{extra_metadata}
    <meta property="dcterms:modified">2026-01-01T00:00:00Z</meta>
  </metadata>
  <manifest>
    <item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
    <item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>
{items}
  </manifest>
  <spine toc="ncx">
{refs}
  </spine>
</package>
"""


def _nav(title: str, lang: str, sections: list[Section], names: list[str]) -> str:
    links = "\n".join(
        f'      <li><a href="{n}">{escape(s.title)}</a></li>'
        for s, n in zip(sections, names)
        if s.in_nav
    )
    body = f"""<nav epub:type="toc" id="toc">
    <h1>{escape(title)}</h1>
    <ol>
{links}
    </ol>
  </nav>"""
    return _xhtml(title, lang, body)


def _ncx(title: str, sections: list[Section], names: list[str]) -> str:
    points = "\n".join(
        f"""    <navPoint id="p{i}" playOrder="{i}">
      <navLabel><text>{escape(s.title)}</text></navLabel>
      <content src="{n}"/>
    </navPoint>"""
        for i, (s, n) in enumerate(((s, n) for s, n in zip(sections, names) if s.in_nav), 1)
    )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
  <head><meta name="dtb:uid" content="urn:uuid:00000000-0000-4000-8000-000000000000"/></head>
  <docTitle><text>{escape(title)}</text></docTitle>
  <navMap>
{points}
  </navMap>
</ncx>
"""


def _xhtml(title: str, lang: str, body: str) -> str:
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="{lang}" xml:lang="{lang}">
<head><title>{escape(title)}</title></head>
<body>
{body}
</body>
</html>
"""
