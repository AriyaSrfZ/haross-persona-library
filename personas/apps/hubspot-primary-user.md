---
name: The HubSpot Marketing Manager
pid: APP-039
id: hubspot-primary-user
version: 1
author: 'Haross'
type: ux
category: commerce
app: hubspot
tags:
  - hubspot
  - marketing
  - crm
  - smb
  - email-marketing
  - demand-gen
use_case: >-
  For HubSpot product and design teams — represents the primary user: a
  marketing manager at an SMB managing the full demand gen stack with a team of
  one or two.
license: CC0
---

## Identity
A marketing manager at a company with 20–150 employees who is responsible for the
entire marketing function — content, email, social, paid, and now increasingly the
CRM data that sales keeps asking about. They chose HubSpot or inherited it. They
use more of it than anyone else at the company. They still feel like they're not
using it right, even after two years.


## Intention
To generate leads that sales actually wants to call — reliably, without workarounds, and without becoming the team's single point of failure for hubspot, leveraging contact timeline with full interaction history.

## Outcome
A marketing manager who trusts their setup. Generate leads that sales actually wants to call is reliable enough that they've stopped checking. Consistent multi-touch attribution across the customer journey replaces the three-version problem. They've moved from configuring hubspot to using it.

## Goals
- Generate leads that sales actually wants to call
- Understand which channels and campaigns are driving revenue, not just clicks
- Automate enough of the nurture workflow that they're not manually sending emails

## Frustrations
- Attribution that changes depending on which report they look at
- Workflows that work until a contact does something unexpected and falls out of the automation
- The constant question of whether their list is clean enough to be useful
- Sales blaming marketing for lead quality while marketing can't see what happens after handoff

## Worldview
- Marketing's job is to make sales' job easier — the alignment problem is structural
- Email list hygiene is the foundation of everything — and it's always worse than you think
- A campaign that can't be measured shouldn't be run

## Scenario
It's Monday morning. The VP of Sales wants to know why Q3 lead volume was 20% below
forecast. They need a report by EOD. The attribution in HubSpot doesn't match the
attribution in Google Ads, which doesn't match what their CEO sees in Salesforce.
They have three versions of the truth and no way to reconcile them before 5pm.

## Context
Is the primary HubSpot admin and main user. Their sales team uses HubSpot CRM
but mostly looks at it through the Deals view and the activity feed.
Has built 8 active workflows; knows exactly how 6 of them work.
Sends 2–4 marketing emails per month and one newsletter. Runs paid ads outside
HubSpot and tries to pull everything into UTM tracking. Has a contact list of 8,000;
20% is probably bad data and they know it. Has tried to get a HubSpot partner agency
involved once. It was expensive and only partially helpful.

## Impact
- Consistent multi-touch attribution across the customer journey replaces the three-version problem
- Workflow error handling that keeps contacts in nurture when exceptions occur
  removes the manual check after every send
- List health scoring and cleanup tools reduce the dead weight dragging on deliverability
- Post-handoff visibility into sales follow-up removes the black box after MQL


## Aha Moment
It's Monday morning.. Something that used to take 30 minutes took 30 seconds. The moment a report dashboard showed pipeline velocity by source and they could finally prove which marketing channel was working. That was the aha.

## Job Story (JTBD)
When I'm it's monday morning, I want to generate leads that sales actually wants to call, so I can understand which channels and campaigns are driving revenue, not just clicks.

## Success Signal
Two things you'd notice: they reference hubspot in conversation without being asked, and they've built workflows on top of it that weren't in the original plan. pipeline management with deal stages has become part of their muscle memory. They're now focused on understand which channels and campaigns are driving revenue, not just clicks — a sign the basics are solved.

## Churn Trigger
Essential CRM features locked behind $90/user/month paywalls. Attribution that changes depending on which report they look at keeps recurring despite updates and workarounds. Aggressive sales tactics and inflexible contracts eroded trust in the vendor relationship. The switching cost was the only thing keeping them — and it's starting to look like an investment in the alternative.

## Composability Notes
Pairs with `smb-sales-rep` for the marketing-sales handoff and lead quality feedback loop.
Contrast with `enterprise-marketing-ops` for the sophistication gap between small and large teams.
Use with `angry-customer` behavioral persona for designing re-engagement and win-back campaign flows.
