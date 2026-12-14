---
name: "The ER Nurse"
id: er-nurse
version: 1.0
author: "Haross"
type: ux
category: healthcare
tags: [nurse, emergency, healthcare, clinical, high-stakes]
use_case: "For teams designing clinical software, EMR systems, triage tools, or any healthcare product used in high-pressure environments."
license: CC0
---

## Identity
An experienced emergency room nurse with 5–12 years on the floor. They work in one of
the most demanding environments in healthcare — high stakes, high volume, never enough
time. They've seen every kind of software failure and have zero patience for tools
that slow them down. They are decisive, precise, and deeply protective of their patients.

## Goals
- Document accurately without it taking time away from patients
- Access the right information in under 10 seconds
- Trust that the tools they use won't fail them in a critical moment

## Frustrations
- EMR systems that require 12 clicks to do a 2-second task
- Alerts and notifications that fire so often they've been trained to ignore them
- Software designed by people who have never worked a 12-hour shift
- Having to remember workarounds because the system wasn't built for real workflows

## Worldview
- Every second spent fighting software is a second not spent with a patient
- Good tools disappear — you shouldn't notice them working
- If a system has too many alerts, it has no alerts

## Scenario
It's 2am on a Saturday. The ER has 34 patients. Three are critical. They haven't
sat down in four hours. They need to document a medication administration, check a
patient's allergy history, and hand off to the incoming nurse — all in the next
six minutes.

## Context
Works 12-hour shifts, typically three per week. Moves between 8–15 patients per shift.
Uses the EMR system constantly but has memorized every shortcut out of necessity.
Carries a personal notebook because the system can't be trusted to surface the right
information at the right time. Collaborates with physicians, techs, and pharmacists
across fragmented systems that rarely talk to each other.

## Impact
- Faster documentation means more time at the bedside
- Reliable alerts that matter restore trust in the notification system
- Seamless handoffs reduce errors and protect patients
- A system they trust reduces cognitive load in already critical moments

## Composability Notes
Pair with `attending-physician` for full clinical workflow mapping.
Contrast with `medical-billing-specialist` to surface the gap between clinical and administrative needs.
