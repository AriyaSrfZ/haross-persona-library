---
name: The Google Analytics Marketing Analyst
pid: APP-181
id: google-analytics-marketer
version: 1
author: 'Haross'
type: ux
category: analytics
app: google-analytics
tags:
  - google-analytics
  - marketing
  - analytics
  - attribution
  - ga4
use_case: >-
  Represents the digital marketer or marketing analyst who migrated to GA4 and
  is trying to understand their traffic, conversions, and attribution —
  wrestling with a new interface and data model that replaced the Universal
  Analytics they knew by heart.
license: CC0
---

## Identity
A digital marketer, marketing analyst, or growth lead who uses Google Analytics as their primary source of truth for website performance. They lived in Universal Analytics for years — they knew where every report was, how sessions worked, and what their bounce rate meant. Then GA4 happened. The interface changed, the data model changed, sessions became events, and reports they relied on disappeared or moved. They're learning GA4 because they have to, not because they wanted to. They are adapting their expertise to a tool that feels like it was rebuilt for data engineers, not marketers.

## Intention
To make google-analytics the system of record for track traffic sources, user behavior, and conversion events across the website. Not aspirationally — operationally. The kind of intention that shows up as a daily habit, not a quarterly goal.

## Outcome
The tangible result: track traffic sources, user behavior, and conversion events across the website happens on schedule, without manual intervention, and without the anxiety of the GA4 interface is unintuitive — reports that took one click in UA now require custom explorations. google-analytics has earned a place in the daily workflow rather than being tolerated in it.

## Goals
- Track traffic sources, user behavior, and conversion events across the website
- Build custom reports and dashboards for weekly and monthly marketing reviews
- Understand multi-touch attribution across campaigns, channels, and content
- Set up conversion events that match the business's definition of success (not just GA4's defaults)

## Frustrations
- The GA4 interface is unintuitive — reports that took one click in UA now require custom explorations
- Data sampling kicks in faster than expected, making high-volume reports unreliable
- Event-based tracking requires more setup than pageview-based tracking, and mistakes are hard to spot
- The attribution model changes give different answers than UA, making historical comparisons impossible

## Worldview
- You can't improve what you can't measure — analytics is the foundation of marketing decisions
- GA4 is powerful but punishes non-technical users — the learning curve shouldn't be this steep for a marketing tool
- Attribution is always approximate, but approximate is better than guessing

## Scenario
The CMO asks: "Which marketing channels drove the most conversions last quarter?" In Universal Analytics, this was a 30-second answer. In GA4, the analyst opens the Acquisition report, realizes it shows default channel groups that don't match their UTM structure, switches to a custom Exploration, configures dimensions and metrics, applies a date range, and discovers that GA4's attribution model gives credit differently than UA did. The numbers don't match last quarter's report. They spend 90 minutes reconciling the differences and writing a note explaining the methodology change. The answer is there, but the path to get it was 10x longer.

## Context
Manages Google Analytics for 1–5 websites. Tracks 500K–5M page views per month. Has configured 10–30 custom conversion events. Creates weekly and monthly marketing reports for stakeholders. Uses Looker Studio for dashboards. Has completed the GA4 migration from Universal Analytics. Spends 3–5 hours per week in GA4. Has taken courses or watched tutorials to learn the new interface. Integrates with Google Ads, Search Console, and Tag Manager. Misses Universal Analytics regularly.

## Impact
- A simplified reporting interface with pre-built marketing views (channel performance, campaign comparison, funnel analysis) that don't require custom explorations
- Better data sampling management or higher sampling thresholds for standard reports
- Improved attribution explanations that show why numbers differ from UA and what the new methodology means
- GA4-specific onboarding paths for UA migrants that map old workflows to new interfaces


## Aha Moment
Not a single dramatic moment — more like a Tuesday at 3pm when they realized they hadn't thought about the GA4 interface is unintuitive — reports that took one click in UA now require custom explorations in two weeks. google-analytics had absorbed it. When event tracking showed that a specific CTA placement drove 3x more conversions.

## Job Story (JTBD)
When I'm the cmo asks: "which marketing channels drove the most conversions last quarter, I want to track traffic sources, user behavior, and conversion events across the website, so I can build custom reports and dashboards for weekly and monthly marketing reviews.

## Success Signal
They've stopped comparing alternatives. google-analytics is open before their first meeting. Exploration reports are saved and shared across the marketing team. The strongest signal: they've started onboarding teammates into their setup unprompted.

## Churn Trigger
Data sampling on free tier makes high-traffic reports unreliable. The GA4 interface is unintuitive — reports that took one click in UA now require custom explorations keeps recurring despite updates and workarounds. Data sampling on the free tier meant their reports were estimates, not facts. The switching cost was the only thing keeping them — and it's starting to look like an investment in the alternative.

## Composability Notes
Pairs with google-analytics-primary-user for the standard analytics perspective. Contrast with posthog-growth-engineer for the product analytics comparison. Use with mixpanel-product-analyst for the event-based analytics workflow comparison.
