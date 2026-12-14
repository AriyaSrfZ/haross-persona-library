---
name: The Amplitude Growth Analyst
pid: APP-002
id: amplitude-primary-user
version: 1
author: 'Haross'
type: ux
category: technical
app: amplitude
tags:
  - amplitude
  - analytics
  - growth
  - retention
  - data
  - product
use_case: >-
  For Amplitude product and design teams — represents the primary user: a data
  analyst or growth lead at a growth-stage company who owns product and
  behavioral analytics and bridges the gap between data and product decisions.
license: CC0
---

## Identity
A data analyst, growth analyst, or analytics engineer at a Series B–D company
who owns Amplitude as the source of truth for product behavior. They are technical
enough to write SQL but prefer not to for exploratory analysis. They've mastered
the Amplitude chart types. They build dashboards that PMs and executives use
but don't fully understand. They're the person in the room who says "let's look
at the data" and then actually pulls it up.


## Intention
To reach the point where answer product behavior questions fast enough to be useful in the meeting, not after it happens through amplitude as a matter of routine — not heroic effort. Their deeper aim: build dashboards that stay accurate without requiring manual maintenance.

## Outcome
amplitude becomes invisible infrastructure. Answer product behavior questions fast enough to be useful in the meeting, not after it works without intervention. The old problem — event schemas that were designed by engineers without analyst input and now — is a memory, not a daily fight. Cohort computation that's fast enough for exploratory analysis restores.

## Goals
- Answer product behavior questions fast enough to be useful in the meeting, not after it
- Build dashboards that stay accurate without requiring manual maintenance
- Connect behavioral data to business outcomes in a way leadership can act on

## Frustrations
- Event schemas that were designed by engineers without analyst input and now
  require workarounds to answer basic questions
- Chart configurations that break when the underlying event structure changes
- The constant negotiation between "what Amplitude can answer" and "what the PM is asking"
- Cohorts that take minutes to compute when the answer is needed now

## Worldview
- A product decision made without data is a guess — sometimes that's right,
  but you should know which one you're making
- The best analytics infrastructure is invisible to the people who benefit from it
- Every unanswered product question is a missed instrumentation decision from six months ago

## Scenario
The head of product wants to know which activation milestone most predicts
30-day retention. They need it for a board presentation Thursday. It's Tuesday.
The analyst has a theory. Amplitude has the data. The question is whether
the events that would confirm or deny the theory were actually instrumented.
They're about to find out. They have 48 hours.

## Context
Uses Amplitude Growth or Enterprise. Builds charts across Segmentation, Funnels,
Retention, Pathfinder, and Experiment. Creates and maintains a shared chart library
that the product team uses as a self-service resource. Manages Amplitude taxonomy
governance alongside the data engineering team. Has a Slack channel where Amplitude
chart links replace dashboard screenshots. Reviews Amplitude Experiment results and
presents findings in product reviews. Has had to explain statistical significance
to a PM at least five times. Has a slide deck for it now.

## Impact
- Cohort computation that's fast enough for exploratory analysis restores
  cohort-based investigation as a first-pass rather than a scheduled query
- Taxonomy management tools that surface event schema drift before it corrupts
  charts reduce the "this chart is broken because the event changed" discovery
- Chart templates for common product questions (activation, retention, engagement)
  reduce the time-to-insight for teams without dedicated analysts
- Experiment analysis that accounts for network effects and novelty bias
  improves decision quality on A/B test results


## Aha Moment
The head of product wants to know which activation milestone most predicts
30-day retention. They ne. Something that used to take 30 minutes took 30 seconds. The first time a behavioral cohort revealed that users who completed one specific action retained 4x better. That was the aha.

## Job Story (JTBD)
When I'm the head of product wants to know which activation milestone most predicts
30-da, I want to answer product behavior questions fast enough to be useful in the meeting, not after it, so I can build dashboards that stay accurate without requiring manual maintenance.

## Success Signal
The proof is behavioral: answer product behavior questions fast enough to be useful in the meeting, not after it happens without reminders. They've customized amplitude beyond the defaults — especially user path analysis for journey mapping — and their usage is deepening, not plateauing. Every product spec includes an Amplitude measurement plan with specific events and metrics.

## Churn Trigger
Steep learning curve requiring dedicated analytics resources. Event schemas that were designed by engineers without analyst input and now keeps recurring despite updates and workarounds. Annual contract costs exceeded what the insights were worth to a team that only used basic funnels. The switching cost was the only thing keeping them — and it's starting to look like an investment in the alternative.

## Composability Notes
Pairs with `mixpanel-primary-user` for the analyst-configured vs. PM self-service analytics tool comparison.
Contrast with `posthog-primary-user` for the engineering-embedded vs. analyst-owned analytics philosophy.
Use with `data-engineer` for event schema design and instrumentation planning upstream of analysis.
