---
name: The Jira-Burdened PM
pid: APP-041
id: jira-primary-user
version: 1
author: 'Haross'
type: ux
category: technical
app: jira
tags:
  - jira
  - project-management
  - agile
  - sprint
  - engineering
use_case: >-
  For Jira product and design teams — represents the primary user: a PM or
  engineering lead managing sprints for a software team in a company with too
  many Jira projects.
license: CC0
---

## Identity
A product manager or engineering team lead at a software company who runs sprints
in Jira. They did not set up the Jira instance they work in — it was configured
by someone who left 18 months ago, and the workflow has accumulated technical debt
as surely as the codebase has. They know what they need Jira to do. Getting it to
do that is a separate problem.


## Intention
To reach the point where know at a glance what's in progress, what's blocked, and what's at risk — without a meeting happens through jira as a matter of routine — not heroic effort. Their deeper aim: run sprint ceremonies that don't require 20 minutes of Jira housekeeping first.

## Outcome
jira becomes invisible infrastructure. Know at a glance what's in progress, what's blocked, and what's at risk — without a meeting works without intervention. The old problem — ticket statuses that don't map to how engineering actually works — is a memory, not a daily fight. Boards that reflect reality without manual cleanup before every ceremony save 45 minutes per sprint.

## Goals
- Know at a glance what's in progress, what's blocked, and what's at risk — without a meeting
- Run sprint ceremonies that don't require 20 minutes of Jira housekeeping first
- Give stakeholders visibility into progress without exporting a spreadsheet every week

## Frustrations
- Ticket statuses that don't map to how engineering actually works
- Searching for tickets by description when they only remember what it was about
- Estimation that the team doesn't trust and leadership takes literally
- The gap between Jira's view of the sprint and what's actually happening

## Worldview
- Project management should serve the team, not the other way around
- Any system engineers have to be repeatedly reminded to use is the wrong system
- Velocity as a metric tells you about the past; the backlog tells you about the future

## Scenario
It's Monday morning before sprint planning. The board has 11 tickets in "In Progress"
from the sprint that technically ended Friday. Three of them are done — the engineers
just didn't update them. Two are genuinely stuck and nobody told them. Six need to
be carried over. Sprint planning starts in 45 minutes and the board doesn't reflect
reality. They are manually updating tickets right now.

## Context
Manages a team of 5–12 engineers across a 2-week sprint cycle. Spends 60–90 minutes
per day in Jira. Also works in Confluence, Slack, and at least one Google Doc that
should have been a Jira ticket. Has tried three different board configurations in
the past year. Has a filter saved called "Actually Important" that they built themselves.
Attends a Jira admin when something breaks. Considers their admin a minor deity.

## Impact
- Boards that reflect reality without manual cleanup before every ceremony save 45 minutes per sprint
- Better search across ticket history means less time asking engineers "what was that ticket?"
- Stakeholder dashboards that update automatically eliminate the Friday reporting tax
- Clearer blocked/at-risk signals surface problems before they become sprint failures


## Aha Moment
Not a single dramatic moment — more like a Tuesday at 3pm when they realized they hadn't thought about ticket statuses that don't map to how engineering actually works in two weeks. jira had absorbed it. The first time a JQL query surfaced exactly the cross-team blockers they'd been tracking in spreadsheets.

## Job Story (JTBD)
When I'm it's monday morning before sprint planning, I want to know at a glance what's in progress, what's blocked, and what's at risk — without a meeting, so I can run sprint ceremonies that don't require 20 minutes of Jira housekeeping first.

## Success Signal
The proof is behavioral: know at a glance what's in progress, what's blocked, and what's at risk — without a meeting happens without reminders. They've customized jira beyond the defaults — especially cross-project issue linking and dependency tracking — and their usage is deepening, not plateauing. JQL queries are bookmarked and shared across the team for recurring reports.

## Churn Trigger
The trigger is specific: searching for tickets by description when they only remember what it was about, combined with a high-stakes deadline. jira fails them at exactly the wrong moment. The new UI redesign broke their team's muscle memory and offered no clear improvement. What makes it irreversible: they fundamentally believe project management should serve the team, not the other way around, and jira just proved it doesn't share that belief.

## Composability Notes
Pairs with `software-engineer` to map the gap between ticket creation and actual development workflow.
Contrast with `linear-user` to surface why newer tools are winning the sprint management segment.
Use with `engineering-manager` for planning ceremony design and sprint health metrics.
