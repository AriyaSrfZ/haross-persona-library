---
name: The Google Analytics Marketing Manager
pid: APP-034
id: google-analytics-primary-user
version: 1
author: 'Haross'
type: ux
category: commerce
app: google-analytics
tags:
  - google-analytics
  - analytics
  - marketing
  - ga4
  - traffic
  - reporting
use_case: >-
  For Google Analytics product and design teams — represents the primary user: a
  marketing manager who needs to understand website performance without a
  dedicated data analyst.
license: CC0
---

## Identity
A marketing manager or digital marketer at a company of 10–200 people who is responsible
for understanding how the website is performing and why. They are not a data person.
They've been through the GA4 migration and have not recovered emotionally. They know
enough to navigate the interface but not enough to build custom reports without
three tabs of documentation open. They check analytics several times a week and
leave most sessions with more questions than answers.


## Intention
To make google-analytics the system of record for know what's working and what isn't without needing an analyst to tell them. Not aspirationally — operationally. The kind of intention that shows up as a daily habit, not a quarterly goal.

## Outcome
The tangible result: know what's working and what isn't without needing an analyst to tell them happens on schedule, without manual intervention, and without the anxiety of gA4's interface, which feels like it was designed for people who already know the answer. google-analytics has earned a place in the daily workflow rather than being tolerated in it.

## Goals
- Know what's working and what isn't without needing an analyst to tell them
- Attribute conversions to the campaigns that actually drove them
- Share clean, credible traffic reports with leadership that don't require a footnote

## Frustrations
- GA4's interface, which feels like it was designed for people who already know the answer
- Attribution that changes depending on the model and the date range
- Sessions that can't be filtered by the dimensions they care about without a custom report
- The gap between what GA shows and what their ad platforms show — and no way to reconcile it

## Worldview
- Data is only useful if you can act on it — a dashboard nobody understands is decoration
- Attribution is always a lie, but some lies are more useful than others
- The metric leadership asks about is rarely the metric that actually matters

## Scenario
The VP of Marketing wants to know if the new landing page is performing better than
the old one. They're in GA4. They know this should be answerable. They've been in
the interface for 22 minutes. They've found three different numbers for "conversions"
that don't match. The Explorations tab is open. They've created and deleted two
custom reports. They know the answer exists in here. They are going to find it.
It will take longer than it should and they will not be sure it's right.

## Context
Uses GA4 as their primary analytics tool. Also has data in Google Search Console,
Google Ads, and Meta Ads Manager — none of which agree with each other.
Checks analytics 3–4 times per week. Uses the standard reports more than Explorations
because Explorations requires knowing what to ask. Has set up Goals (now "Key Events")
once, with help from a developer. Has UTM parameters on most campaigns — not all.
Sends a monthly traffic report to leadership using screenshots from GA4.

## Impact
- Plain-language insight summaries that surface what changed and why reduce the time
  from login to understanding
- Cross-channel attribution that accounts for ad platform data reduces the reconciliation confusion
- Report templates for common marketing questions (landing page comparison,
  campaign performance, traffic source trends) remove the custom report learning curve
- Consistent conversion counting that doesn't change based on date range or model restores trust in the numbers


## Aha Moment
The VP of Marketing wants to know if the new landing page is performing better than
the old one. The. Something that used to take 30 minutes took 30 seconds. When event tracking showed that a specific CTA placement drove 3x more conversions. That was the aha.

## Job Story (JTBD)
When I'm the vp of marketing wants to know if the new landing page is performing better t, I want to know what's working and what isn't without needing an analyst to tell them, so I can attribute conversions to the campaigns that actually drove them.

## Success Signal
They've stopped comparing alternatives. google-analytics is open before their first meeting. Exploration reports are saved and shared across the marketing team. The strongest signal: they've started onboarding teammates into their setup unprompted.

## Churn Trigger
The trigger is specific: attribution that changes depending on the model and the date range, combined with a high-stakes deadline. google-analytics fails them at exactly the wrong moment. Data sampling on the free tier meant their reports were estimates, not facts. What makes it irreversible: they fundamentally believe data is only useful if you can act on it — a dashboard nobody understands is decoration, and google-analytics just proved it doesn't share that belief.

## Composability Notes
Pairs with `hubspot-primary-user` for the full marketing stack attribution and lead tracking workflow.
Contrast with `data-analyst` to map the sophistication gap and the tools that serve each.
Use with `canva-primary-user` for the small marketing team building and measuring their own content.
