#!/usr/bin/env python3
"""Finish pandoc's DOCX output in place: the two things a reference doc can't set.

1. Bullet indent. Pandoc writes its own list definitions (numbering.xml) with
   a 0.5in indent per level, ignoring the reference doc. That wastes a line
   on many bullets; pull it in to match the PDF.
2. Document properties. Pandoc fills title/author from metadata, but setting
   that metadata also prints a title block in the body. ATS and file
   browsers show these properties, so set them here instead.

Usage: docx-post.py FILE.docx TITLE AUTHOR
"""
import io
import re
import sys
import zipfile
from xml.sax.saxutils import escape

INDENT, HANGING = 270, 200  # twips; level n gets INDENT * (n + 1)


def fix_numbering(xml):
    def lvl(m):
        n = int(m.group(1))
        return re.sub(r'<w:ind w:left="\d+" w:hanging="\d+"\s*/>',
                      f'<w:ind w:left="{INDENT * (n + 1)}" w:hanging="{HANGING}"/>',
                      m.group(0))
    return re.sub(r'<w:lvl w:ilvl="(\d+)".*?</w:lvl>', lvl, xml, flags=re.S)


def fix_core(xml, title, author):
    xml = re.sub(r"<dc:title>.*?</dc:title>|<dc:title\s*/>",
                 f"<dc:title>{escape(title)}</dc:title>", xml, flags=re.S)
    if "<dc:creator" in xml:
        xml = re.sub(r"<dc:creator>.*?</dc:creator>|<dc:creator\s*/>",
                     f"<dc:creator>{escape(author)}</dc:creator>", xml, flags=re.S)
    else:
        xml = xml.replace("</dc:title>", f"</dc:title><dc:creator>{escape(author)}</dc:creator>")
    return xml


def main(path, title, author):
    src = zipfile.ZipFile(io.BytesIO(open(path, "rb").read()))
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as dst:
        for item in src.infolist():
            data = src.read(item)
            if item.filename == "word/numbering.xml":
                data = fix_numbering(data.decode()).encode()
            elif item.filename == "docProps/core.xml":
                data = fix_core(data.decode(), title, author).encode()
            dst.writestr(item, data)


if __name__ == "__main__":
    main(*sys.argv[1:4])
