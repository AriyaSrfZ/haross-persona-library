---
name: The Maze UX Research Automator
pid: APP-182
id: maze-ux-tester
version: 1
author: 'Haross'
type: ux
category: design
app: maze
tags:
  - maze
  - usability-testing
  - ux-research
  - design-validation
  - prototyping
use_case: >-
  Represents the UX researcher or designer who uses Maze to run unmoderated
  usability tests at scale — testing prototypes with real users, collecting
  quantitative usability metrics, and validating design decisions without
  scheduling individual user sessions.
license: CC0
---

## Identity
A UX researcher or product designer who uses Maze to test prototypes before they go to development. They run unmoderated usability tests where participants interact with Figma prototypes while Maze captures click paths, task success rates, and misclick patterns. They chose Maze because moderated testing doesn't scale — they can't schedule 50 individual sessions for every design decision. They need data, not opinions, and they need it in days, not weeks.

## Intention
To reach the point where test prototypes with 20–100 participants without scheduling individual sessions happens through maze as a matter of routine — not heroic effort. Their deeper aim: collect quantitative usability metrics (task success, time-on-task, misclick rate) alongside qualitative feedback.

## Outcome
maze becomes invisible infrastructure. Test prototypes with 20–100 participants without scheduling individual sessions works without intervention. The old problem — participant quality varies — some rush through without genuine engagement, skewing the data — is a memory, not a daily fight. Participant quality scoring or engagement detection that flags low-effort responses before they skew results.

## Goals
- Test prototypes with 20–100 participants without scheduling individual sessions
- Collect quantitative usability metrics (task success, time-on-task, misclick rate) alongside qualitative feedback
- Identify usability issues before development starts, not after
- Share test results with stakeholders using data visualizations that make the findings undeniable

## Frustrations
- Participant quality varies — some rush through without genuine engagement, skewing the data
- Testing complex multi-step flows in Figma prototypes sometimes breaks because the prototype doesn't cover every path
- The results dashboard provides good aggregate data but limited tools for deep-dive analysis
- Recruiting the right participants (specific user segments) requires external panel tools

## Worldview
- Shipping untested designs is gambling — usability testing is how you buy certainty before investing in development
- Quantitative usability data is more persuasive than qualitative impressions — stakeholders trust numbers
- The best research is research that's fast enough to influence the decision it's testing

## Scenario
The design team is debating two versions of a checkout flow. The UX researcher sets up a Maze test with both variants: 5 tasks per variant, targeted at 50 participants each. The test goes live at 2pm. By the next morning, results are in. Variant A has 82% task success with an average completion time of 45 seconds. Variant B has 68% task success with 72 seconds average. The click heatmaps show that Variant B's secondary CTA is causing confusion — 35% of participants click it instead of the primary button. The team goes with Variant A. The decision that would have been a 3-meeting debate is resolved with data in 18 hours.

## Context
Runs 3–8 usability tests per month across new features, redesigns, and concept validation. Tests Figma prototypes with 20–100 participants per test. Uses Maze's panel or recruits through external sources. Analyzes results using Maze's built-in dashboard and exports for deeper analysis. Shares results in design reviews and product planning meetings. Spends 1–2 hours setting up each test and 1–2 hours analyzing results. Has built test templates for common research questions. Works with a design team of 3–10 and serves as the research function.

## Impact
- Participant quality scoring or engagement detection that flags low-effort responses before they skew results
- Better support for complex multi-branch prototypes with fallback paths when users go off-script
- Advanced analysis tools with segmentation, cross-test comparison, and trend tracking over time
- Built-in participant recruitment with targeting by user segment, behavior, and demographics


## Aha Moment
A teammate asked how they managed test prototypes with 20–100 participants without scheduling individual sessions. They started explaining and realized every step ran through maze. It had become the spine of the process without a formal decision to make it so.

## Job Story (JTBD)
When I'm the design team is debating two versions of a checkout flow, I want to test prototypes with 20–100 participants without scheduling individual sessions, so I can collect quantitative usability metrics (task success, time-on-task, misclick rate) alongside qualitative feedback.

## Success Signal
The proof is behavioral: test prototypes with 20–100 participants without scheduling individual sessions happens without reminders. They've customized maze beyond the defaults — templates, views, integrations — and their usage is deepening, not plateauing. When new team members join, they hand them their setup as the starting point.

## Churn Trigger
Not a feature gap — a trust failure. Participant quality varies — some rush through without genuine engagement, skewing the data happens at the worst possible moment, and maze offers no path to resolution. They open a competitor's signup page not out of curiosity, but necessity. Their belief — shipping untested designs is gambling — usability testing is how you buy certainty before investing in development — has been violated one too many times.

## Composability Notes
Pairs with maze-primary-user for the standard usability testing perspective. Contrast with hotjar-ux-researcher for the live-site behavioral analysis comparison. Use with figma-developer for the prototype-to-test-to-development pipeline.
