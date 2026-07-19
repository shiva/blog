---
title: "Example Talk"
date: 2026-07-19
description: "Template talk page showing every field a talk landing page supports."
lede: >-
  This page is a template. Copy it, fill in the frontmatter, delete what you
  don't need — every field below is optional except <code>title</code>.
event: "Some Conference 2026"
location: "Vancouver, BC"
duration: "28 min"

# Slides. Use `deck` for a deck built from presentations/ (the slug is the
# folder name under static/slides/), or `deckUrl` for one hosted elsewhere.
deck: example-marp
# deckUrl: https://example.com/some-deck/

# Recording. Accepts a YouTube URL, a youtu.be link, a bare YouTube ID,
# a Vimeo URL or numeric ID, or a direct .mp4/.webm URL.
# Delete this line entirely when there is no recording — the section
# disappears along with it.
# video: https://www.youtube.com/watch?v=dQw4w9WgXcQ

# pdf: /slides/example-marp/example-marp.pdf

resources:
  - text: "Slides source on GitHub"
    url: "https://github.com/shiva/blog/tree/main/presentations/marp/decks"
  - text: "SODL — the language this talk uses for examples"
    url: "https://github.com/friedsilicon/sodl"

tags:
  - talks
---

## Abstract

Everything below the frontmatter is normal markdown, rendered under the slides
and the recording. This is the place for the abstract, speaker notes worth
keeping, links, or a written version of the argument.

## How the page assembles itself

The layout shows sections only when the corresponding frontmatter exists:

- `deck` or `deckUrl` → an embedded, full-screen-able slide viewer
- `video` → a responsive recording embed
- `resources` → a link list
- body content → this section

So a talk with no recording yet is just this page without the video block. Add
the `video:` line later and the section appears — nothing else needs to change.

## Adding a new talk

```bash
cp content/talks/example-talk.md content/talks/my-talk.md
```

Then create the matching deck at `presentations/marp/decks/my-talk.md` and set
`deck: my-talk`. The talk shows up on [/talks/](/talks/) automatically, ordered
by date.
