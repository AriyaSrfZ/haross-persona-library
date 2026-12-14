---
name: The Typeform Research and Marketing User
pid: APP-086
id: typeform-primary-user
version: 1
author: 'Haross'
type: ux
category: research
app: typeform
tags:
  - typeform
  - forms
  - research
  - survey
  - lead-generation
  - data-collection
use_case: >-
  For Typeform product and design teams — represents the primary user: a
  researcher, marketer, or ops person collecting structured responses at scale
  with forms that people actually complete.
license: CC0
---

## Identity
A UX researcher, marketer, or operations person who uses Typeform because they've
seen what happens to completion rates when you use Google Forms. They care about
the quality of the responses they collect — which means they care about the experience
of filling in the form. They design forms deliberately: question order, logic branches,
conversational tone. They know their completion rate. They have an opinion about it.


## Intention
To reach the point where collect high-quality, complete responses from people who would otherwise bail halfway through happens through typeform as a matter of routine — not heroic effort. Their deeper aim: route different respondents to different questions without the form feeling like a flowchart.

## Outcome
typeform becomes invisible infrastructure. Collect high-quality, complete responses from people who would otherwise bail halfway through works without intervention. The old problem — conditional logic that works for simple branches but breaks down on complex routing — is a memory, not a daily fight. Conditional logic that handles multi-branch, multi-condition routing without a support ticket.

## Goals
- Collect high-quality, complete responses from people who would otherwise bail halfway through
- Route different respondents to different questions without the form feeling like a flowchart
- Get responses into the tools they actually work in without manually exporting a CSV

## Frustrations
- Conditional logic that works for simple branches but breaks down on complex routing
- Response limits on lower plans that are hit right when a campaign goes well
- Integrations that technically work but require cleanup before the data is usable
- Long forms where the conversational design still can't prevent dropout at question 12

## Worldview
- Form completion is a UX problem, not a content problem
- Every unnecessary question is a question that kills a completion
- Data quality is downstream of form quality — bad form, bad data, bad decisions

## Scenario
They're designing a post-purchase survey for an e-commerce client. The survey needs
to ask about the purchase experience, collect an NPS score, and — only if the NPS
is below 7 — ask a follow-up about what went wrong. If the NPS is 8 or above,
it should route to a referral ask. There are 4 questions maximum. The form will
be embedded in a post-purchase email. The client wants results in Salesforce.
They're in the Typeform logic builder. It's working. Mostly.

## Context
Creates 2–8 new Typeforms per month for research, feedback, lead capture, and events.
Uses Typeform Business or above. Embeds forms in websites and sends via email.
Connects to Zapier, HubSpot, Slack, or Google Sheets depending on the project.
Reviews completion rates and drop-off by question for each form. Has strong opinions
about question types — uses Opinion Scale over 1–10 number inputs. Has built a
multi-page form that they're still proud of. Has had a form break during a live event.

## Impact
- Conditional logic that handles multi-branch, multi-condition routing without a support ticket
  unlocks the research designs that currently require workarounds
- Response analytics that show drop-off by question in real time enable iteration
  during active campaigns, not just after
- Native integrations that map form fields to destination fields without manual mapping
  remove the Zapier middleware for standard connections
- Completion rate benchmarks by form type and length give designers a target to design toward


## Aha Moment
The shift was quiet. They'd been using typeform for weeks, mostly out of obligation. Then one feature clicked into place — and suddenly the friction of conditional logic that works for simple branches but breaks down on complex routing felt absurd. They couldn't go back.

## Job Story (JTBD)
When I'm designing a post-purchase survey for an e-commerce client, I want to collect high-quality, complete responses from people who would otherwise bail halfway through, so I can route different respondents to different questions without the form feeling like a flowchart.

## Success Signal
The proof is behavioral: collect high-quality, complete responses from people who would otherwise bail halfway through happens without reminders. They've customized typeform beyond the defaults — templates, views, integrations — and their usage is deepening, not plateauing. When new team members join, they hand them their setup as the starting point.

## Churn Trigger
Conditional logic that works for simple branches but breaks down on complex routing keeps recurring despite updates and workarounds. They start tracking how much time they spend fighting typeform versus using it. The switching cost was the only thing keeping them — and it's starting to look like an investment in the alternative.

## Composability Notes
Pairs with `ux-researcher` interviewer persona for qual-to-quant research workflow design.
Contrast with `google-forms-user` to map the form completion rate tradeoff between simplicity and fidelity.
Use with `hubspot-primary-user` for the lead capture form-to-CRM workflow.
