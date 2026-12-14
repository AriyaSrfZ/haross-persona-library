---
name: The Liveblocks Collaboration Developer
pid: APP-045
id: liveblocks-primary-user
version: 1
author: 'Haross'
type: ux
category: technical
app: liveblocks
tags:
  - liveblocks
  - realtime
  - collaboration
  - multiplayer
  - developer
  - yjs
use_case: >-
  For Liveblocks product and design teams — represents the primary user: a
  frontend or full-stack developer adding real-time collaborative features to a
  product — presence, cursors, shared state, or collaborative editing — without
  building the underlying infrastructure.
license: CC0
---

## Identity
A frontend or full-stack developer at a SaaS company whose product needs
real-time collaboration — multiple users working in the same document, canvas,
or interface simultaneously. They've looked at building it themselves. The WebSocket
infrastructure, the conflict resolution, the presence system, the storage —
it's 3–6 months of work that isn't their product. They chose Liveblocks to
compress that into a week. They are now the person at their company who knows
how Liveblocks works. This is a niche form of expertise they didn't expect to develop.


## Intention
To ship collaborative features that feel like Figma or Notion — not like a demo — reliably, without workarounds, and without becoming the team's single point of failure for liveblocks.

## Outcome
A frontend or full-stack developer who trusts their setup. Ship collaborative features that feel like Figma or Notion — not like a demo is reliable enough that they've stopped checking. DevTools that show room state history and event replay enable time-travel debugging. They've moved from configuring liveblocks to using it.

## Goals
- Ship collaborative features that feel like Figma or Notion — not like a demo
- Handle conflict resolution and state sync without managing WebSocket infrastructure
- Give users presence awareness (cursors, avatars, indicators) that makes collaboration visible

## Frustrations
- The debugging experience when real-time state gets out of sync in ways that
  are hard to reproduce locally
- Pricing that scales with concurrent users in ways that are hard to predict for
  products with uneven usage patterns
- Collaborative text editing that requires understanding CRDTs at a depth they
  didn't expect to need
- The gap between Liveblocks' primitives and the specific collaborative behavior
  their product needs — sometimes a perfect fit, sometimes a significant adaptation

## Worldview
- Real-time collaboration is a product expectation now, not a premium feature
- The infrastructure for multiplayer is solved — the question is which abstraction
  layer to use, not whether to build the layer yourself
- A collaborative feature that loses data or shows phantom cursors is worse than
  no collaborative feature

## Scenario
They're building a shared annotation layer on top of their product's canvas.
Multiple users need to see each other's cursors, draw attention to elements,
and leave comments that persist. They've implemented presence with Liveblocks —
cursor positions are syncing. The comments are stored in Liveblocks Storage.
The conflict they're debugging now: two users added a comment to the same element
simultaneously and the UI showed both briefly before one disappeared.
They're in the Liveblocks DevTools trying to understand the resolution order.

## Context
Uses Liveblocks in a React application, likely with Next.js. Has implemented
presence (online indicators, cursor positions) and Liveblocks Storage for shared state.
May be using Yjs integration for collaborative text editing. Has Liveblocks DevTools
open during development. Monitors room counts and connection counts in the Liveblocks dashboard.
Has a staging environment where collaborative features are tested with multiple
browser windows before reaching production. Has explained Liveblocks to one engineer
who was skeptical and one PM who immediately asked for more features.

## Impact
- DevTools that show room state history and event replay enable time-travel debugging
  for the "what happened to make this get out of sync" investigation
- Pricing models that account for activity patterns rather than raw concurrent users
  make cost estimation predictable for products with burst usage
- Collaborative text editing abstractions that handle CRDT complexity behind a
  familiar editor interface reduce the expertise requirement for the most complex feature type
- Conflict resolution visualizations in the dashboard help developers understand
  how their storage operations resolved during simultaneous edits


## Aha Moment
The shift was quiet. They'd been using liveblocks for weeks, mostly out of obligation. Then one feature clicked into place — and suddenly the friction of the debugging experience when real-time state gets out of sync in ways that felt absurd. They couldn't go back.

## Job Story (JTBD)
When I'm building a shared annotation layer on top of their product's canvas, I want to ship collaborative features that feel like Figma or Notion — not like a demo, so I can handle conflict resolution and state sync without managing WebSocket infrastructure.

## Success Signal
Two things you'd notice: they reference liveblocks in conversation without being asked, and they've built workflows on top of it that weren't in the original plan. Ship collaborative features that feel like Figma or Notion — not like a demo is consistent and expanding. They're now focused on handle conflict resolution and state sync without managing WebSocket infrastructure — a sign the basics are solved.

## Churn Trigger
The trigger is specific: are hard to reproduce locally, combined with a high-stakes deadline. liveblocks fails them at exactly the wrong moment. That evening, they're reading comparison posts. What makes it irreversible: they fundamentally believe real-time collaboration is a product expectation now, not a premium feature, and liveblocks just proved it doesn't share that belief.

## Composability Notes
Pairs with `figma-primary-user` for the design reference of what collaborative feature fidelity looks like from a user perspective.
Contrast with `retool-primary-user` for the collaborative internal tool vs. collaborative product feature use case.
Use with `supabase-primary-user` for teams using Supabase for database and Liveblocks for the real-time layer.
