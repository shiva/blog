# CLAUDE.md

Hugo blog published at <https://shiv.me> via GitHub Pages.

## Stack

- Hugo **extended** 0.163.3 (CI pins this in `.github/workflows/hugo.yml`)
- Theme: `hugo-duality`, a git submodule under `themes/` — **don't edit it**.
  Override by mirroring its path under the project's own `layouts/`.
- Config is `config.yml` (YAML, not `hugo.toml`)
- Deploy: push to `main` → build → publish `./public` to the `gh-pages` branch.
  The apex domain comes from `static/CNAME`.

## Theme conventions

The theme has a "duality" product/hacker toggle. All styling flows from CSS
custom properties in `static/css/style.css` (`--accent`, `--rule`, `--surface`,
`--emph`, `--mut`, `--hl`), redefined per light/dark **and** per product/hacker
mode. New components must use these variables — hardcoded colors break one of
the four combinations.

Reusable classes worth knowing before inventing new ones: `.sub-hero`, `.lbl`
(`// section label`), `.card` + `.grid`, `.note` (list rows), `.cvbtn` (solid
button), `.gbtn` (outline button), `.pill`, `.out` (link list), `.meta`, `.tag`.

`layouts/_default/list.html` auto-renders a section's child pages as `.note`
rows, and renders a `cards:` frontmatter array as a card grid. A section index
often needs no custom layout at all.

## Shortcodes

`layouts/shortcodes/flickr.html` embeds a Flickr album or photo:

```
{{< flickr url="https://www.flickr.com/photos/<user>/albums/<id>" >}}
```

It calls Flickr's oEmbed endpoint **at build time** for the poster frame,
dimensions and title, then emits the `data-flickr-embed` anchor plus one
`embedr.flickr.com` script per page. Overrides: `src`/`width`/`height` (skips
the network call), `title`, `caption`, `embed="false"` (linked thumbnail, no
JS), `header`/`footer` (`"true"` keeps Flickr's chrome). A failed lookup warns
and degrades to a plain link — it never breaks the build. Note the embedr
script is third-party JS that loads on page view, unlike the video embeds.

## Presentations

Source lives in `presentations/`; see its README for the full workflow.

- **Marp is the default.** One markdown file per deck, builds in ~1s. Reach for
  Slidev only when a deck genuinely needs click-through builds, Vue components,
  or live code — each Slidev deck is a full npm project (~630 packages, ~1 min
  of CI).
- `presentations/build.mjs` outputs to `static/slides/<slug>/index.html`, so a
  deck lands at `/slides/<slug>/`.
- **CI ordering matters**: the deck build step must run *before* `hugo --minify`,
  since Hugo copies `static/` into `public/` as part of its build.
- `static/slides/` and `node_modules/` are gitignored — built decks are never
  committed. Lockfiles *are* committed; CI runs `npm ci` and fails without them.
- Slidev builds pass `--base /slides/<slug>/`. Renaming a deck folder changes
  its public URL and breaks inbound links.

## Talks

A talk = one page in `content/talks/` + (usually) a deck in `presentations/`.
`layouts/talks/single.html` renders sections conditionally, so every frontmatter
field is optional:

| Field | Effect when present |
|---|---|
| `deck: <slug>` | Embedded viewer for a locally-built deck |
| `deckUrl:` | Same, for a deck hosted elsewhere |
| `video:` | Recording embed |
| `resources:` | Link list |
| `event` / `location` / `duration` | Hero metadata |

This is deliberate: recordings usually arrive weeks after the talk. Adding the
`video:` line later grows the section with no other change. Use
`content/talks/example-talk.md` as the template.

### Video embed gotchas

`layouts/partials/video-embed.html` accepts YouTube URLs (`watch?v=`,
`youtu.be/`, `/embed/`), bare YouTube IDs, Vimeo URLs or numeric IDs, and direct
`.mp4`/`.webm`. Two bugs already fixed here — don't reintroduce them:

1. Hugo's `int` **errors on non-numeric strings**, so `eq $v (printf "%d" (int $v))`
   as a numeric test crashes the build on any YouTube ID. Use `findRE "^[0-9]+$"`.
2. Unlisted Vimeo links are `vimeo.com/<id>/<hash>` — take the *first* path
   segment, not the last.

YouTube is embedded via `youtube-nocookie.com` to keep pages cookie-free until
playback. When touching this partial, re-verify all input forms: write throwaway
pages under `content/talks/`, build, and grep the resulting `<iframe src>`.

## Working notes

- Verify rendered HTML in `public/`, not just that the build exited 0 — a
  missing frontmatter field silently drops a whole section.
- Grepping rendered HTML with `grep -o` often fails on multi-line templates;
  use a small Python `re.search(..., re.S)` instead of concluding it's broken.
- The `<script src="https://gist.github.com/...">` WARN lines during builds are
  pre-existing noise from the `gist` shortcode, unrelated to any current change.
- `public/` is gitignored; a stray local build is harmless.
