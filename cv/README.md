# Résumé

Source for the résumé published at <https://shiv.me/cv/>.

Written in Markdown, built with Pandoc. Originally its own repository
(`github.com/shiva/resume`, history from 2011); imported here as a subtree in
August 2026 so the résumé ships with the rest of the site.

## Layout

    cv/                     source — NOT published (Hugo only publishes content/ and static/)
      resume-shiva.md       the résumé
      res/resume.css        two-column layout + print rules
      res/*.html.in         header/footer templates; @@BASE@@ is filled in by make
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

The DOCX is single-column: Pandoc's docx writer ignores the `:::` layout divs.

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
