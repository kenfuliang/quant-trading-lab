---
status: active
updated: 2026-12-05
owner: project-maintainers
---

# Compliance and Legal team

Skills: [/ask-compliance](../../.agents/skills/ask-compliance/SKILL.md). Role contracts: [advisory team](../advisory-team.md). Roster: [catalog](../skills.md).

Owns which rules, agreements and records apply, and when a licensed professional is needed. It may record an objection that a plan must show. It is not legal advice. Statements about the user's situation are `(assumption)`: a US individual trading their own money.

## SOPs

### SOP: Pre-funding obligations check

- Trigger: Before real money, a new broker, data source or account type.
- Inputs: Private facts, broker and data agreements, employer policies.
- Steps: List applicable rules and agreement terms with authority links; mark open questions for a licensed professional.
- Done when: Each item is confirmed, open or referred.
- Evidence: Private checklist.
- Readiness: planned

### SOP: Source and terms review

- Trigger: New data, code or research source.
- Inputs: License and terms.
- Steps: Use `trade-research-intake`; record permitted use and limits.
- Done when: Use is permitted, limited or refused.
- Evidence: Intake record.
- Readiness: untested

### SOP: Scope change trigger

- Trigger: Outside money, another person's account, hiring or selling signals is considered.
- Inputs: The proposed activity.
- Steps: Stop and identify registration, offering and employment questions for counsel.
- Done when: Questions are listed before any action.
- Evidence: Private note.
- Readiness: untested

## Handoffs

| Receives | Delivers | May object to |
| --- | --- | --- |
| Plans from any team | Obligations, objections and referral questions | Any plan involving outside money, regulation or account rules |
| Records from Operations and Finance | Retention expectations | Use of data or code against its terms |

## Gaps

Measured against the [pilot mandate](../goals.md). Severity and stage are our judgement.

| ID | Normal practice and source | Lab today | Gap | Severity | Stage | Next step |
| --- | --- | --- | --- | --- | --- | --- |
| CMP-01 | our synthesis | Broker terms and records not reviewed (`research/registry/readiness.json`, H5) | Obligations unknown before funding | S1 | pilot | Confirm residence, account type and broker terms privately |
| CMP-02 | our synthesis | no evidence in the lab of employer restrictions being checked | Personal trading may be restricted (assumption) | S1 | pilot | User confirms employer policy before real-money trading |
| CMP-03 | our synthesis; [FINRA Rule 4210](https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210) covers margin and its bearing on a cash account was not read | Pilot is a cash account (`docs/goals.md`) | Broker account and settlement rules for the pilot unverified | S2 | pilot | Read the broker's cash-account rules before funding |
| CMP-04 | [IRS Topic 429, traders in securities (assumption: US individual)](https://www.irs.gov/taxtopics/tc429), checked 2026-12-05: trader status and elections have conditions and deadlines | Tax judged pre-tax (`docs/goals.md`) | Tax elections and deadlines not assessed | S2 | pilot | Ask a tax professional before the first trading year |

## Reuse

- Skill: [trade-research-intake](../../.agents/skills/trade-research-intake/SKILL.md).
- SOPs: [research intake](../research-intake.md), [data library](../data-library.md).
- Open source options: none proposed; obligations are not satisfied by software (our synthesis).
- Optional installed skill: `finance:sox-testing` only for control-testing ideas; it targets public-company controls.
