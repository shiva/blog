# presentations

Source for the slide decks published at <https://shiv.me/slides/>.

Decks are **not** committed as HTML. CI builds them into `../static/slides/`
before `hugo --minify` runs, and Hugo copies that into `public/` verbatim.
A deck named `<slug>` ends up at `https://shiv.me/slides/<slug>/`.

```
presentations/
├── build.mjs                  # builds every deck into ../static/slides/
├── package.json               # marp-cli + build scripts
├── marp/
│   ├── decks/<slug>.md        # one file = one deck
│   ├── themes/shiv.css        # site-matching theme
│   └── assets/                # images referenced by decks
└── slidev/
    └── <slug>/                # one npm project = one deck
        ├── package.json
        └── slides.md
```

## Which tool

**Default to Marp.** A deck is one markdown file, builds in seconds, and diffs
like prose. Use `theme: shiv` to match the site.

**Reach for Slidev** only when the deck needs click-through builds, embedded Vue
components, live runnable code, or interactive diagrams. The cost is real: each
Slidev deck is a full npm project with its own dependency tree and adds roughly
a minute to CI.

## Adding a deck

Marp — create `marp/decks/my-talk.md`:

```markdown
---
marp: true
theme: shiv
paginate: true
---

<!-- _class: lead -->

# My **talk**
```

Slidev — copy the example project:

```bash
cp -r slidev/example-slidev slidev/my-talk
cd slidev/my-talk && npm install
```

Then give it a landing page — a deck on its own is reachable at
`/slides/<slug>/` but won't be listed anywhere:

```bash
cp ../content/talks/example-talk.md ../content/talks/my-talk.md
```

Set `deck: my-talk` in its frontmatter. It appears on `/talks/` automatically,
newest first. Add a `video:` line whenever a recording shows up — the layout
grows a recording section and nothing else changes. See
[`content/talks/example-talk.md`](../content/talks/example-talk.md) for the
full set of supported fields.

## Commands

```bash
npm run build          # all decks -> ../static/slides/
npm run build:marp     # Marp only
npm run build:slidev   # Slidev only
npm run dev:marp       # live preview of the Marp decks
npm run clean          # remove ../static/slides/

cd slidev/<slug> && npm run dev    # live preview of one Slidev deck
```

To preview a deck the way it will actually be served, run `npm run build` then
`hugo server` from the repo root and visit `/slides/<slug>/`.

## Notes

- Slidev builds pass `--base /slides/<slug>/`; changing a deck's folder name
  changes its URL, so rename deliberately.
- `package-lock.json` is committed for the root and for each Slidev deck — CI
  runs `npm ci` and will fail if a lockfile is missing or stale.
- `static/slides/` and `node_modules/` are gitignored.
