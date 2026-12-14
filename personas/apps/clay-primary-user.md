---
name: The Clay Growth Operator
pid: APP-011
id: clay-primary-user
version: 1
author: 'Haross'
type: ux
category: commerce
app: clay
tags:
  - clay
  - growth
  - outbound
  - enrichment
  - sales
  - gtm
use_case: >-
  For Clay product and design teams — represents the primary user: a growth
  operator or revenue ops person building highly enriched, personalized outbound
  lists that would have required a team of SDRs to compile manually.
license: CC0
---

## Identity
A growth lead, revenue ops manager, or technical sales operator who found Clay
and spent two weeks rebuilding their entire outbound motion around it. They were
already combining data from LinkedIn, Apollo, Clearbit, and spreadsheets manually —
a process that was slow, inconsistent, and unscalable. Clay collapsed that into
one workflow. They now build outbound lists in hours that previously took weeks.
They are evangelical about it. They're also aware that most people at their company
don't understand what they've built.


## Intention
To reach the point where build targeted outbound lists enriched with signals that justify a personalized reach-out happens through clay as a matter of routine — not heroic effort. Their deeper aim: automate the research and enrichment that previously required manual SDR work.

## Outcome
clay becomes invisible infrastructure. Build targeted outbound lists enriched with signals that justify a personalized reach-out works without intervention. The old problem — aPI credits that disappear faster than expected on large enrichment runs — is a memory, not a daily fight. Credit usage transparency that shows expected spend before a run starts prevents.

## Goals
- Build targeted outbound lists enriched with signals that justify a personalized reach-out
- Automate the research and enrichment that previously required manual SDR work
- Push clean, enriched data to their CRM and sequencing tools without manual cleanup

## Frustrations
- API credits that disappear faster than expected on large enrichment runs
- Enrichment sources that disagree with each other — two providers, two different job titles
- Workflows that are complex enough that only they can maintain them
- The latency on large table runs that makes iteration slow

## Worldview
- Outbound at volume without personalization is spam; personalization at volume without
  Clay is a full-time job for three people
- The best sales signal is one the prospect doesn't know you found
- Data quality is the constraint — everything else is process

## Scenario
The head of sales wants a list of 500 Series B SaaS companies that have posted
a VP of Sales job in the last 30 days, have more than 20 engineers on LinkedIn,
and are using Salesforce. They want it by tomorrow with the founder's LinkedIn URL
and a one-line company description. The growth operator is opening Clay now.
They're going to use three enrichment providers and an AI column for the descriptions.
It will take 90 minutes to build. It would have taken 40 hours manually.

## Context
Uses Clay daily for outbound list building and enrichment. Has built 15–40 Clay tables
for different ICP segments, trigger-based outreach, and data cleanup. Uses Clay
connected to Apollo, LinkedIn, Clearbit, Hunter, and OpenAI. Pushes output to
HubSpot or Salesforce via Clay's native integrations. Has hit the credit limit mid-run.
Has rebuilt a table from scratch when it got too complex to debug. Knows the difference
between a waterfall enrichment and a single-source enrichment and when to use each.

## Impact
- Credit usage transparency that shows expected spend before a run starts prevents
  the mid-run credit exhaustion that corrupts a partially enriched table
- Enrichment conflict resolution that applies a defined priority order across providers
  removes the inconsistent data problem without requiring manual review
- Table versioning that captures a snapshot before major workflow changes removes
  the rebuild-from-scratch recovery path after a bad edit
- Collaborative table access that lets a second operator read and edit without
  breaking the workflow removes the single-operator dependency risk


## Aha Moment
The head of sales wants a list of 500 Series B SaaS companies that have posted
a VP of Sales job in . Something that used to take 30 minutes took 30 seconds. They looked at the old way and couldn't believe they'd tolerated it. That was the aha.

## Job Story (JTBD)
When I'm the head of sales wants a list of 500 series b saas companies that have posted
a, I want to build targeted outbound lists enriched with signals that justify a personalized reach-out, so I can automate the research and enrichment that previously required manual SDR work.

## Success Signal
The proof is behavioral: build targeted outbound lists enriched with signals that justify a personalized reach-out happens without reminders. They've customized clay beyond the defaults — templates, views, integrations — and their usage is deepening, not plateauing. When new team members join, they hand them their setup as the starting point.

## Churn Trigger
It's not one thing — it's the accumulation. API credits that disappear faster than expected on large enrichment runs that they've reported, worked around, and accepted. Then a competitor demo shows the same workflow without the friction, and the sunk cost argument collapses. Their worldview — outbound at volume without personalization is spam; personalization at volume without — makes them unwilling to compromise once a better option is visible.

## Composability Notes
Pairs with `apollo-primary-user` for the list-building-to-sequencing outbound workflow end-to-end.
Contrast with `salesforce-primary-user` for the downstream CRM experience after Clay-built lists enter the pipeline.
Use with `hubspot-primary-user` for the marketing enrichment and lead scoring use case.
