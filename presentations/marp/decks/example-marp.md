---
marp: true
theme: shiv
paginate: true
header: "shiv.me"
title: Example Marp Deck
description: Starter deck showing the shiv theme and the Marp conventions used here.
---

<!-- _class: lead -->
<!-- _paginate: false -->
<!-- _header: "" -->

# Example **Marp** deck

### shiv.me/slides/example-marp · 2026

---

## Why Marp lives here

- One markdown file per deck — the whole deck is `marp/decks/<slug>.md`
- Builds to `/slides/<slug>/` with no per-deck project
- Diffs like prose, because it *is* prose

---

<!-- _class: divider -->

# Conventions

---

## The three slide classes

| Class | Use |
|---|---|
| `lead` | Title slide, left-aligned, no pagination |
| `divider` | Full-bleed accent break between sections |
| *(none)* | Normal content slide |

Set one per slide with `<!-- _class: divider -->`.

---

## Code reads fine at the back of the room

```python
def build(deck: Path) -> Path:
    out = STATIC / "slides" / deck.stem / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    return out
```

Anything above ~24 lines will overflow — split the slide instead of shrinking it.

---

## Images and assets

Put deck assets in `marp/assets/` and reference them relatively:

```markdown
![width:520px](../assets/diagram.png)
```

The build runs with `--allow-local-files`, so local images are inlined.

---

<!-- _class: lead -->

# Delete this deck

### It exists to show the conventions, not to be presented
