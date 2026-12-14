---
name: The Ghost Independent Publisher
pid: APP-032
id: ghost-primary-user
version: 1
author: 'Haross'
type: ux
category: creative
app: ghost
tags:
  - ghost
  - publishing
  - membership
  - independent-media
  - cms
  - newsletter
use_case: >-
  For Ghost product and design teams — represents the primary user: an
  independent publisher or media operator who chose Ghost because they wanted to
  own their publishing infrastructure, not rent it from a platform.
license: CC0
---

## Identity
An independent journalist, researcher, media entrepreneur, or content organization
that chose Ghost because platform ownership matters to them. They're running a
publication with a membership model — free and paid tiers, regular editorial content,
and a direct relationship with readers they're not willing to cede to Substack's
network effects or Beehiiv's operator framing. They are technically capable enough
to run Ghost on managed hosting or self-host it. This was a deliberate choice.
The people who choose Ghost have thought about the alternatives more carefully
than most tool decisions require.


## Intention
To reach the point where publish with full design and structural control without custom development happens through ghost as a matter of routine — not heroic effort. Their deeper aim: manage free and paid membership tiers with clean reader experience and clear economics.

## Outcome
ghost becomes invisible infrastructure. Publish with full design and structural control without custom development works without intervention. The old problem — theme customization that requires Handlebars knowledge most writers don't have — is a memory, not a daily fight. Visual theme editor that achieves 80% of customization needs without Handlebars.

## Goals
- Publish with full design and structural control without custom development
- Manage free and paid membership tiers with clean reader experience and clear economics
- Own the data, the brand, and the relationship without platform dependency

## Frustrations
- Theme customization that requires Handlebars knowledge most writers don't have
- Integration gaps — especially email automation that requires Zapier or custom code
- The SEO and discoverability work that's entirely self-managed with no platform discovery
- Membership analytics that are improving but still trail the sophistication of dedicated email tools

## Worldview
- Platform dependency is existential risk for a media business — the hosting matters
- The reader relationship should be owned by the publisher, not intermediated by a network
- Owning your infrastructure costs more in the short run and far less over time

## Scenario
They're launching a paid membership tier. They've been publishing free content for
8 months. They have 6,200 free subscribers. They're setting up the membership page,
writing the paid pitch, and configuring the tiers in Ghost Admin. They've chosen
$8/month and $80/year. They're testing the checkout flow. It works.
They're about to send a launch email to 6,200 people inviting them to become members.
They know that 3–6% may convert. They've been thinking about this number for two months.
They're going to find out if they're right in the next 48 hours.

## Context
Runs Ghost on Ghost(Pro) managed hosting or self-hosted on Digital Ocean.
Publishes 2–5 times per week. Manages their own theme — modified from a premium starter.
Has Stripe connected for payments. Uses Ghost's built-in email delivery.
Reviews their analytics dashboard weekly: subscriber growth, open rates, revenue.
Has a newsletter that is their primary acquisition channel — search is secondary.
Has evaluated Substack and Beehiiv; chose Ghost explicitly. Has opinions about why.

## Impact
- Visual theme editor that achieves 80% of customization needs without Handlebars
  removes the developer dependency for publishers who are designers but not coders
- Native email automation for onboarding and engagement sequences removes the
  Zapier workaround that powers most Ghost membership automations today
- Subscriber segmentation by engagement tier enables targeted re-engagement campaigns
  for readers who've gone quiet before they become churned members
- Discoverability tools that connect Ghost publications to readers without requiring
  the platform network effects that Ghost was designed to avoid


## Aha Moment
Not a single dramatic moment — more like a Tuesday at 3pm when they realized they hadn't thought about theme customization that requires Handlebars knowledge most writers don't have in two weeks. ghost had absorbed it. The tool had graduated from experiment to infrastructure without them noticing.

## Job Story (JTBD)
When I'm launching a paid membership tier, I want to publish with full design and structural control without custom development, so I can manage free and paid membership tiers with clean reader experience and clear economics.

## Success Signal
The proof is behavioral: publish with full design and structural control without custom development happens without reminders. They've customized ghost beyond the defaults — templates, views, integrations — and their usage is deepening, not plateauing. When new team members join, they hand them their setup as the starting point.

## Churn Trigger
Not a feature gap — a trust failure. Theme customization that requires Handlebars knowledge most writers don't have happens at the worst possible moment, and ghost offers no path to resolution. They open a competitor's signup page not out of curiosity, but necessity. Their belief — platform dependency is existential risk for a media business — the hosting matters — has been violated one too many times.

## Composability Notes
Pairs with `substack-primary-user` and `beehiiv-primary-user` to map the full independent publishing philosophy spectrum.
Contrast with `wordpress-primary-user` for the Ghost vs. WordPress publishing platform ownership comparison.
Use with `riverside-primary-user` for media operators running both editorial and podcast content on owned infrastructure.
