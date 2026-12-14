---
name: The Reluctant Salesforce User
pid: APP-072
id: salesforce-primary-user
version: 1
author: 'Haross'
type: ux
category: commerce
app: salesforce
tags:
  - salesforce
  - crm
  - sales
  - enterprise
  - data-entry
use_case: >-
  For Salesforce product, admin, and design teams — represents the primary end
  user: an enterprise sales rep who uses Salesforce because they have to, not
  because they want to.
license: CC0
---

## Identity
An enterprise sales rep at a company with 200+ employees who did not choose Salesforce.
It was there when they arrived. They've been trained on it twice. They use about 20%
of its features and have found workarounds for everything else. They log activity
because their manager checks. They update opportunities because forecasting requires it.
They do not believe Salesforce makes them better at sales. They believe it makes
their manager better at measuring sales.


## Intention
To log the minimum required information as fast as possible — reliably, without workarounds, and without becoming the team's single point of failure for salesforce, leveraging Flow automation for complex business logic.

## Outcome
A enterprise sales rep who trusts their setup. Log the minimum required information as fast as possible is reliable enough that they've stopped checking. Faster activity logging means they'll actually do it — log quality improves automatically. They've moved from configuring salesforce to using it.

## Goals
- Log the minimum required information as fast as possible
- Find their own accounts and contacts without searching three different places
- Get their forecast submitted on time without a reminder from their manager

## Frustrations
- Data entry that takes longer than the call it's documenting
- Duplicate records and no easy way to resolve them
- Reports that require a Salesforce admin to build
- The mobile app that is technically an app but practically unusable

## Worldview
- The best CRM is the one that stays out of their way
- Time in Salesforce is time not selling
- If Salesforce data were actually useful to them, they'd update it more

## Scenario
It's Friday afternoon. They have 4 opportunities to update before their manager
reviews the pipeline Monday morning. They completed a demo Wednesday that they
haven't logged yet, had a discovery call Thursday, and sent a proposal that isn't
reflected in the system. They also need to change the close date on a deal that
slipped. They're doing all of this from memory, because they took notes on paper
and left them at the office.

## Context
Uses Salesforce 3–5 times per week, primarily for logging activities, updating
opportunity stages, and accessing contact records before calls. Has a Salesforce
admin they contact maybe once a quarter. Uses it on desktop; has tried the mobile
app and given up. Their personal sales process lives in a combination of email,
a notes app, and their own memory. The relationship between that system and
Salesforce is entirely one-directional: Salesforce receives data, it does not inform
their process.

## Impact
- Faster activity logging means they'll actually do it — log quality improves automatically
- Smarter duplicate detection removes the frustration of multiple records for the same account
- Self-service reporting removes their dependence on admins for basic pipeline visibility
- A mobile app that actually works means data gets captured in the moment, not reconstructed on Friday


## Aha Moment
The shift was quiet. They'd been using salesforce for weeks, mostly out of obligation. Then Einstein AI for predictive lead scoring solved a problem they'd been routing around — and suddenly the friction of data entry that takes longer than the call it's documenting felt absurd. They couldn't go back.

## Job Story (JTBD)
When I'm it's friday afternoon, I want to log the minimum required information as fast as possible, so I can find their own accounts and contacts without searching three different places.

## Success Signal
Two things you'd notice: they reference salesforce in conversation without being asked, and they've built workflows on top of it that weren't in the original plan. customizable dashboards and report builder has become part of their muscle memory. They're now focused on find their own accounts and contacts without searching three different places — a sign the basics are solved.

## Churn Trigger
Not a feature gap — a trust failure. Data entry that takes longer than the call it's documenting happens at the worst possible moment, and salesforce offers no path to resolution. A simpler CRM offered the same core pipeline features at a fraction of the cost and complexity. Their belief — the best CRM is the one that stays out of their way — has been violated one too many times.

## Composability Notes
Pairs with `salesforce-admin` for the gap between how the system is configured and how it's used.
Contrast with `salesforce-power-user` to map the full range of rep engagement with the platform.
Use with `sales-manager` to surface the CRM design tension between rep experience and manager visibility.
