---
theme: default
title: 'Spec First: How to Collaborate with AI at Scale'
colorSchema: light
lineNumbers: false
drawings:
  enabled: false
transition: fade
mdc: true
layout: cover
class: dark
kicker: SPEC FIRST
subtitle: Scaling intent up, out, across, and through time.
byline: Shivanand Velmurugan, Principal PM, Microsoft Fabric
---

# How to Collaborate with AI at Scale

---
layout: claim
kicker: TODAY
proof: I track my own repo count directly, as of this week.
data: Repo count trend, last 6 months, chart
---

# I have outpaced my own ability to organize intent, and the gap compounds every week

Right now I have more than thirty repos, tools, prototypes, and experiments, in
every stage of disarray, and the count grows every week. That pace is the point.
It is also the problem. The old way of keeping it straight, holding it in my head
and syncing it in meetings, stops working at this speed. To keep pace without
losing the thread, I have had to rethink how I organize my thoughts.

::aside::

## 30+

repos and growing, every week

---
layout: claim
class: dark
kicker: WHY SPECS
cols: 2
proof: I ran every case in this talk without a standing weekly sync to stay aligned.
data: Meeting hours, before vs after spec-first adoption
---

# I turn intent into a shared object that runs two loops at once

Without a shared artifact, every person or agent I add needs a new meeting to
stay aligned. A spec removes that requirement.

- **Local loop** Me and my own agent, iterating fast. Tight feedback, immediate
  correction, my spec rewritten in minutes.
- **Global loop** Other people and their agents, syncing to what I wrote.
  Slower, wider, no meeting required to stay aligned.

---
layout: claim
kicker: SCALING UP
cols: 4
proof: 'I built SODL, then the C parser, then SilicaDB, then Faraday: one spec chain, one person.'
data: Time from spec draft to working prototype, per project
---

# I climbed four layers of complexity, each spec becoming the next layer's foundation

- **SODL** The schema language, written down before a single line of code.
- **C parser** Proof the language is buildable, not just describable.
- **SilicaDB** A schema native database, built on the parser and the spec's
  guarantees.
- **Faraday** An LLM router with built in memory management, built on top of
  SilicaDB.

---
layout: demo
class: dark
kicker: LIVE DEMO · ~3 min
---

# Watch the SODL spec decide what my parser accepts and rejects

1. I open the SODL spec and point to one concrete contract in it.
2. I run the C parser live against a valid input and an invalid one.
3. I show it accept and reject exactly per the written spec, no extra
   explanation needed.

---
layout: claim
class: dark
kicker: SCALING OUT
proof: I run multiple worktrees off one repo without blocking the main line.
data: Concurrent worktrees / experiments in flight, tracked count
---

# I run several idea chains in parallel without cross contamination

- **Worktree A** Chain the current idea forward
- **Worktree B** Try a divergent approach
- **Worktree C** Throwaway experiment, no risk to main

::aside::

## Same repo

One spec, one history

---
layout: claim
kicker: SCALING ACROSS
cols: 4
proof: 'I shipped Schema-aware Eventstream: 5 teams, a designer, and a PM, from one spec.'
data: Cycle time vs. a comparable multi-team feature
---

# I aligned seven or more contributors and their agents with one spec, without a single sync meeting

- **5 engineering teams**
- **1 designer**
- **1 additional PM**
- **Each running their own agent**

> Nobody needed to be in the same room to stay aligned. My spec was the room.

---
layout: claim
class: dark
kicker: SCALING THROUGH
cols: 4
proof: I rewrote one Schema-aware Eventstream spec as the project taught me what it needed to be.
data: Number of spec revisions over the year, from commit history
---

# My spec matured through four roles over a year, compounding instead of being replaced

- **Contract** Defines what the system will and will not do.
- **UX clickstops** Drives the interaction design, screen by screen.
- **Prototyping** Becomes the build target for the first working version.
- **Evals (next)** Will define what correct output looks like, going forward.

---
layout: demo
class: dark
kicker: LIVE DEMO · ~3 min
---

# Watch my chief-of-staff skill report on real activity across my repos

1. I trigger the skill against live repo activity, not a canned example.
2. I walk through what it flags: stalled work, decisions waiting on me.
3. I show the report format itself: plain language, not a raw log dump.

---
layout: claim
kicker: HOW I TRACK IT
proof: My chief-of-staff skill now watches all 30+ of my repos on a standing basis.
data: Hours saved per week vs. manual tracking
---

