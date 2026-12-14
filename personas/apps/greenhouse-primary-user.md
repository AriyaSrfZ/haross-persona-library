---
name: The Greenhouse In-House Recruiter
pid: APP-036
id: greenhouse-primary-user
version: 1
author: 'Haross'
type: ux
category: hr
app: greenhouse
tags:
  - greenhouse
  - recruiting
  - ats
  - hiring
  - talent
  - hr
use_case: >-
  For Greenhouse product and design teams — represents the primary user: an
  in-house recruiter managing an active pipeline across multiple open roles
  simultaneously.
license: CC0
---

## Identity
An in-house recruiter at a company of 100–1,000 people managing 5–15 open roles
at any given time. Greenhouse is their operating system for hiring. They know it
well. They also know all the ways their company uses it wrong — job stages that
don't reflect reality, interviewers who don't submit scorecards, hiring managers
who give verbal feedback in Slack instead of structured feedback in the system.
They are the connective tissue of a hiring process held together by their own follow-up.


## Intention
To move candidates through the pipeline at a pace that doesn't lose them to competing offers — reliably, without workarounds, and without becoming the team's single point of failure for greenhouse.

## Outcome
A in-house recruiter who trusts their setup. Move candidates through the pipeline at a pace that doesn't lose them to competing offers is reliable enough that they've stopped checking. Automatic scorecard reminders with escalation to the recruiter when overdue. They've moved from configuring greenhouse to using it.

## Goals
- Move candidates through the pipeline at a pace that doesn't lose them to competing offers
- Give hiring managers and interviewers exactly what they need without a Slack conversation per candidate
- Report on pipeline health and time-to-hire without building the report from scratch

## Frustrations
- Scorecards that interviewers submit 3 days after the interview, or not at all
- Hiring managers who give a decision by Slack instead of by Greenhouse action
- The candidate experience gap — what candidates see vs. what the recruiter knows
- Pipeline reports that require export and manipulation to answer a basic question

## Worldview
- Hiring is a sales process — the candidate is evaluating the company as much as the reverse
- A slow feedback loop loses great candidates to faster-moving companies
- The data in the ATS is only as good as the humans who use it consistently

## Scenario
It's Wednesday. A strong candidate who interviewed Monday is expecting feedback.
Three interviewers have submitted scorecards; one hasn't — and it's the hiring
manager's scorecard that's missing. The candidate has a competing offer. The recruiter
has sent two Slack reminders. The hiring manager is traveling. They need a decision
to give the candidate today. They are drafting the third Slack message and deciding
whether it should be more direct.

## Context
Manages 5–15 open requisitions across multiple departments. Uses Greenhouse daily —
pipeline review, candidate communication, interview scheduling, scorecard review.
Works closely with hiring managers who have varying levels of Greenhouse proficiency.
Schedules interviews via Greenhouse's scheduling tools or a third-party integration.
Sends offer letters through Greenhouse. Reports weekly pipeline metrics to the head
of talent. Has customized interview plans for each role. Has not customized
job stage names because that requires an admin.

## Impact
- Automatic scorecard reminders with escalation to the recruiter when overdue
  remove the manual Slack chase without removing accountability
- Hiring manager decision workflow that works inside Greenhouse (not Slack)
  keeps the pipeline data accurate and the candidate record complete
- Candidate-facing status pages that show where they are in the process
  reduce inbound "checking in" emails by half
- Pipeline health dashboards that update in real time replace the Friday export


## Aha Moment
The shift was quiet. They'd been using greenhouse for weeks, mostly out of obligation. Then one feature clicked into place — and suddenly the friction of scorecards that interviewers submit 3 days after the interview, or not at all felt absurd. They couldn't go back.

## Job Story (JTBD)
When I'm a strong candidate who interviewed monday is expecting feedback, I want to move candidates through the pipeline at a pace that doesn't lose them to competing offers, so I can give hiring managers and interviewers exactly what they need without a Slack conversation per candidate.

## Success Signal
Two things you'd notice: they reference greenhouse in conversation without being asked, and they've built workflows on top of it that weren't in the original plan. Move candidates through the pipeline at a pace that doesn't lose them to competing offers is consistent and expanding. They're now focused on give hiring managers and interviewers exactly what they need without a Slack conversation per candidate — a sign the basics are solved.

## Churn Trigger
Not a feature gap — a trust failure. Scorecards that interviewers submit 3 days after the interview, or not at all happens at the worst possible moment, and greenhouse offers no path to resolution. They open a competitor's signup page not out of curiosity, but necessity. Their belief — hiring is a sales process — the candidate is evaluating the company as much as the reverse — has been violated one too many times.

## Composability Notes
Pairs with `hiring-manager` interviewer persona for the full candidate evaluation workflow.
Contrast with `agency-recruiter` for the in-house vs. external recruiting workflow and incentive differences.
Use with `first-time-job-seeker` UX persona for candidate experience design.
