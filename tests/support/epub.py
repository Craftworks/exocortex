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
    - depth：EPUB の目次での深さ。0 が最上位で、直前の項目より1つ深い項目は、その子になる
    """

    title: str
    paragraphs: list[str] = field(default_factory=list)
    heading: str | None = None
    body_html: str | None = None
    in_nav: bool = True
    depth: int = 0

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
    metadata_xml: str = "",
    extra_files: dict[str, bytes] | None = None,
) -> Path:
    """sections を読む順番に並べた EPUB 3 を path に書く。EPUB 2 の NCX も添える。

    identifiers は、組み立てる EPUB が必ず持つ UUID のほかに足す識別子である。
    metadata_xml は、メタデータ（metadata 要素）の中にそのまま足す XML である。
    extra_files は、画像のように manifest に載せないファイルを、ZIP の中の名前で足す。
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    elements = [("identifier", value) for value in identifiers]
    elements += [("creator", author) for author in authors]
    elements += [("publisher", publisher)] if publisher is not None else []
    elements += [("date", date)] if date is not None else []
    extra_metadata = "".join(f"\n    <dc:{tag}>{escape(value)}</dc:{tag}>" for tag, value in elements)
    extra_metadata += f"\n    {metadata_xml}" if metadata_xml else ""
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


@dataclass
class _Node:
    section: Section
    name: str
    children: list[_Node] = field(default_factory=list)


def _nav_tree(sections: list[Section], names: list[str]) -> list[_Node]:
    """目次に載る項目を、depth に従って入れ子にする。深さが飛んだときは、1つ下に置く。"""
    roots: list[_Node] = []
    stack: list[_Node] = []
    for section, name in zip(sections, names):
        if not section.in_nav:
            continue
        node = _Node(section, name)
        del stack[min(section.depth, len(stack)):]
        (stack[-1].children if stack else roots).append(node)
        stack.append(node)
    return roots


def _nav(title: str, lang: str, sections: list[Section], names: list[str]) -> str:
    def items(nodes: list[_Node], indent: str) -> str:
        out = []
        for node in nodes:
            link = f'<a href="{node.name}">{escape(node.section.title)}</a>'
            if node.children:
                out.append(f"{indent}<li>{link}\n{indent}  <ol>\n"
                           f"{items(node.children, indent + '    ')}\n{indent}  </ol>\n{indent}</li>")
            else:
                out.append(f"{indent}<li>{link}</li>")
        return "\n".join(out)

    body = f"""<nav epub:type="toc" id="toc">
    <h1>{escape(title)}</h1>
    <ol>
{items(_nav_tree(sections, names), "      ")}
    </ol>
  </nav>"""
    return _xhtml(title, lang, body)


def _ncx(title: str, sections: list[Section], names: list[str]) -> str:
    order = 0

    def points(nodes: list[_Node]) -> str:
        nonlocal order
        out = []
        for node in nodes:
            order += 1
            number = order
            children = points(node.children)
            out.append(
                f'''<navPoint id="p{number}" playOrder="{number}">
      <navLabel><text>{escape(node.section.title)}</text></navLabel>
      <content src="{node.name}"/>{children}
    </navPoint>''')
        return "\n".join(out)

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
  <head><meta name="dtb:uid" content="urn:uuid:00000000-0000-4000-8000-000000000000"/></head>
  <docTitle><text>{escape(title)}</text></docTitle>
  <navMap>
{points(_nav_tree(sections, names))}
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
