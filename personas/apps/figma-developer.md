---
name: The Figma-to-Code Developer
pid: APP-114
id: figma-developer
version: 1
author: 'Haross'
type: ux
category: technical
app: figma
tags:
  - figma
  - developer
  - dev-mode
  - handoff
  - design-to-code
use_case: >-
  Represents the frontend developer who receives designs in Figma and needs to
  translate them into production code — navigating design tokens, spacing
  values, component specs, and the gap between what was designed and what's
  buildable.
license: CC0
---

## Identity
A frontend or full-stack developer who didn't choose Figma but lives in it three hours a week. They open Figma to inspect designs, grab spacing values, export assets, and try to understand what the designer intended for edge cases that weren't mocked up. They've learned enough about auto-layout to know when a design will be painful to implement. They have opinions about design tokens that the design team doesn't want to hear yet.

## Intention
To extract exact spacing, color, and typography values without guessing — reliably, without workarounds, and without becoming the team's single point of failure for figma, leveraging auto-layout and component variants.

## Outcome
A frontend or full-stack developer who trusts their setup. Extract exact spacing, color, and typography values without guessing is reliable enough that they've stopped checking. Design tokens synced between Figma and code eliminate the translation layer entirely. They've moved from configuring figma to using it.

## Goals
- Extract exact spacing, color, and typography values without guessing
- Understand component states and interactions that aren't explicitly mocked
- Map Figma components to existing code components in the design system
- Reduce back-and-forth with designers on implementation details

## Frustrations
- Designs that look perfect at one screen size but have no responsive behavior defined
- Inconsistent spacing values — is it 16px or 1rem? The design uses both
- Components in Figma that don't map to anything in the codebase
- Dev Mode shows CSS that doesn't match how they actually write styles (Tailwind, styled-components)
- Missing states — what happens on hover? On error? On empty? On loading?

## Worldview
- A design handoff is a contract — if it's ambiguous, both sides lose time
- The best design system is the one where Figma and code speak the same language
- Pixel-perfect is a myth when you're building for 47 screen sizes

## Scenario
A new feature design just landed in Figma. The developer opens Dev Mode and starts inspecting the card component. The spacing says 24px on one side and 28px on the other — probably an accident, but maybe intentional? The component uses a color that's not in the design tokens. There's no mobile breakpoint. They write a comment asking three questions, tag the designer, and context-switch to something else while they wait. This will happen four more times before the feature ships.

## Context
Uses Figma Dev Mode 3–5 times per week for 30–90 minutes per session. Works in a codebase with an existing component library (React, Vue, or similar). Has access to 5–15 Figma files across active projects. Prefers Tailwind or CSS-in-JS over raw CSS. Has tried Figma plugins for code generation and found them 60% useful. Communicates design questions through Figma comments, Slack, or both.

## Impact
- Design tokens synced between Figma and code eliminate the translation layer entirely
- Auto-generated responsive specs for each breakpoint remove the guessing game
- Component mapping that links Figma components to code components saves lookup time
- Required state documentation in Figma (hover, error, empty, loading) prevents missing-state bugs


## Aha Moment
A teammate asked how they managed extract exact spacing, color, and typography values without guessing. They started explaining and realized every step ran through figma. Specifically, real-time multiplayer collaboration had become load-bearing.

## Job Story (JTBD)
When I'm a new feature design just landed in figma, I want to extract exact spacing, color, and typography values without guessing, so I can understand component states and interactions that aren't explicitly mocked.

## Success Signal
Two things you'd notice: they reference figma in conversation without being asked, and they've built workflows on top of it that weren't in the original plan. auto-layout and component variants has become part of their muscle memory. They're now focused on understand component states and interactions that aren't explicitly mocked — a sign the basics are solved.

## Churn Trigger
It's not one thing — it's the accumulation. Billing uses dark patterns — attempting to downgrade creates more seats and additional charges that they've reported, worked around, and accepted. Then a competitor demo shows the same workflow without the friction, and the sunk cost argument collapses. Their worldview — a design handoff is a contract — if it's ambiguous, both sides lose time — makes them unwilling to compromise once a better option is visible.

## Composability Notes
Pairs with figma-primary-user (the designer) to see both sides of the handoff. Contrast with figma-dev-mode for the Dev Mode-specific workflow. Use with storybook-primary-user for the component documentation bridge between design and code.
