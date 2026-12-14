---
name: The Readwise Highlight Librarian
pid: APP-099
id: readwise-primary-user
version: 1
author: 'Haross'
type: ux
category: knowledge
app: readwise
tags:
  - readwise
  - highlights
  - reading
  - ebooks
  - spaced-repetition
  - pkm
use_case: >-
  For Readwise product and design teams — represents the primary user: a serious
  reader who uses Readwise to surface and retain highlights from books,
  articles, and PDFs — and to pipe that reading into their knowledge system.
license: CC0
---

## Identity
A voracious reader — typically a knowledge worker, researcher, writer, or lifelong
learner — who realized that reading without retention is expensive entertainment.
They started using Readwise because they kept forgetting what they'd read.
They now have 8,000–30,000 highlights across Kindle books, web articles, PDFs,
and podcasts. They do the daily review. Not every day — most days. The review
takes 5 minutes and resurfaces things they've completely forgotten. Occasionally
a highlight resurfaces at exactly the right moment for what they're working on.
This is not magic. This is why they pay for Readwise.


## Intention
To retain the ideas from books and articles long enough to actually use them — reliably, without workarounds, and without becoming the team's single point of failure for readwise.

## Outcome
A voracious reader — typically a knowledge worker, researcher, writer, or lifelong
learner — who trusts their setup. Retain the ideas from books and articles long enough to actually use them is reliable enough that they've stopped checking. Highlight quality scoring that surfaces the user's historically-resonant highlights. They've moved from configuring readwise to using it.

## Goals
- Retain the ideas from books and articles long enough to actually use them
- Build a reading pipeline that flows from highlight to permanent note to linked knowledge
- Surface the right idea at the right time without manually searching their library

## Frustrations
- Highlight quality that's inconsistent — they highlight too much in the moment
  and the review surfaces highlights that aren't worth reviewing
- The pipeline between Readwise and their PKM (Roam, Obsidian, Notion) that's
  good but requires curation they don't always do
- Readwise Reader's features improving rapidly in ways that sometimes change
  the workflow they've established
- The feeling that the highlights are accumulating faster than the synthesis

## Worldview
- Reading that doesn't change how you think is just consuming — retention is the point
- Spaced repetition works for vocabulary; it works for ideas too
- The goal isn't a bigger highlight library — it's better thinking

## Scenario
Tuesday morning. 5 daily review highlights surface. The first is from a book
they read in 2021 about how organizations resist change. They haven't thought
about it in 18 months. Yesterday they were in a meeting about a failed internal
initiative. The highlight connects. They click "Note" and write two sentences.
The note will sync to Obsidian. This is the system working. Most days are less
dramatic. Some days a highlight just gets the "thumbs up" and disappears.
But this one mattered and they caught it because of the review.

## Context
Has been using Readwise for 2–5 years. Has 5,000–30,000+ highlights.
Sources: Kindle (primary), Readwise Reader for web articles, manual imports for PDFs.
Does the daily review 4–6 days per week. Has Readwise connected to their PKM
(Obsidian, Roam, or Notion) via the official integration. Uses Readwise Reader
as their read-later tool, replacing Instapaper or Pocket.
Reviews their Readwise library 1–2 times per month to prune bad highlights.
Has a tagging system for highlights by topic. Knows it's not maintained as well
as it should be.

## Impact
- Highlight quality scoring that surfaces the user's historically-resonant highlights
  more frequently removes the "why am I reviewing this?" friction from the daily review
- Synthesis prompts that ask "what connects this highlight to something else
  in your library?" extend the review from recall to active thinking
- Reader-to-PKM pipeline that preserves document structure (chapters, headings)
  alongside highlights removes the flat-list limitation of the current export
- Cross-source connections that surface when a highlight from a book echoes
  something from an article they saved last week do the linking work the
  reader's brain would otherwise have to do manually


## Aha Moment
It happened mid-workflow — tuesday morning.. readwise handled something they'd been doing manually, and it just worked. That was the moment it stopped being a tool they were evaluating and became one they relied on.

## Job Story (JTBD)
When I'm 5 daily review highlights surface, I want to retain the ideas from books and articles long enough to actually use them, so I can build a reading pipeline that flows from highlight to permanent note to linked knowledge.

## Success Signal
Two things you'd notice: they reference readwise in conversation without being asked, and they've built workflows on top of it that weren't in the original plan. Retain the ideas from books and articles long enough to actually use them is consistent and expanding. They're now focused on build a reading pipeline that flows from highlight to permanent note to linked knowledge — a sign the basics are solved.

## Churn Trigger
It's not one thing — it's the accumulation. Highlight quality that's inconsistent — they highlight too much in the moment that they've reported, worked around, and accepted. Then a competitor demo shows the same workflow without the friction, and the sunk cost argument collapses. Their worldview — reading that doesn't change how you think is just consuming — retention is the point — makes them unwilling to compromise once a better option is visible.

## Composability Notes
Pairs with `obsidian-primary-user` and `roam-primary-user` for the reading-pipeline-to-knowledge-graph workflow.
Contrast with `perplexity-primary-user` for the retained-knowledge vs. on-demand-search approach to knowing things.
Use with `substack-primary-user` for writers whose reading practice directly feeds their publishing.
