# Résumé

Source for the résumé published at <https://shiv.me/cv/>.

Written in Markdown, built with Pandoc. Originally its own repository
(`github.com/shiva/resume`, history from 2011); imported here as a subtree in
August 2026 so the résumé ships with the rest of the site.

## Layout

    cv/                     source — NOT published (Hugo only publishes content/ and static/)
      resume-shiva.md       the résumé
      res/resume.css        single-column layout + print rules + density knobs
      res/*.html.in         header/footer templates; @@BASE@@ is filled in by make
      res/pagecheck.py      asserts the PDF is one page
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

The DOCX needs no special handling: the layout is single-column, so Pandoc's
docx writer produces the right shape on its own. (An earlier two-column version
needed a Lua filter and an OOXML postprocessor to fake a sidebar with a Word
table. Both are in git history if that layout ever comes back.)

## Fitting one page

Single column, one page. Multi-column layouts are avoided on purpose: ATS
parsers routinely interleave a sidebar into the main text flow, and the
sidebar's natural content (a skills keyword list) is what a senior resume
should de-emphasize anyway.

The content fills the page to within a few millimetres. `res/resume.css`
exposes the density knobs as custom properties on `:root` -- `--fs`, `--lh`,
`--pad-y`, `--pad-x`, `--sec-gap`, `--job-gap`, `--li-gap`.

The committed values were found by measuring, not by eye. At 10pt the layout
fits only with line-height at 1.24 and tight gaps; anything looser spills to a
second page. If you add material, cut something else rather than shrinking the
type, which is already at its floor for a printed resume.

    make check      # fails unless the PDF is exactly one page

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
