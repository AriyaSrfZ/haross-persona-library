---
name: The GitLab DevOps Engineer
pid: APP-145
id: gitlab-devops-engineer
version: 1
author: 'Haross'
type: ux
category: technical
app: gitlab
tags:
  - gitlab
  - devops
  - cicd
  - version-control
  - devsecops
use_case: >-
  Represents the DevOps engineer who uses GitLab as the single platform for the
  entire software delivery lifecycle — source control, CI/CD, security scanning,
  and deployment — and deals with the complexity of making one tool do
  everything.
license: CC0
---

## Identity
A DevOps engineer or platform engineer who chose GitLab because the promise of "one tool for the entire DevOps lifecycle" was too compelling to ignore. They manage the CI/CD pipelines, configure the runners, set up the security scanning, and maintain the deployment workflows. They appreciate that everything lives in one place — no integrating GitHub with CircleCI with Snyk with ArgoCD. But they've also learned that "one tool that does everything" sometimes means "one tool that does everything at 80%."

## Intention
To make gitlab the system of record for maintain CI/CD pipelines that run reliably and complete in under 15 minutes. Not aspirationally — operationally. The kind of intention that shows up as a daily habit, not a quarterly goal.

## Outcome
The tangible result: maintain CI/CD pipelines that run reliably and complete in under 15 minutes happens on schedule, without manual intervention, and without the anxiety of cI pipeline configuration in YAML becomes deeply nested and hard to maintain as complexity grows. gitlab has earned a place in the daily workflow rather than being tolerated in it.

## Goals
- Maintain CI/CD pipelines that run reliably and complete in under 15 minutes
- Implement security scanning (SAST, DAST, dependency scanning) as part of the pipeline, not a separate step
- Manage deployment environments and promotion workflows from staging to production
- Reduce tool sprawl by consolidating capabilities that were previously spread across 5–8 separate tools

## Frustrations
- CI pipeline configuration in YAML becomes deeply nested and hard to maintain as complexity grows
- Runner management and scaling requires more operational overhead than expected
- Some features (like the package registry or the wiki) feel underdeveloped compared to purpose-built alternatives
- Upgrades on self-hosted instances require careful planning and occasionally break custom integrations

## Worldview
- Tool consolidation is worth the trade-off of individual feature depth — context-switching costs more than missing features
- The CI/CD pipeline is the factory floor of software — if it's slow or unreliable, everything else suffers
- Security scanning that happens after the pipeline is theater — it has to be in the pipeline

## Scenario
The DevOps engineer is migrating a team from a GitHub + CircleCI + Snyk stack to GitLab. The migration of repos is straightforward. Recreating the CI pipelines takes a week of YAML wrestling. The security scanning setup reveals vulnerabilities that Snyk had been tracking differently, causing confusion about which findings are new vs. already known. Three weeks in, the pipeline is working, but it's 4 minutes slower than the CircleCI equivalent. The engineer spends another week optimizing caching and parallelism. A month later, the team has one tool instead of three, one access management system, and one audit trail. The DevOps engineer considers it a net win but wouldn't describe the migration as "easy."

## Context
Manages GitLab for a team of 15–80 developers. Maintains 20–100 CI/CD pipelines across multiple projects. Runs 500–5,000 pipeline jobs per day. Manages 5–20 GitLab runners (shared or project-specific). Uses GitLab's security scanning features for compliance requirements. Handles the self-hosted instance updates or manages the cloud configuration. Spends 30–50% of their time on pipeline and infrastructure maintenance. Has strong opinions about YAML.

## Impact
- A visual pipeline editor with validation that catches errors before commit reduces the YAML debugging cycle
- Auto-scaling runner management with cost optimization prevents over-provisioning and under-provisioning
- Security finding deduplication and migration tools make transitions from other scanning tools less confusing
- Pipeline performance benchmarking with optimization suggestions accelerate the "why is CI slow" investigation


## Aha Moment
Not a single dramatic moment — more like a Tuesday at 3pm when they realized they hadn't thought about cI pipeline configuration in YAML becomes deeply nested and hard to maintain as complexity grows in two weeks. gitlab had absorbed it. When security scanning caught a vulnerability in the CI pipeline before it reached production.

## Job Story (JTBD)
When I'm the devops engineer is migrating a team from a github + circleci + snyk stack to, I want to maintain CI/CD pipelines that run reliably and complete in under 15 minutes, so I can implement security scanning (SAST, DAST, dependency scanning) as part of the pipeline, not a separate step.

## Success Signal
They've stopped comparing alternatives. gitlab is open before their first meeting. CI/CD templates are shared across projects — new repos get a working pipeline on day one. The strongest signal: they've started onboarding teammates into their setup unprompted.

## Churn Trigger
Self-hosted instances require significant maintenance and resources. CI pipeline configuration in YAML becomes deeply nested and hard to maintain as complexity grows keeps recurring despite updates and workarounds. Self-hosted maintenance costs exceeded the savings from not using a SaaS platform. The switching cost was the only thing keeping them — and it's starting to look like an investment in the alternative.

## Composability Notes
Pairs with gitlab-primary-user for the standard version control perspective. Contrast with github-open-source-maintainer for the GitHub ecosystem comparison. Use with datadog-sre for the monitoring side of the same deployment pipeline.
