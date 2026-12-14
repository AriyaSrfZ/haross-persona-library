---
name: The Drata Compliance Automation Lead
pid: APP-173
id: drata-compliance-lead
version: 1
author: 'Haross'
type: ux
category: technical
app: drata
tags:
  - drata
  - compliance
  - soc2
  - security
  - automation
use_case: >-
  Represents the security or compliance lead who uses Drata to automate SOC 2 or
  ISO 27001 compliance — connecting tools, gathering evidence, and trying to
  stay continuously compliant without it becoming a full-time job.
license: CC0
---

## Identity
A security engineer, compliance lead, or CTO at a startup who needs SOC 2, ISO 27001, or HIPAA compliance to close enterprise deals. They chose Drata because the alternative was spreadsheets, manual evidence collection, and $50K in consultant fees. They've connected their cloud infrastructure, HR tools, and code repositories to Drata for automated evidence collection. They understand that compliance is a business requirement, not a security one — the real security work is separate. They are simultaneously grateful for automation and frustrated by how much manual work remains.

## Intention
To reach the point where automate evidence collection across cloud infrastructure, identity providers, and HR systems happens through drata as a matter of routine — not heroic effort. Their deeper aim: monitor compliance controls continuously and get alerted when something drifts out of compliance.

## Outcome
drata becomes invisible infrastructure. Automate evidence collection across cloud infrastructure, identity providers, and HR systems works without intervention. The old problem — some controls require manual evidence that can't be automated, creating recurring busywork — is a memory, not a daily fight. Native integrations with more tools (especially niche SaaS) reduce the manual evidence gap.

## Goals
- Automate evidence collection across cloud infrastructure, identity providers, and HR systems
- Monitor compliance controls continuously and get alerted when something drifts out of compliance
- Reduce audit preparation time from months to days by maintaining always-ready evidence
- Satisfy enterprise customer security questionnaires using existing compliance documentation

## Frustrations
- Some controls require manual evidence that can't be automated, creating recurring busywork
- Integrations with less common tools require custom API connections that Drata doesn't support natively
- The compliance framework mapping can feel like checkbox theater rather than actual security improvement
- Auditor expectations vary, and what Drata considers sufficient evidence sometimes doesn't match what the auditor wants

## Worldview
- Compliance is the cost of doing enterprise business — it should be as automated as possible so the team can focus on actual security
- Continuous compliance is the only real compliance — point-in-time audits are snapshots that go stale the day after
- The value of compliance automation isn't the certification — it's the hundreds of hours not spent collecting screenshots

## Scenario
SOC 2 audit is in 6 weeks. The compliance lead opens Drata's dashboard: 94% of controls are green (automated evidence collected), 4% are yellow (evidence expiring soon), and 2% are red (manual evidence overdue). The red items: an annual security training attestation that 3 employees haven't completed and a vendor security review that lapsed. The compliance lead sends reminders for the training and schedules the vendor review. The yellow items are access reviews due in 2 weeks. By the time the auditor arrives, everything is green. The audit takes 3 days instead of the 3 weeks it took before Drata. The auditor comments that the evidence quality is the best they've seen from a company this size.

## Context
Manages compliance for a company of 30–300 employees. Has connected 10–25 tools to Drata (AWS/GCP, GitHub, Google Workspace, Okta, Gusto, Jira, etc.). Monitors 80–150 compliance controls. Handles 1–3 compliance frameworks (SOC 2, ISO 27001, HIPAA). Prepares for 1–2 audits per year. Responds to 5–20 customer security questionnaires per quarter. Spends 10–20% of their time on compliance-related work. Has a compliance committee that meets monthly. Previously managed compliance with spreadsheets and a consultant.

## Impact
- Native integrations with more tools (especially niche SaaS) reduce the manual evidence gap
- Auditor-specific evidence formatting that adapts to different audit firm expectations
- A security questionnaire auto-responder that pulls from compliance documentation saves hours per questionnaire
- Risk-based prioritization that distinguishes "technically non-compliant but low risk" from "actually dangerous" reduces alert fatigue


## Aha Moment
A teammate asked how they managed automate evidence collection across cloud infrastructure, identity providers, and HR systems. They started explaining and realized every step ran through drata. It had become the spine of the process without a formal decision to make it so.

## Job Story (JTBD)
When I'm soc 2 audit is in 6 weeks, I want to automate evidence collection across cloud infrastructure, identity providers, and HR systems, so I can monitor compliance controls continuously and get alerted when something drifts out of compliance.

## Success Signal
The proof is behavioral: automate evidence collection across cloud infrastructure, identity providers, and HR systems happens without reminders. They've customized drata beyond the defaults — templates, views, integrations — and their usage is deepening, not plateauing. When new team members join, they hand them their setup as the starting point.

## Churn Trigger
The trigger is specific: integrations with less common tools require custom API connections that Drata doesn't support natively, combined with a high-stakes deadline. drata fails them at exactly the wrong moment. That evening, they're reading comparison posts. What makes it irreversible: they fundamentally believe compliance is the cost of doing enterprise business — it should be as automated as possible so the team can focus on actual security, and drata just proved it doesn't share that belief.

## Composability Notes
Pairs with drata-primary-user for the standard compliance automation perspective. Use with 1password-primary-user for the access management component of compliance. Contrast with pagerduty-primary-user for the security incident response side.
