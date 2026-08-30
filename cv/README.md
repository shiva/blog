# Résumé

Source for the résumé published at <https://shiv.me/cv/>.

Written in Markdown, built with Pandoc. Originally its own repository
(`github.com/shiva/resume`, history from 2011); imported here as a subtree in
August 2026 so the résumé ships with the rest of the site.

## Layout

    cv/                     source — NOT published (Hugo only publishes content/ and static/)
      resume-shiva.md       the résumé
      res/resume.css        two-column layout + print rules + density knobs
      res/*.html.in         header/footer templates; @@BASE@@ is filled in by make
      res/two-column.lua    docx: layout divs -> Word table
      res/docx-layout.py    docx: borderless table, shaded sidebar, page margins
    static/cv/              build output — published at /cv/
      index.html            the résumé page (CSS inlined, self-contained)
      resume-shiva.pdf
      resume-shiva.docx

## Building

    make            # html + pdf + docx into ../static/cv/
    make html
    make BASE=. html    # relative download links, for a local file:// preview

Requires `pandoc` and Google Chrome. The two-column layout is CSS, so the PDF is
printed from the HTML with headless Chrome rather than generated through LaTeX.

The DOCX is two-column as well, but it gets there differently. Pandoc's docx
writer has no CSS, so `res/two-column.lua` rewrites the two layout divs into a
Word table, and `res/docx-layout.py` then patches the OOXML to remove the table
borders, shade the sidebar cell, and narrow the page margins. Word's own
multi-column feature is deliberately not used: those are snaking columns, so
the main content would spill into the sidebar.

## Fitting one page

The résumé is meant to print on a single page, and the content currently fills
it almost exactly. `res/resume.css` exposes the density knobs that control this
as custom properties on `:root` — `--fs`, `--fs-side`, `--lh`, `--pad-y`,
`--sec-gap`, `--job-gap`, `--li-gap` — plus the sidebar width in
`grid-template-columns`.

The committed values were found by measuring, not by eye: at the current
content length, 8.25pt is the largest base size that still fits. 8.5pt spills
to a second page. If you add material, you will have to either buy the space
back from the knobs or cut text elsewhere — the summary paragraph and the
Amazon bullet list are the two largest blocks by a wide margin.

    make check      # fails if the PDF is not exactly one page

Run it after any content change.

## Markdown conventions

The layout is driven by two Pandoc fenced divs, `::: {.main}` and
`::: {.sidebar}`, which CSS grid places side by side. Dates are spans —
`[2020 – 2025]{.dates}` — so they can be flush-right on the same line as the job
title. Everything else is ordinary Markdown.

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
