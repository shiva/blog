#!/usr/bin/env python3
"""Build the Word reference doc that styles resume-shiva.docx.

Pandoc's docx writer takes every style, plus the page size and margins, from
a reference document. Rather than commit an opaque binary edited by hand in
Word, this script starts from pandoc's own default reference.docx and swaps in
the styles below, so the look is reviewable as text and rebuilt by make.

The styles mirror res/resume.css (navy name, ruled small-caps section
headings, muted dates flush right) but are not a pixel match: Word and Chrome
lay text out differently, and the DOCX uses Calibri instead of Lato because
Calibri is present wherever the file is likely to be opened (Word, Google
Docs; LibreOffice substitutes the metric-compatible Carlito).

The custom styles (Contact, Company Line, Job Title, Dates) are applied by
res/docx.lua. A style here is matched to pandoc's output by its w:name.

Usage: make-reference.py OUT.docx
"""
import re
import subprocess
import sys
import zipfile

FONT = "Calibri"
INK, NAVY, MUTED = "1F2933", "1B3A6B", "55606B"

# Letter, 0.4in top/bottom, 0.5in sides (twips: 1in = 1440).
PAGE_W, PAGE_H = 12240, 15840
MARGIN_Y, MARGIN_X = 576, 720
TEXT_W = PAGE_W - 2 * MARGIN_X  # right tab stop for the dates

# Font sizes are in half-points.
STYLES = f"""
<w:style w:type="paragraph" w:default="1" w:styleId="Normal">
  <w:name w:val="Normal"/><w:qFormat/>
  <w:pPr><w:spacing w:before="0" w:after="0" w:line="238" w:lineRule="auto"/></w:pPr>
  <w:rPr><w:color w:val="{INK}"/></w:rPr>
</w:style>
<w:style w:type="paragraph" w:styleId="BodyText">
  <w:name w:val="Body Text"/><w:basedOn w:val="Normal"/><w:link w:val="BodyTextChar"/><w:qFormat/>
  <w:pPr><w:spacing w:before="0" w:after="80"/></w:pPr>
</w:style>
<w:style w:type="paragraph" w:customStyle="1" w:styleId="FirstParagraph">
  <w:name w:val="First Paragraph"/><w:basedOn w:val="BodyText"/><w:next w:val="BodyText"/><w:qFormat/>
</w:style>
<w:style w:type="paragraph" w:customStyle="1" w:styleId="Compact">
  <w:name w:val="Compact"/><w:basedOn w:val="BodyText"/><w:qFormat/>
  <w:pPr><w:spacing w:before="0" w:after="20"/></w:pPr>
</w:style>
<w:style w:type="paragraph" w:styleId="Heading1">
  <w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:next w:val="BodyText"/>
  <w:link w:val="Heading1Char"/><w:uiPriority w:val="9"/><w:qFormat/>
  <w:pPr><w:keepNext/><w:keepLines/><w:spacing w:before="0" w:after="40"/><w:outlineLvl w:val="0"/></w:pPr>
  <w:rPr><w:b/><w:bCs/><w:caps/><w:color w:val="{NAVY}"/><w:spacing w:val="4"/>
    <w:sz w:val="42"/><w:szCs w:val="42"/></w:rPr>
</w:style>
<w:style w:type="paragraph" w:styleId="Heading2">
  <w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:next w:val="BodyText"/>
  <w:link w:val="Heading2Char"/><w:uiPriority w:val="9"/><w:qFormat/>
  <w:pPr><w:keepNext/><w:keepLines/>
    <w:pBdr><w:bottom w:val="single" w:sz="12" w:space="2" w:color="{NAVY}"/></w:pBdr>
    <w:spacing w:before="150" w:after="70"/><w:outlineLvl w:val="1"/></w:pPr>
  <w:rPr><w:b/><w:bCs/><w:caps/><w:color w:val="{NAVY}"/><w:spacing w:val="16"/>
    <w:sz w:val="21"/><w:szCs w:val="21"/></w:rPr>
</w:style>
<w:style w:type="paragraph" w:customStyle="1" w:styleId="Contact">
  <w:name w:val="Contact"/><w:basedOn w:val="Normal"/><w:next w:val="BodyText"/><w:qFormat/>
  <w:pPr><w:spacing w:after="110"/></w:pPr>
  <w:rPr><w:color w:val="{MUTED}"/><w:sz w:val="18"/><w:szCs w:val="18"/></w:rPr>
</w:style>
<w:style w:type="paragraph" w:customStyle="1" w:styleId="CompanyLine">
  <w:name w:val="Company Line"/><w:basedOn w:val="Normal"/><w:next w:val="JobTitle"/><w:qFormat/>
  <w:pPr><w:keepNext/><w:keepLines/>
    <w:tabs><w:tab w:val="right" w:pos="{TEXT_W}"/></w:tabs>
    <w:spacing w:before="90" w:after="0"/></w:pPr>
</w:style>
<w:style w:type="paragraph" w:customStyle="1" w:styleId="JobTitle">
  <w:name w:val="Job Title"/><w:basedOn w:val="Normal"/><w:next w:val="Compact"/><w:qFormat/>
  <w:pPr><w:keepNext/><w:keepLines/><w:spacing w:after="30"/></w:pPr>
  <w:rPr><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr>
</w:style>
<w:style w:type="character" w:customStyle="1" w:styleId="Dates">
  <w:name w:val="Dates"/><w:basedOn w:val="DefaultParagraphFont"/><w:qFormat/>
  <w:rPr><w:b w:val="0"/><w:color w:val="{MUTED}"/></w:rPr>
</w:style>
<w:style w:type="character" w:styleId="Hyperlink">
  <w:name w:val="Hyperlink"/><w:basedOn w:val="DefaultParagraphFont"/>
  <w:rPr><w:color w:val="{NAVY}"/></w:rPr>
</w:style>
"""

