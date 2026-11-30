# Résumé

Source for the résumé published at <https://shiv.me/cv/>.

Written in Markdown, built with Pandoc. Originally its own repository
(`github.com/shiva/resume`, history from 2011); imported here as a subtree in
August 2026 so the résumé ships with the rest of the site.

## Layout

    cv/                     source — NOT published (Hugo only publishes content/ and static/)
      resume-shiva.md       the résumé
      res/resume.css        two looks: @media screen (shiv.me style) and @media print (the PDF)
      res/resume.lua        pandoc filter: maps the Markdown conventions onto HTML and DOCX
      res/make-reference.py builds res/reference.docx, the Word styles (mirrors resume.css)
      res/docx-post.py      bullet indent + document properties pandoc can't set
      res/*.html.in         toolbar/footer templates; @@BASE@@ is filled in by make
      res/pagecheck.py      asserts the PDF is one page
    static/cv/              build output — published at /cv/
      index.html            the résumé page (CSS inlined, self-contained)
      resume-shiva.pdf
      resume-shiva.docx

## Building

    make            # html + pdf + docx into ../static/cv/
    make html
    make BASE=. html    # relative download links, for a local file:// preview

Requires `pandoc`, `python3` (stdlib only) and Google Chrome.

- **HTML** (on screen) matches the rest of shiv.me: the site's palette,
  Hanken Grotesk with JetBrains Mono `// labels`, roles drawn as a timeline,
  metrics highlighted, and light/dark following the OS. All of it lives in the
  `@media screen` block of `resume.css`.
- **PDF** is printed from the same page with headless Chrome, so it gets the
  `@media print` block instead: a conservative Lato/navy one-pager. The two
  blocks share nothing, so restyling the web page can't break the PDF fit.
- **DOCX** has no CSS. Its look comes from `res/reference.docx`, which
  `make-reference.py` builds from pandoc's default reference doc by swapping in
  styles that mirror the CSS: Calibri (Lato isn't on most machines that open a
  Word file), navy name, ruled small-caps headings, dates right-aligned on a
  tab stop. Change the Word look there, not by editing a .docx in Word. The
  two outputs look alike but are laid out by different engines, so they don't
  match line for line; check both still fit one page after content changes.

## Fitting one page

Single column, one page. Multi-column layouts are avoided on purpose: ATS
parsers routinely interleave a sidebar into the main text flow, and the
sidebar's natural content (a skills keyword list) is what a senior resume
should de-emphasize anyway.

The content fills the page to within a few millimetres. The print block of
`res/resume.css` exposes the density knobs as custom properties on `:root` --
`--fs`, `--lh`, `--sec-gap`, `--job-gap`, `--li-gap`; page margins are in
`@page`.

The committed values were found by measuring, not by eye. At 10pt the layout
fits only with line-height at 1.24 and tight gaps; anything looser spills to a
second page. If you add material, cut something else rather than shrinking the
type, which is already at its floor for a printed resume.

    make check      # fails unless the PDF is exactly one page

Run it after any content change.

## Markdown conventions

Three conventions, which `res/resume.lua` turns into classes (HTML) or named
Word styles (DOCX):

- `::: contact` … `:::` wraps the contact line under the name.
- A company line ends with a dates span, `**EMPLOYER**, City [2020 - 2025]{.dates}`,
  so the dates sit flush right.
- The paragraph right after a company line is the job title.

For the web page the filter also groups each role into a `div.job` (one
timeline entry) and wraps metrics such as `7x`, `300%`, `$300M` or `1,000+` in
`span.num`. Plain numbers and years are left alone. Neither affects the PDF or
DOCX. The name is written in normal case; print and Word set it in capitals.

Everything else is ordinary Markdown.

## ATS

Applicant tracking systems parse the text, not the look, so both files are
kept to plain structure:

- One column, in reading order: no tables, text boxes, sidebars, or contact
  details in a page header/footer, all of which parsers drop or scramble.
- Real headings and real list bullets (Word list styles, not typed glyphs),
  with conventional section names.
- Contact details as plain text, with the LinkedIn URL spelled out rather than
  hidden behind a "LinkedIn" link.
- Ligatures off in the CSS, so "fi"/"fl" don't extract from the PDF as a
  single unknown glyph.

To check what a parser sees: `pandoc -t plain resume-shiva.docx` for the
DOCX, and any PDF text extractor (e.g. `pypdf`) for the PDF.

## Publishing

`make`, then commit the changes under `static/cv/`. The site's GitHub Actions
workflow deploys on push to `main`; there is no Pandoc or Chrome in CI, so
build outputs are committed rather than generated there.

`/cv/` is excluded from `robots.txt` and the page carries `noindex`. See the
note in `layouts/robots.txt` about the limits of that.

## Note on `noindex`

`layouts/robots.txt` disallows `/cv/` and the page carries `noindex, nofollow`.
Both are advisory: they stop compliant crawlers, not determined ones, and the
PDF and DOCX cannot carry a meta tag at all — only the `robots.txt` rule covers
them. GitHub Pages serves everything publicly with no way to set an
`X-Robots-Tag` header or require auth, so anyone with the URL can still fetch
these files. Treat `/cv/` as public-but-unlisted, not private.
