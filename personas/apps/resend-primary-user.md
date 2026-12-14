---
name: The Resend Transactional Email Developer
pid: APP-068
id: resend-primary-user
version: 1
author: 'Haross'
type: ux
category: technical
app: resend
tags:
  - resend
  - email
  - transactional
  - developer
  - api
  - react-email
use_case: >-
  For Resend product and design teams — represents the primary user: a developer
  sending transactional email from their application who wants an email API that
  feels like it was built for developers, not for marketers.
license: CC0
---

## Identity
A full-stack or backend developer who needs to send transactional emails —
password resets, welcome emails, order confirmations, notifications — from their
application. They chose Resend because the developer experience felt like it
was designed for someone who writes code, not someone who uses a drag-and-drop
email builder. They write their email templates in React. The API is simple enough
that they memorized it. They are not thinking about email infrastructure. They are
thinking about their product.


## Intention
To reach the point where send transactional email with an API that requires no ceremony to call happens through resend as a matter of routine — not heroic effort. Their deeper aim: build email templates that look consistent with the rest of their product design.

## Outcome
resend becomes invisible infrastructure. Send transactional email with an API that requires no ceremony to call works without intervention. The old problem — deliverability issues on shared sending infrastructure that they can't diagnose — is a memory, not a daily fight. Per-recipient delivery logs searchable by email address remove the dashboard-to-support-ticket.

## Goals
- Send transactional email with an API that requires no ceremony to call
- Build email templates that look consistent with the rest of their product design
- Know when an email was delivered, bounced, or opened without building a logging system

## Frustrations
- Deliverability issues on shared sending infrastructure that they can't diagnose
  or control without moving to a dedicated IP — which requires volume they don't have yet
- React Email components that don't render consistently across email clients
  despite the framework's promises
- The gap between the Resend dashboard visibility and what they need to debug
  a specific user's email delivery problem
- Domain verification requirements that require DNS access they need to request
  from IT or a platform team

## Worldview
- Transactional email is product infrastructure — a missed password reset is a blocked user
- An email template should be maintained like code, not like a document in an email tool
- The API surface for sending an email should be smaller than the email itself

## Scenario
A user has filed a support ticket: they signed up but never received the verification email.
The developer needs to determine if the email was sent, whether it was delivered,
and if it was delivered, what happened to it. They're in the Resend dashboard
searching by the user's email address. The log shows the email was sent and delivered.
The user is checking their spam folder. The developer is writing a support reply
with that information. This is the good version of this investigation — it took
under two minutes.

## Context
Uses Resend for transactional email in a Next.js or Node.js application.
Sends 100–50,000 emails per month depending on product activity. Has 3–8 email templates
built with React Email. Has configured a custom sending domain. Reviews the Resend
dashboard when something is wrong — rarely otherwise. Has a webhook configured to
log delivery events to their database. Has considered Postmark or SendGrid;
chose Resend for the developer experience. Thinks about email infrastructure once
every 3 months when deliverability drops for a reason they can't immediately explain.

## Impact
- Per-recipient delivery logs searchable by email address remove the dashboard-to-support-ticket
  lookup friction when investigating user delivery complaints
- React Email rendering previews across major email clients before sending remove
  the "it looked right in development" discovery in production
- Shared vs. dedicated IP recommendations based on sending volume and reputation
  help developers make the infrastructure decision before they're in a deliverability crisis
- Domain verification workflow that generates DNS records and validates them
  automatically reduces the IT dependency for developers who don't control their DNS


## Aha Moment
The shift was quiet. They'd been using resend for weeks, mostly out of obligation. Then one feature clicked into place — and suddenly the friction of deliverability issues on shared sending infrastructure that they can't diagnose felt absurd. They couldn't go back.

## Job Story (JTBD)
When I'm a user has filed a support ticket: they signed up but never received the verific, I want to send transactional email with an API that requires no ceremony to call, so I can build email templates that look consistent with the rest of their product design.

## Success Signal
The proof is behavioral: send transactional email with an API that requires no ceremony to call happens without reminders. They've customized resend beyond the defaults — templates, views, integrations — and their usage is deepening, not plateauing. When new team members join, they hand them their setup as the starting point.

## Churn Trigger
Deliverability issues on shared sending infrastructure that they can't diagnose keeps recurring despite updates and workarounds. They start tracking how much time they spend fighting resend versus using it. The switching cost was the only thing keeping them — and it's starting to look like an investment in the alternative.

## Composability Notes
Pairs with `clerk-primary-user` for the authentication + transactional email developer infrastructure stack.
Contrast with `mailchimp-primary-user` to map the developer-API vs. no-code-UI email tool philosophy.
Use with `supabase-primary-user` for the full indie developer backend stack including email delivery.