DOC_DEFAULTS = f"""<w:docDefaults>
  <w:rPrDefault><w:rPr>
    <w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:eastAsia="{FONT}" w:cs="{FONT}"/>
    <w:sz w:val="21"/><w:szCs w:val="21"/>
    <w:lang w:val="en-US" w:eastAsia="en-US" w:bidi="ar-SA"/>
  </w:rPr></w:rPrDefault>
  <w:pPrDefault><w:pPr><w:spacing w:after="0"/></w:pPr></w:pPrDefault>
</w:docDefaults>"""

SECT_PR = f"""<w:sectPr>
      <w:footnotePr><w:numRestart w:val="eachSect"/></w:footnotePr>
      <w:pgSz w:w="{PAGE_W}" w:h="{PAGE_H}"/>
      <w:pgMar w:top="{MARGIN_Y}" w:right="{MARGIN_X}" w:bottom="{MARGIN_Y}" w:left="{MARGIN_X}"
               w:header="0" w:footer="0" w:gutter="0"/>
    </w:sectPr>"""


def style_ids(xml):
    return re.findall(r'<w:style\b[^>]*\bw:styleId="([^"]+)"', xml)


def patch_styles(xml):
    # Pandoc's default headings and title use theme fonts; strip every font
    # reference first so the explicit Calibri in docDefaults wins.
    xml = re.sub(r"<w:rFonts\b[^>]*/>", "", xml)
    xml = re.sub(r"<w:docDefaults>.*?</w:docDefaults>", DOC_DEFAULTS, xml, flags=re.S)
    for sid in style_ids(STYLES):
        xml = re.sub(r'<w:style\b[^>]*\bw:styleId="%s".*?</w:style>\s*' % sid,
                     "", xml, flags=re.S)
    return xml.replace("</w:styles>", STYLES + "</w:styles>")


# Without a compatibility setting Word opens the file in "Compatibility Mode"
# (Word 2007 layout rules), which looks dated in the title bar.
COMPAT = ('<w:compat><w:compatSetting w:name="compatibilityMode" '
          'w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat>')


def patch_settings(xml):
    xml = re.sub(r"<w:compat>.*?</w:compat>|<w:compat\s*/>", "", xml, flags=re.S)
    return xml.replace("</w:settings>", COMPAT + "</w:settings>")


def patch_document(xml):
    return re.sub(r"<w:sectPr>.*?</w:sectPr>", SECT_PR, xml, flags=re.S)


def main(out):
    default = subprocess.run(
        ["pandoc", "--print-default-data-file", "reference.docx"],
        check=True, capture_output=True).stdout
    src = zipfile.ZipFile(__import__("io").BytesIO(default))
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as dst:
        for item in src.infolist():
            data = src.read(item)
            if item.filename == "word/styles.xml":
                data = patch_styles(data.decode()).encode()
            elif item.filename == "word/settings.xml":
                data = patch_settings(data.decode()).encode()
            elif item.filename == "word/document.xml":
                data = patch_document(data.decode()).encode()
            dst.writestr(item, data)


if __name__ == "__main__":
    main(sys.argv[1])
