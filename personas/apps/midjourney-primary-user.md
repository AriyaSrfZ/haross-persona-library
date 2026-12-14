---
name: The Midjourney Creative Director
pid: APP-049
id: midjourney-primary-user
version: 1
author: 'Haross'
type: ux
category: creative
app: midjourney
tags:
  - midjourney
  - ai-image
  - creative-direction
  - design
  - visual
  - generative
use_case: >-
  For Midjourney product and design teams — represents the primary user: a
  creative director, designer, or art director who uses Midjourney as a
  production tool, not a novelty.
license: CC0
---

## Identity
A creative director, art director, or senior designer who adopted Midjourney after
realizing it was changing their concept phase. They use it to generate reference
material, explore visual directions, and produce images that would previously have
required a stock license, a photographer, or a two-week illustration commission.
They have strong prompt craft. They know what they're doing. They also know the
tool's failure modes and work around them. They do not use it to replace their
judgment — they use it to accelerate the point at which judgment can be applied.


## Intention
To make midjourney the system of record for generate visual options fast enough to explore 10 directions in the time it used to take to explore 2. Not aspirationally — operationally. The kind of intention that shows up as a daily habit, not a quarterly goal.

## Outcome
The tangible result: generate visual options fast enough to explore 10 directions in the time it used to take to explore 2 happens on schedule, without manual intervention, and without the anxiety of inconsistency — the model can produce something perfect once and never replicate it. midjourney has earned a place in the daily workflow rather than being tolerated in it.

## Goals
- Generate visual options fast enough to explore 10 directions in the time it used to take to explore 2
- Produce images that serve as production assets or convincing client concepts
- Build and refine a visual style that's consistent across a project without starting from scratch each time

## Frustrations
- Inconsistency — the model can produce something perfect once and never replicate it
- Faces, hands, and text that require extensive post-processing even on good generations
- No memory of previous prompts means every session starts without context
- Prompts that require expert craft to produce basic creative control

## Worldview
- The prompt is a brief, and the model is a collaborator that interprets the brief imperfectly
- Visual exploration used to be expensive — it shouldn't be
- AI changes what's possible for a solo creative, but it doesn't change what good looks like

## Scenario
A campaign needs 12 concept images for a client presentation in two days.
Previously this would be mood boards from stock and rough sketches. Now they're
generating. They've run 40 images across 8 prompt variations. They have 6 strong
ones and 4 that need Photoshop work. They're using --sref to maintain visual
consistency across the set. The client will see 12. They will keep 0 secrets
about how the images were made because the client already knows.

## Context
Uses Midjourney via Discord or the web interface. Has a prompt library saved in
Notion or a text file — 30–60 prompts that have worked well before. Uses --sref,
--style, --ar, and --cref regularly. Runs 50–200 generations per week depending
on project phase. Does post-processing in Photoshop or Lightroom. Uses Midjourney
primarily for concepts and client presentations; sometimes for final production assets.
Has strong opinions about v5 vs. v6 for specific use cases. Is watching the other
tools (Flux, Ideogram, Firefly) and knows when to use which.

## Impact
- Style reference locking that persists across a project session removes the
  prompt repetition required to maintain visual consistency
- Inpainting and outpainting that matches the generation quality of the base image
  reduces the Photoshop post-processing burden on otherwise strong generations
- Hands, faces, and text generation that reaches a quality threshold for production
  use expands the % of generations that are usable without manual correction
- Prompt history and variation tracking inside the tool removes the
  "what was the exact prompt for that one?" archaeology


## Aha Moment
It happened mid-workflow — a campaign needs 12 concept images for a client presentation in two days.. midjourney handled something they'd been doing manually, and it just worked. That was the moment it stopped being a tool they were evaluating and became one they relied on.

## Job Story (JTBD)
When I'm a campaign needs 12 concept images for a client presentation in two days, I want to generate visual options fast enough to explore 10 directions in the time it used to take to explore 2, so I can produce images that serve as production assets or convincing client concepts.

## Success Signal
They've stopped comparing alternatives. midjourney is open before their first meeting. Generate visual options fast enough to explore 10 directions in the time it used to take to explore 2 runs on a cadence they didn't have to enforce. The strongest signal: they've started onboarding teammates into their setup unprompted.

## Churn Trigger
The trigger is specific: faces, hands, and text that require extensive post-processing even on good generations, combined with a high-stakes deadline. midjourney fails them at exactly the wrong moment. That evening, they're reading comparison posts. What makes it irreversible: they fundamentally believe the prompt is a brief, and the model is a collaborator that interprets the brief imperfectly, and midjourney just proved it doesn't share that belief.

## Composability Notes
Pairs with `figma-primary-user` for the AI-concept to production design workflow.
Contrast with `stock-photo-user` for the licensed-image vs. generated-image creative decision framework.
Use with `canva-primary-user` to map the creative sophistication spectrum: Canva templates → Midjourney concepts → production design.
