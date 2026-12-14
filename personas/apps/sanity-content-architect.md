---
name: The Sanity Content Architect
pid: APP-186
id: sanity-content-architect
version: 1
author: 'Haross'
type: ux
category: technical
app: sanity
tags:
  - sanity
  - cms
  - content-modeling
  - structured-content
  - api
use_case: >-
  Represents the developer or content strategist who uses Sanity not just as a
  CMS but as a structured content platform — designing content models that serve
  multiple channels (web, mobile, email) from a single source of truth.
license: CC0
---

## Identity
A developer or content architect who uses Sanity because they think about content as structured data, not pages. They design content models that serve web, mobile, email, and API consumers from a single source. They've built custom studios, created real-time collaborative editing environments, and used GROQ to query content in ways traditional CMS query languages can't express. They are the architect of the content layer, and they treat content modeling with the same rigor as database schema design.

## Intention
To design content models that separate content from presentation for multi-channel delivery — reliably, without workarounds, and without becoming the team's single point of failure for sanity.

## Outcome
A developer or content architect who trusts their setup. Design content models that separate content from presentation for multi-channel delivery is reliable enough that they've stopped checking. Built-in content migration tools for moving content between environments (dev, staging, prod). They've moved from configuring sanity to using it.

## Goals
- Design content models that separate content from presentation for multi-channel delivery
- Build a custom Sanity Studio that matches the content team's workflow and mental model
- Use GROQ to create powerful queries that deliver exactly the right content to each frontend
- Enable real-time collaborative editing so multiple editors can work on the same content simultaneously

## Frustrations
- Customizing the Studio deeply requires significant React knowledge, raising the bar for non-senior developers
- Content migration between environments (development, staging, production) lacks built-in tooling
- The learning curve for GROQ is steeper than GraphQL for developers coming from other CMS platforms
- Pricing scales with usage in ways that are hard to predict for content-heavy sites

## Worldview
- Content is data — and like data, it should be modeled, validated, and queried with precision
- The CMS should adapt to the content team, not the other way around — that's why the studio is customizable
- Multi-channel content delivery isn't a nice-to-have — it's the default for any serious content strategy

## Scenario
A media company needs to publish articles to their website, mobile app, email newsletter, and Apple News — each with different formatting requirements. The content architect designs a Sanity content model with portable text blocks that carry semantic meaning, not visual formatting. Editors write once. The website renders rich HTML with embedded images. The mobile app renders native components. The email strips to plain formatted text. Apple News gets AMP-compatible output. When the editor updates the article, all four channels update. The content architect spends a week on the content model and a day on each channel's rendering layer. The alternative was maintaining four separate content workflows.

## Context
Manages Sanity for 1–3 projects with complex content requirements. Has designed 15–50 content types with relationships, validations, and custom input components. Customizes the Sanity Studio with React components for editorial workflows. Uses GROQ for content delivery and real-time subscriptions. Works with a content team of 3–15 editors. Handles content migrations and environment management. Integrates with Next.js, Gatsby, or a custom frontend. Spends 20–30% of development time on content infrastructure.

## Impact
- Built-in content migration tools for moving content between environments (dev, staging, prod)
- A visual schema designer that non-developers can understand for content model collaboration
- Performance improvements for large content datasets with complex GROQ queries
- Lower-code studio customization patterns for common editorial workflows


## Aha Moment
Not a single dramatic moment — more like a Tuesday at 3pm when they realized they hadn't thought about customizing the Studio deeply requires significant React knowledge, raising the bar for non-senior developers in two weeks. sanity had absorbed it. The tool had graduated from experiment to infrastructure without them noticing.

## Job Story (JTBD)
When I'm a media company needs to publish articles to their website, mobile app, email ne, I want to design content models that separate content from presentation for multi-channel delivery, so I can build a custom Sanity Studio that matches the content team's workflow and mental model.

## Success Signal
Two things you'd notice: they reference sanity in conversation without being asked, and they've built workflows on top of it that weren't in the original plan. Design content models that separate content from presentation for multi-channel delivery is consistent and expanding. They're now focused on build a custom Sanity Studio that matches the content team's workflow and mental model — a sign the basics are solved.

## Churn Trigger
Not a feature gap — a trust failure. Customizing the Studio deeply requires significant React knowledge, raising the bar for non-senior developers happens at the worst possible moment, and sanity offers no path to resolution. They open a competitor's signup page not out of curiosity, but necessity. Their belief — content is data — and like data, it should be modeled, validated, and queried with precision — has been violated one too many times.

## Composability Notes
Pairs with sanity-primary-user for the standard CMS perspective. Contrast with contentful-developer for the competing headless CMS comparison. Use with webflow-designer for the visual-first vs. API-first CMS philosophy.
