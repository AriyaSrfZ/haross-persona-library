---
name: The Apollo SDR
pid: APP-003
id: apollo-primary-user
version: 1
author: 'Haross'
type: ux
category: commerce
app: apollo
tags:
  - apollo
  - outbound
  - sdr
  - sales
  - sequencing
  - lead-generation
use_case: >-
  For Apollo product and design teams — represents the primary user: a sales
  development rep or AE running high-volume, targeted outbound sequences to
  generate pipeline from cold lists.
license: CC0
---

## Identity
A sales development rep or account executive at a B2B company of 20–300 people
who runs outbound prospecting as a core job function. Apollo is their prospecting
database, their sequencing engine, and their activity tracker. They use it every
day. They've built sequences that work and sequences that don't, and they've
learned the difference by watching reply rates. They're not sentimental about
approaches that aren't working. They test, they iterate, they move on.


## Intention
To find qualified prospects that match their ICP and contact them with a message — reliably, without workarounds, and without becoming the team's single point of failure for apollo.

## Outcome
A sales development rep or account executive who trusts their setup. Find qualified prospects that match their ICP and contact them with a message is reliable enough that they've stopped checking. Real-time data freshness indicators on contact records surface outdated information. They've moved from configuring apollo to using it.

## Goals
- Find qualified prospects that match their ICP and contact them with a message
  that feels personal even at volume
- Know which sequences are working before the pipeline review, not at it
- Log activity accurately enough that their manager's dashboard reflects reality
  without double-entry

## Frustrations
- Contact data that's outdated — the LinkedIn title is current, the Apollo email bounces
- Sequences that can't branch based on prospect behavior
- Email deliverability that degrades without a clear signal about why
- CRM sync that creates duplicate contacts instead of merging them

## Worldview
- Outbound is a numbers game with a personalization multiplier
- A bounced email is a wasted sequence slot — data quality is pipeline quality
- The rep who reviews their sequence performance every Friday is better than the one who doesn't

## Scenario
It's Monday. They have 40 new leads from a Clay-enriched list of companies that
just raised Series A. They're building a sequence: 5 steps, 3 email and 2 LinkedIn,
over 12 days. Step one references the funding announcement. Step three references
a pain point from the company's job postings. The sequence is personalized
at the variable level, not at the character level. It will go to 40 people.
3 of them will reply. That's a good week.

## Context
Sends 30–80 new prospects into sequences weekly. Manages 4–8 active sequences
simultaneously. Uses Apollo's contact search to build lists filtered by industry,
headcount, technology stack, and title. Reviews sequence analytics — opens, clicks,
replies, opt-outs — every 2–3 days. Syncs activity to Salesforce or HubSpot.
Uses Apollo's email warmup feature or a third-party tool. Has a personal sending
domain separate from the company domain for cold outbound. Has been through
one email deliverability crisis and changed their setup as a result.

## Impact
- Real-time data freshness indicators on contact records surface outdated information
  before a sequence is sent rather than after a bounce
- Sequence branching based on engagement signals (opened but didn't reply, clicked
  but didn't book) enables follow-up that's responsive rather than scheduled
- Deliverability diagnostics that explain inbox rate decline and prescribe fixes
  remove the "my emails stopped working and I don't know why" investigation
- CRM sync with deduplication logic that matches on email and LinkedIn URL
  removes the duplicate contact problem that corrupts pipeline reporting


## Aha Moment
It happened mid-workflow — it's Monday.. apollo handled something they'd been doing manually, and it just worked. That was the moment it stopped being a tool they were evaluating and became one they relied on.

## Job Story (JTBD)
When I'm 40 new leads from a clay-enriched list of companies that
just raised s, I want to find qualified prospects that match their ICP and contact them with a message, so I can that feels personal even at volume.

## Success Signal
Two things you'd notice: they reference apollo in conversation without being asked, and they've built workflows on top of it that weren't in the original plan. Find qualified prospects that match their ICP and contact them with a message is consistent and expanding. They're now focused on that feels personal even at volume — a sign the basics are solved.

## Churn Trigger
Not a feature gap — a trust failure. Contact data that's outdated — the LinkedIn title is current, the Apollo email bounces happens at the worst possible moment, and apollo offers no path to resolution. They open a competitor's signup page not out of curiosity, but necessity. Their belief — outbound is a numbers game with a personalization multiplier — has been violated one too many times.

## Composability Notes
Pairs with `clay-primary-user` for the list enrichment-to-sequence workflow.
Contrast with `salesforce-primary-user` for the outbound activity-to-pipeline tracking experience downstream.
Use with `intercom-primary-user` for the outbound → inbound → customer success handoff workflow.
