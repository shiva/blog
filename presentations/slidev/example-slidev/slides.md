---
theme: default
title: Example Slidev Deck
info: Starter deck showing the Slidev setup used here.
class: text-left
transition: slide-left
mdc: true
---

# Example Slidev deck

shiv.me/slides/example-slidev · 2026

---

## When to reach for Slidev over Marp

Use Slidev when the deck needs something markdown alone can't do:

- Build-order animations (`v-click`)
- Embedded Vue components
- Live, runnable code via Monaco
- Interactive diagrams

Otherwise prefer Marp — it's one file and a much faster build.

---

## Click-through builds

<v-clicks>

- This appears first
- Then this
- Then this

</v-clicks>

---

## Cost of this choice

Each Slidev deck is a **full npm project** with its own dependency tree, so:

- CI installs and builds it separately
- `node_modules/` is gitignored; `package-lock.json` is committed
- Adding a deck adds roughly a minute to the build

---

## Local development

```bash
cd presentations/slidev/example-slidev
npm install
npm run dev
```

The repo-wide build (`npm run build` in `presentations/`) handles installs
automatically and outputs to `static/slides/example-slidev/`.

---

# Delete this deck

It exists to show the conventions, not to be presented.
