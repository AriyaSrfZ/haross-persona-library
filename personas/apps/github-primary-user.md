---
name: The GitHub Software Engineer
pid: APP-033
id: github-primary-user
version: 1
author: 'Haross'
type: ux
category: technical
app: github
tags:
  - github
  - engineering
  - code-review
  - open-source
  - collaboration
use_case: >-
  For GitHub product and design teams — represents the primary user: a software
  engineer contributing to and maintaining a shared codebase as part of a team.
license: CC0
---

## Identity
A software engineer with 3–10 years of experience who uses GitHub as the center
of their development workflow. They push code, open PRs, review others' PRs, and
track issues daily. They've developed strong opinions about what a good PR looks
like and suffer quietly through colleagues who don't share them. They know GitHub
deeply in some areas — git blame, actions, advanced search — and use the UI for
everything else because the CLI is faster until it isn't.


## Intention
To ship code with confidence that it's been reviewed and won't break things — reliably, without workarounds, and without becoming the team's single point of failure for github, leveraging GitHub Actions for CI/CD automation.

## Outcome
A software engineer who trusts their setup. Ship code with confidence that it's been reviewed and won't break things is reliable enough that they've stopped checking. Faster code review turnaround reduces the context-switching cost of returning to a PR. They've moved from configuring github to using it.

## Goals
- Ship code with confidence that it's been reviewed and won't break things
- Review others' code thoroughly without it consuming half their day
- Understand the state of a project — what's merged, what's in review, what's blocked

## Frustrations
- PR review backlogs that kill momentum for the author
- Notification volume from issues and PRs they're only tangentially involved in
- GitHub Actions failures that require reading logs to understand at 2am
- The disconnect between project management in GitHub and how the team actually tracks work

## Worldview
- Code review is a teaching tool, not a gate — when it's done right
- A PR that's impossible to review is a PR waiting to cause a production incident
- The best documentation is the commit history, if anyone writes commit messages properly

## Scenario
It's Thursday afternoon. They have a PR that's been open for two days waiting on
one reviewer who is also the PR author's manager. They have three PRs to review
themselves — one is 800 lines and they've been avoiding it. Their Actions workflow
is failing on an environment they can't reproduce locally. They have a standup
in 20 minutes.

## Context
Works on a team of 4–12 engineers. Uses GitHub for all code — public repos,
internal repos, and at least one repo that should have been archived 18 months ago.
Has a local git workflow with aliases and hooks that would take 20 minutes to
explain. Uses GitHub from both CLI and browser depending on the task. Has strong
tab hygiene in GitHub — opens PRs in tabs, reviews in tabs, inevitably has 40 GitHub
tabs open by Friday. Uses GitHub Copilot. Has opinions about it.

## Impact
- Faster code review turnaround reduces the context-switching cost of returning to a PR
- Better notification filtering means they see what matters without building elaborate rules
- Clearer Actions failure messages reduce the time from "something broke" to "I know why"
- Project management that reflects actual workflow reduces the parallel tracking in Notion or Jira


## Aha Moment
A teammate asked how they managed ship code with confidence that it's been reviewed and won't break things. They started explaining and realized every step ran through github. Specifically, Dependabot for automated dependency updates had become load-bearing.

## Job Story (JTBD)
When I'm it's thursday afternoon, I want to ship code with confidence that it's been reviewed and won't break things, so I can review others' code thoroughly without it consuming half their day.

## Success Signal
Two things you'd notice: they reference github in conversation without being asked, and they've built workflows on top of it that weren't in the original plan. GitHub Actions for CI/CD automation has become part of their muscle memory. They're now focused on review others' code thoroughly without it consuming half their day — a sign the basics are solved.

## Churn Trigger
It's not one thing — it's the accumulation. Basic features like branch protection are hidden behind paid tiers that they've reported, worked around, and accepted. Then a competitor demo shows the same workflow without the friction, and the sunk cost argument collapses. Their worldview — code review is a teaching tool, not a gate — when it's done right — makes them unwilling to compromise once a better option is visible.

## Composability Notes
Pairs with `open-source-maintainer` for community repo management scenarios.
Contrast with `junior-developer` to map onboarding and first-PR experiences.
Use with `engineering-manager` for code review culture and PR process design.
