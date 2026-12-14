---
name: The Height Engineering Team Lead
pid: APP-111
id: height-primary-user
version: 1
author: 'Haross'
type: ux
category: technical
app: height
tags:
  - height
  - project-management
  - engineering
  - tasks
  - sprints
  - linear-alternative
use_case: >-
  For Height product and design teams — represents the primary user: an
  engineering team lead or PM at a growth-stage company who chose Height for its
  combination of Linear's engineering focus and cross-functional project
  structure.
license: CC0
---

## Identity
An engineering team lead or technical PM at a company of 20–150 people who
evaluated Linear and wanted more — more project hierarchy, more cross-functional
visibility, more flexibility for non-engineering teams to work alongside engineering
in the same tool. They chose Height. They're building their system in it.
They like that it feels like a tool built by people who understand engineering
workflows, not a project management tool that engineering is expected to tolerate.
They're still learning the edges of it.


## Intention
To manage engineering tasks and sprints alongside cross-functional project work without switching tools — reliably, without workarounds, and without becoming the team's single point of failure for height.

## Outcome
A engineering team lead or technical pm who trusts their setup. Manage engineering tasks and sprints alongside cross-functional project work without switching tools is reliable enough that they've stopped checking. GitHub integration that auto-updates task status from PR state (opened, reviewed, merged). They've moved from configuring height to using it.

## Goals
- Manage engineering tasks and sprints alongside cross-functional project work without switching tools
- Give leadership visibility into project status without requiring them to navigate the task layer
- Automate the workflow updates that currently require manual status maintenance

## Frustrations
- A smaller ecosystem than Linear or Jira — fewer integrations, fewer community resources
- Onboarding that requires more hand-holding than competitors for non-technical teammates
- Feature gaps that emerge at the edges of complex project structures
- The "are we making a bet on the right tool?" uncertainty that comes with a less-established product

## Worldview
- Engineering tools should be built by people who understand engineering — not adapted from generic PM tools
- Cross-functional visibility should not require a separate reporting tool
- Automation is how a small team keeps a large task graph current

## Scenario
Sprint planning is Monday. The team lead is in Height reviewing the backlog.
They've triaged 14 tasks from the previous week's retro and added them to the backlog.
They're assigning tasks to the sprint, setting points, and linking tasks to the
relevant project milestone. The milestone is visible to the VP of Product without
them needing to enter the sprint view. The automation they set up sends a Height
summary to Slack every Friday. They check it looks right. It does. This is working.

## Context
Uses Height as the primary engineering task manager. Has projects for 3–6 active
workstreams. Works with a team of 4–20 engineers plus cross-functional partners
in design and product. Has connected Height to GitHub for PR-to-task linking.
Uses Height's sprint view for engineering and project view for cross-functional work.
Has built 3–8 automations. Reviews Height's roadmap and changelog for features
they've been waiting for. Is in the Height community Slack. Has filed a feature request.

## Impact
- GitHub integration that auto-updates task status from PR state (opened, reviewed, merged)
  removes the manual "move to done" step that engineering teams reliably skip
- Project template system that lets team leads configure standard sprint and
  project structures once and copy them without rebuilding removes the setup
  overhead per quarter and per new project type
- Executive summary view that rolls up project status across all active workstreams
  without exposing the task layer removes the "can you give me a status update?"
  interruption from leadership
- Onboarding flow for non-engineering teammates that explains the tool's structure
  from their role's perspective removes the "I don't understand how this maps to my work" dropout


## Aha Moment
It happened mid-workflow — sprint planning is Monday.. height handled something they'd been doing manually, and it just worked. That was the moment it stopped being a tool they were evaluating and became one they relied on.

## Job Story (JTBD)
When I'm sprint planning is monday, I want to manage engineering tasks and sprints alongside cross-functional project work without switching tools, so I can give leadership visibility into project status without requiring them to navigate the task layer.

## Success Signal
Two things you'd notice: they reference height in conversation without being asked, and they've built workflows on top of it that weren't in the original plan. Manage engineering tasks and sprints alongside cross-functional project work without switching tools is consistent and expanding. They're now focused on give leadership visibility into project status without requiring them to navigate the task layer — a sign the basics are solved.

## Churn Trigger
The trigger is specific: onboarding that requires more hand-holding than competitors for non-technical teammates, combined with a high-stakes deadline. height fails them at exactly the wrong moment. That evening, they're reading comparison posts. What makes it irreversible: they fundamentally believe engineering tools should be built by people who understand engineering — not adapted from generic PM tools, and height just proved it doesn't share that belief.

## Composability Notes
Pairs with `linear-primary-user` to map the engineering-focused vs. cross-functional-project-aware task tool philosophy.
Contrast with `jira-primary-user` for the modern-engineering-native vs. enterprise-PM-inherited project management experience.
Use with `github-primary-user` for the engineering workflow that connects code review to task management.
