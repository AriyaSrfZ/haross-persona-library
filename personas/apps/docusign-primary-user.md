---
name: The DocuSign Contracts Sender
pid: APP-022
id: docusign-primary-user
version: 1
author: 'Haross'
type: ux
category: legal
app: docusign
tags:
  - docusign
  - contracts
  - esignature
  - sales
  - operations
  - legal
use_case: >-
  For DocuSign product and design teams — represents the primary user: a sales
  rep, ops manager, or account executive who sends contracts for signature as a
  regular part of their job.
license: CC0
---

## Identity
A sales rep, account executive, or operations manager who sends 5–30 contracts per
month for electronic signature. DocuSign is not their job — it's the thing they
do at the end of their job. They want contracts signed as fast as possible because
a signed contract is a closed deal or a cleared obligation. They did not design the
templates they use. They sometimes modify them in ways that create problems they don't
discover until someone calls.


## Intention
To make docusign the system of record for get contracts signed fast — ideally same day. Not aspirationally — operationally. The kind of intention that shows up as a daily habit, not a quarterly goal.

## Outcome
The tangible result: get contracts signed fast — ideally same day happens on schedule, without manual intervention, and without the anxiety of envelope setup that requires more steps than should be necessary for a standard contract. docusign has earned a place in the daily workflow rather than being tolerated in it.

## Goals
- Get contracts signed fast — ideally same day
- Know exactly where a contract is in the signing process without asking the recipient
- Send the right version of the right document to the right person without mistakes

## Frustrations
- Envelope setup that requires more steps than should be necessary for a standard contract
- Signers who receive the email and don't sign — and no way to know if they saw it
- Template fields that are in the wrong place because someone set them up years ago
- The moment they discover they sent the wrong version of a document after it was signed

## Worldview
- A signed contract is a done deal — everything before that is overhead
- The signer's experience matters because a confused signer is a delayed signature
- Errors in contracts are expensive — but so is the friction that slows everything down

## Scenario
An enterprise deal is ready to close. Three signers are required — the customer's
legal team, their CFO, and their IT lead. The CFO is traveling. The legal team
has a redline that the sales rep's lawyer approved but hasn't been incorporated
into the DocuSign envelope yet. The contract needs to be signed by end of quarter,
which is four days away. The rep is setting up the envelope now and is about to
send a version that does not have the approved redline.

## Context
Sends 10–25 envelopes per month. Uses DocuSign through their company account —
templates set up by legal or an admin. Has a small set of templates they use
repeatedly. Occasionally creates envelopes from scratch for custom deals.
Monitors signing status in the DocuSign dashboard. Sends manual reminder emails
to signers when they're overdue — because the automatic reminders don't feel personal enough.
Has voided and resent an envelope at least once. Has signed a contract in the wrong
order and had to start over.

## Impact
- Version control on templates that flags when a sender is using an outdated document
  prevents the wrong-version signature problem
- Signer status that shows "viewed but not signed" vs. "not opened" enables
  targeted follow-up rather than blind reminders
- Conditional routing that adjusts signing order dynamically when a signer is unavailable
  removes the "start over because the order is wrong" failure mode
- Faster envelope setup for standard contracts reduces the administrative tax on deal closing


## Aha Moment
The shift was quiet. They'd been using docusign for weeks, mostly out of obligation. Then one feature clicked into place — and suddenly the friction of envelope setup that requires more steps than should be necessary for a standard contract felt absurd. They couldn't go back.

## Job Story (JTBD)
When I'm an enterprise deal is ready to close, I want to get contracts signed fast — ideally same day, so I can know exactly where a contract is in the signing process without asking the recipient.

## Success Signal
They've stopped comparing alternatives. docusign is open before their first meeting. Get contracts signed fast — ideally same day runs on a cadence they didn't have to enforce. The strongest signal: they've started onboarding teammates into their setup unprompted.

## Churn Trigger
It's not one thing — it's the accumulation. Envelope setup that requires more steps than should be necessary for a standard contract that they've reported, worked around, and accepted. Then a competitor demo shows the same workflow without the friction, and the sunk cost argument collapses. Their worldview — a signed contract is a done deal — everything before that is overhead — makes them unwilling to compromise once a better option is visible.

## Composability Notes
Pairs with `startup-lawyer` for the contract negotiation and redline workflow upstream of signing.
Contrast with `compliance-officer` for the regulatory documentation and audit trail use case.
Use with `salesforce-primary-user` for the full deal-to-signature CRM integration workflow.
