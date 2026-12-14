---
name: The Logseq Local-First Knowledge Builder
pid: APP-110
id: logseq-primary-user
version: 1
author: 'Haross'
type: ux
category: knowledge
app: logseq
tags:
  - logseq
  - pkm
  - local-first
  - open-source
  - outliner
  - daily-notes
  - privacy
use_case: >-
  For Logseq product and design teams — represents the primary user: a knowledge
  worker or researcher who chose Logseq because their notes live in plain
  Markdown files they fully own, with bidirectional linking and an outliner
  structure.
license: CC0
---

## Identity
A researcher, developer, writer, or privacy-conscious knowledge worker who chose
Logseq because their notes are plain `.md` files in a folder they control —
not in a proprietary database, not in someone else's cloud. They care about
data ownership in a specific way: not paranoia, but principle. They've watched
tools sunset, pricing change, and export options degrade. Their Logseq graph syncs
to iCloud or a private git repository. It will exist regardless of Logseq's future.
They've also genuinely internalized the outliner-first paradigm. They think in bullets
that can be linked and referenced anywhere else in the graph.


## Intention
To reach the point where build a knowledge base they own fully and can use independently of any vendor's survival happens through logseq as a matter of routine — not heroic effort. Their deeper aim: think and write in an outliner structure that makes hierarchy and connection natural.

## Outcome
logseq becomes invisible infrastructure. Build a knowledge base they own fully and can use independently of any vendor's survival works without intervention. The old problem — sync reliability when multiple devices are involved — conflicts happen, resolution is manual — is a memory, not a daily fight. Conflict resolution for sync that's explicit rather than silent removes the.

## Goals
- Build a knowledge base they own fully and can use independently of any vendor's survival
- Think and write in an outliner structure that makes hierarchy and connection natural
- Link and reference ideas across years of notes without losing the thread

## Frustrations
- Sync reliability when multiple devices are involved — conflicts happen, resolution is manual
- Mobile experience that's functional but not at the polish of the desktop app
- Plugin ecosystem that extends capability but introduces fragility and maintenance burden
- The DB version (Logseq's database rewrite) that promises better performance but has
  been in development long enough to create migration anxiety

## Worldview
- Data sovereignty is not a technical preference — it's a long-term bet
- An outliner forces hierarchical thinking, which produces clearer structure than prose drafting
- The best PKM is the one you'll still be able to open in 10 years

## Scenario
They're synthesizing research for a paper. They open Logseq.
They start a new entry: today's Daily Note. They're working through notes from
six sources, each referenced by `[[]]` to their source page. As they type,
references to existing concepts auto-suggest — a note from last year on the same
topic surfaces in linked mentions. They didn't search for it. The graph found it.
They're writing in the outline and the outline is building the structure of the paper.
This is why they chose an outliner over a document editor.

## Context
Uses Logseq Desktop as primary — Windows or Mac. Has been building the graph for
1–4 years. Has 1,000–8,000 pages — a mix of Daily Notes, concept pages, book notes,
and project pages. Syncs via iCloud, Dropbox, or self-hosted git. Has 5–15 plugins installed.
Uses the built-in Flashcards feature or Anki integration for spaced repetition.
Has considered Obsidian — chose Logseq for the outliner-first structure.
Reviews the Logseq Discord and changelog for DB version updates with the mix
of anticipation and dread that comes with a migration they know is coming.

## Impact
- Conflict resolution for sync that's explicit rather than silent removes the
  "which version is correct?" anxiety for multi-device users
- Mobile app with full outliner editing and reference creation matches the
  desktop experience for Daily Notes capture on the go
- DB version migration tool that preserves all links, references, and plugin
  functionality removes the adoption barrier for users who have built significant graphs
- Performance on large graphs (5,000+ pages) that matches small-graph speed removes
  the slowdown that accumulates as the tool becomes most valuable


## Aha Moment
They're synthesizing research for a paper.. Something that used to take 30 minutes took 30 seconds. They looked at the old way and couldn't believe they'd tolerated it. That was the aha.

## Job Story (JTBD)
When I'm synthesizing research for a paper, I want to build a knowledge base they own fully and can use independently of any vendor's survival, so I can think and write in an outliner structure that makes hierarchy and connection natural.

## Success Signal
The proof is behavioral: build a knowledge base they own fully and can use independently of any vendor's survival happens without reminders. They've customized logseq beyond the defaults — templates, views, integrations — and their usage is deepening, not plateauing. When new team members join, they hand them their setup as the starting point.

## Churn Trigger
It's not one thing — it's the accumulation. Sync reliability when multiple devices are involved — conflicts happen, resolution is manual that they've reported, worked around, and accepted. Then a competitor demo shows the same workflow without the friction, and the sunk cost argument collapses. Their worldview — data sovereignty is not a technical preference — it's a long-term bet — makes them unwilling to compromise once a better option is visible.

## Composability Notes
Pairs with `obsidian-primary-user` for the local-file linked knowledge graph comparison with different structural philosophies.
Contrast with `roam-primary-user` for the local-first-open-source vs. hosted-proprietary networked thought tool decision.
Use with `readwise-primary-user` for the highlight-to-Logseq pipeline that feeds external reading into the local graph.
