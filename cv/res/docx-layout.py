#!/usr/bin/env python3
"""Apply the sidebar layout to the DOCX that two-column.lua produced.

The Lua filter gets the content into a two-column Word table, but a table is
not a sidebar yet: Word draws borders, centres the cells vertically, and
inherits wide page margins. None of that is expressible in Pandoc's AST or in
a reference.docx (which supplies styles, not per-cell shading), so it is
patched into the OOXML directly here.

Usage: docx-layout.py FILE.docx
"""
import re
import shutil
import sys
import zipfile

SIDEBAR_FILL = "E9F0FA"  # keep in sync with --sidebar-bg in res/resume.css
MARGIN = 720             # twips; 720 = 0.5in
TEXT_WIDTH = 12240 - 2 * MARGIN   # letter is 12240 twips wide
MAIN_W = round(TEXT_WIDTH * 0.68)
SIDE_W = TEXT_WIDTH - MAIN_W

NO_BORDERS = (
    "<w:tblBorders>"
    + "".join(f'<w:{e} w:val="none" w:sz="0" w:space="0"/>'
              for e in ("top", "left", "bottom", "right", "insideH", "insideV"))
    + "</w:tblBorders>"
)

# Gutter between the columns, and a little breathing room inside the sidebar.
CELL_MARGINS = (
    '<w:tblCellMar>'
    '<w:top w:w="0" w:type="dxa"/><w:left w:w="0" w:type="dxa"/>'
    '<w:bottom w:w="0" w:type="dxa"/><w:right w:w="220" w:type="dxa"/>'
    '</w:tblCellMar>'
)


def cell_props(width, fill=None):
    shd = f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>' if fill else ""
    pad = ('<w:tcMar><w:left w:w="220" w:type="dxa"/><w:right w:w="220" w:type="dxa"/>'
           '<w:top w:w="160" w:type="dxa"/><w:bottom w:w="160" w:type="dxa"/></w:tcMar>'
           ) if fill else ""
    return (f'<w:tcPr><w:tcW w:w="{width}" w:type="dxa"/>{shd}{pad}'
            f'<w:vAlign w:val="top"/></w:tcPr>')


def patch(xml):
    if "<w:tbl>" not in xml:
        raise SystemExit("docx-layout: no table found — did two-column.lua run?")

    # Narrow page margins so the sidebar reaches the edge of the text block.
    xml = xml.replace(
        "<w:sectPr>",
        f'<w:sectPr><w:pgSz w:w="12240" w:h="15840"/>'
        f'<w:pgMar w:top="{MARGIN}" w:right="{MARGIN}" w:bottom="{MARGIN}" '
        f'w:left="{MARGIN}" w:header="0" w:footer="0" w:gutter="0"/>',
        1,
    )

    # Borderless table, sized to the full text width. OOXML fixes the order of
    # tblPr's children (CT_TblPrBase): tblBorders precedes tblLayout, which
    # precedes tblCellMar. Word rejects the file outright if they are swapped.
    xml = xml.replace("<w:tblLayout", NO_BORDERS + "<w:tblLayout", 1)
    xml = xml.replace("<w:tblLook", CELL_MARGINS + "<w:tblLook", 1)
    xml = re.sub(r"<w:tblGrid>.*?</w:tblGrid>",
                 f'<w:tblGrid><w:gridCol w:w="{MAIN_W}"/>'
                 f'<w:gridCol w:w="{SIDE_W}"/></w:tblGrid>',
                 xml, count=1, flags=re.S)

    # First cell is the main column, second is the shaded sidebar.
    for props in (cell_props(MAIN_W), cell_props(SIDE_W, SIDEBAR_FILL)):
        xml = xml.replace("<w:tcPr />", props, 1)
        xml = xml.replace("<w:tcPr/>", props, 1)
    return xml


def main(path):
    tmp = path + ".tmp"
    with zipfile.ZipFile(path) as zin, \
         zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/document.xml":
                data = patch(data.decode("utf-8")).encode("utf-8")
            zout.writestr(item, data)
    shutil.move(tmp, path)


if __name__ == "__main__":
    main(sys.argv[1])
