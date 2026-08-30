# Spec First — Slidev deck

"Spec First: How to Collaborate with AI at Scale." 17 slides, navy/amber
palette, a PROOF / DATA NEEDED bar under every claim slide, 3 live-demo break
slides.

Published at **/slides/scale-ai-with-specs/**, with a landing page at
[/talks/scale-ai-with-specs/](../../../content/talks/scale-ai-with-specs.md).

## Run it

```bash
npm install
npm run dev        # http://localhost:3030, live-reloads on save
```

To build it the way CI does, run `npm run build` from `presentations/` — that
writes into `static/slides/scale-ai-with-specs/`. Don't run `slidev build` here
without `--base`; the repo build script passes `--base /slides/<slug>/` and the
deployed assets won't resolve without it.

## This deck is Slidev, not Marp

Marp is the default for new decks in this repo (see `presentations/README.md`).
This one is the documented exception: its layout *is* the design — 4-column
grids, an 8-box dimension matrix, split rows, proof bars pinned under each
claim — all built on Slidev's inline UnoCSS/Tailwind utilities. Porting it to
Marp would mean hand-writing every layout in CSS and re-verifying 17 slides by
eye, for no functional gain.

## Editing

`slides.md` is **plain markdown — no HTML**. All layout lives in `layouts/*.vue`
and all styling in `style.css`, so editing copy means editing prose.

```
slides.md      the words. headings, paragraphs, lists, tables, quotes
style.css      every colour, size, and grid
layouts/       claim.vue, demo.vue, cover.vue, quote.vue
```

Each slide's structure comes from frontmatter:

| Key | Effect |
|---|---|
| `layout` | `claim` (default workhorse), `demo`, `cover`, `quote` |
| `class: dark` | Navy background, white text |
| `kicker` | Small amber label above the headline |
| `cols` | Renders the slide's top-level list as an N-column card grid |
| `proof` | Text of the PROOF bar |
| `data` | Text of the DATA NEEDED box — **delete the line** once filled in |
| `pull` | Amber italic line under the body |

Conventions inside the body:

- `# ...` is the headline.
- A top-level `- list` becomes cards. `**Bold lead**` becomes the card title,
  the rest becomes the card body.
- `> quote` becomes the navy callout band.
- `::aside::` starts the right-hand box (see slides 2, 6, 10).
- `{.on}` at the end of a list item marks it "proven" (amber, slide 13).
- A numbered `1.` list becomes the demo run sheet or the habits rows.

Ten slides are dark: **1, 3, 5, 6, 8, 9, 11, 12, 15, 17**.

Assets can live in this folder and be referenced relatively from `slides.md`.

### Changing how something looks

Don't add HTML to `slides.md`. Edit `style.css`, or add a layout in `layouts/`
and reference it with `layout:`. That keeps the copy editable.

## Open items

**Nine `DATA NEEDED` placeholders** are unfilled. Search `DATA NEEDED`:

| # | Slide | Placeholder |
|---|---|---|
| 1 | 2 | Repo count trend, last 6 months, chart |
| 2 | 3 | Meeting hours, before vs after spec-first adoption |
| 3 | 4 | Time from spec draft to working prototype, per project |
| 4 | 6 | Concurrent worktrees / experiments in flight |
| 5 | 7 | Cycle time vs. a comparable multi-team feature |
| 6 | 8 | Number of spec revisions over the year, from commit history |
| 7 | 10 | Hours saved per week vs. manual tracking |
| 8 | 11 | First-pass acceptance rate across contributors |
| 9 | 14 | Sample specs annotated against this table, appendix |

Carried over from the original handoff notes:

- Slides 6 and 11 state real headcounts from Schema-aware Eventstream
  ("5 engineering teams", "7+ people"). Worth a last check that these are fine
  for a mixed exec + practitioner audience.
- The 3 demo slides (5, 9, 12) describe what to show live but assume the
  SODL / chief-of-staff / fresh-agent-session demos are ready separately —
  this deck doesn't embed them.
- No speaker notes yet. Slidev supports `<!-- notes -->` blocks under each
  slide for presenter view.
- Slide 14's table previously collided with the proof bar in an older pptx
  version of this deck. Worth an eye on that slide when reviewing.

## Export

```bash
npm run export                 # PDF
npm run export -- --format pptx
```

First export downloads a headless Chromium via Playwright and needs an
unrestricted internet connection.