# I replaced manually tracking thirty-plus repos with a standing agent-run report

At this scale, I cannot manually track every project. My chief-of-staff skill
watches activity across my repos and reports back: what moved, what stalled,
what needs a decision. It is the same idea as the spec, externalized: a standing
artifact that keeps working when I am not looking at it.

::aside::

- I scan commit and PR activity
- I flag stalled or blocked work
- I surface decisions waiting on me
- I report in plain language, not logs

---
layout: claim
class: dark
kicker: INFLUENCE
pull: I build consensus without a meeting, and influence without direct control.
proof: An engineer's agent executed against my spec correctly, first pass, no clarification round needed.
data: First-pass acceptance rate across contributors
---

# My precise spec let another engineer's agent execute correctly on the first pass

> The hardest part of scaling across teams is not aligning people, it is
> aligning the agents those people are running. When I write a spec precisely
> enough, it becomes something another engineer's agent can execute correctly,
> without that engineer relaying my intent by hand.

---
layout: demo
class: dark
kicker: LIVE DEMO · ~3 min
---

# Watch me hand one spec to a fresh agent session, cold

1. I open a spec from Schema-aware Eventstream (or Spellcaster), mid-project.
2. I start a brand new agent session with zero prior context.
3. I show it picking up correctly from the spec alone, no re-briefing required.

---
layout: claim
kicker: EIGHT DIMENSIONS
cols: 2
---

# I have proven four of eight scaling dimensions, live, today

- **People** ✓ proven today — More humans working off the intent I wrote,
  without a meeting to align them.{.on}
- **Agents** ✓ proven today — More of my agent instances running concurrently,
  converging without cross talk.{.on}
- **Org boundary** — My spec crossing into teams, or organizations, I do not
  control.
- **Time** ✓ proven today — The same spec, still legible months or years after
  I wrote it.{.on}
- **Autonomy** — How far I can step back before I need to check in again.
- **Tooling** — A spec that works across agent tools, not just the one I wrote
  it for.
- **Task horizon** ✓ proven today — One bounded prompt versus a full lifecycle
  I scope through evals.{.on}
- **Verification** — Scaling how much I trust the output without re-reading all
  of it.

---
layout: claim
kicker: WRITING FOR BOTH
proof: I wrote and re-read every case in this deck against this same checklist.
data: Sample specs annotated against this table, appendix
---

# Every dimension trades AI precision against human trust, and I have to clear both bars

| Dimension | For the AI reader | For the human reader |
|---|---|---|
| **Precision** | Unambiguous enough to execute without asking | Still readable, not legalese |
| **Vocabulary** | Named terms it can pattern match on reliably | Named terms you would actually say out loud |
| **Portability** | Does not lean on one tool's quirks or memory | Does not require insider context to follow |
| **Autonomy boundary** | Clear on what is fixed versus its judgment call | Clear on what they are accountable for signing off |
| **Testability** | Can generate its own pass or fail checks | Can be verified by eye without re-deriving it |
| **Durability** | Re-runnable cold, in a new session | Revisable later without archaeology |

---
layout: claim
class: dark
kicker: ONE DISCIPLINE
cols: 4
---

# Up, out, across, and through are one discipline I apply at four radii

- **Up** Depth, one rung at a time
- **Out** Breadth, several paths at once
- **Across** People, without a meeting
- **Through** Time, one document, many roles

I write the intent down, precisely enough for an agent to execute, plainly
enough for a human to trust. Everything else in this deck is that sentence,
proved four different ways.

---
layout: claim
kicker: FIVE HABITS
---

# Five habits I have proven, not just asserted

1. **Ignore the tooling, focus on clarity** I proved it scaling up: the chain
   outlived every tool I built it with
2. **Set vision, then goals, then tasks** I proved it scaling across:
   Schema-aware Eventstream's SDLC, start to finish
3. **Reach for abstraction, build a vocabulary** I proved it scaling up and out:
   naming SODL, my worktrees, my chief of staff
4. **Write for the human mind, edit mercilessly** I proved it scaling across:
   my spec had to be the room, for real people
5. **Knowledge compounds, rewrite new learnings** I proved it scaling through
   time: contract to UX to prototyping to evals

---
layout: quote
class: dark
attribution: Scott Hanselman
footnote: Spec first is how I write in that language.
---

# "In the future, the language we will program in is Clarity."
