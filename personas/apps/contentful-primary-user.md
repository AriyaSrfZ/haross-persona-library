---
name: The Contentful Content Manager
pid: APP-015
id: contentful-primary-user
version: 1
author: 'Haross'
type: ux
category: technical
app: contentful
tags:
  - contentful
  - cms
  - headless
  - content
  - publishing
  - editorial
use_case: >-
  For Contentful product and design teams — represents the primary user: a
  content manager or editor who publishes structured content to multiple digital
  channels through a headless CMS they didn't build.
license: CC0
---

## Identity
A content manager, digital editor, or marketing manager at a company with a
developer-built Contentful implementation. They publish product pages, blog posts,
campaign content, and documentation through Contentful's web interface. They did
not design the content model — a developer did. They live inside that model every
day and have a detailed understanding of which fields do what and which ones are
a mystery. They are not a developer but they've learned to think in content types.


## Intention
To publish and update content quickly without waiting on a developer for every change — reliably, without workarounds, and without becoming the team's single point of failure for contentful.

## Outcome
A content manager, digital editor, or marketing manager who trusts their setup. Publish and update content quickly without waiting on a developer for every change is reliable enough that they've stopped checking. Live preview that renders through the actual site frontend removes the guess-work. They've moved from configuring contentful to using it.

## Goals
- Publish and update content quickly without waiting on a developer for every change
- Preview content accurately before publishing it to the live site
- Manage a content calendar across multiple content types without losing track of what's live

## Frustrations
- Preview environments that show what the API returns, not what the site actually renders
- Required fields that block publishing when the content legitimately doesn't need them
- Content model changes that require a developer request and a one-week wait
- Searching for content entries when there are 2,000 of them and search is keyword-only

## Worldview
- Content should move at the speed of business, not at the speed of developer availability
- A good content model is one that constrains the right things and frees everything else
- The best CMS is the one that disappears — where publishing feels like writing, not data entry

## Scenario
A new product feature is launching Monday. Four pages need to be updated and two
new blog posts need to go live simultaneously. It's Friday afternoon. One of the
pages has a content type that doesn't have a field for the new information
the product team wants to include. That field change requires a developer.
The developer is not available until Monday. They are deciding between
using a rich text workaround or escalating.

## Context
Publishes 20–50 content entries per month across 5–10 content types.
Uses Contentful's web interface exclusively — has never opened the API directly.
Works with a developer who manages the content model and delivery layer.
Has scheduled publishing set up for some content types, not all.
Uses Contentful tags and metadata for SEO. Has a staging environment they preview in
but its rendering is close enough to production to be useful, not exact.
Manages translations for 2–3 locales on some content types.

## Impact
- Live preview that renders through the actual site frontend removes the guess-work
  about how content will look before it's published
- Non-developer content model extensions for simple field additions (text, URL, boolean)
  remove the developer dependency for the 80% of changes that aren't structural
- Entry search that understands content across linked references and rich text fields
  replaces the scroll-through-2000-entries approach to finding what needs updating
- Publishing workflow with approvals and scheduling built in replaces the Slack-based
  "can you check this before it goes live?" process


## Aha Moment
A teammate asked how they managed publish and update content quickly without waiting on a developer for every change. They started explaining and realized every step ran through contentful. It had become the spine of the process without a formal decision to make it so.

## Job Story (JTBD)
When I'm a new product feature is launching monday, I want to publish and update content quickly without waiting on a developer for every change, so I can preview content accurately before publishing it to the live site.

## Success Signal
Two things you'd notice: they reference contentful in conversation without being asked, and they've built workflows on top of it that weren't in the original plan. Publish and update content quickly without waiting on a developer for every change is consistent and expanding. They're now focused on preview content accurately before publishing it to the live site — a sign the basics are solved.

## Churn Trigger
It's not one thing — it's the accumulation. Preview environments that show what the API returns, not what the site actually renders that they've reported, worked around, and accepted. Then a competitor demo shows the same workflow without the friction, and the sunk cost argument collapses. Their worldview — content should move at the speed of business, not at the speed of developer availability — makes them unwilling to compromise once a better option is visible.

## Composability Notes
Pairs with `webflow-primary-user` to compare headless CMS vs. visual CMS philosophy for the same content manager profile.
Contrast with `wordpress-power-user` for the traditional vs. headless CMS migration decision.
Use with `figma-primary-user` for the design-to-content publishing workflow on campaign launches.
