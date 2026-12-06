---
status: active
updated: 2026-12-05
owner: project-maintainers
---

# Program Management team

Skills: [/ask-pm](../../.agents/skills/ask-pm/SKILL.md). Role contracts: [advisory team](../advisory-team.md). Roster: [catalog](../skills.md).

Owns progress, dependencies, budgets and evidence closure. This is project management; allocation belongs to Portfolio Management.

## SOPs

### SOP: Status reconciliation

- Trigger: The user asks what is done or blocked.
- Inputs: Plans, receipts, gate file.
- Steps: Check original receipts; list done, blocked, unverified and next.
- Done when: Each item has evidence or is marked unverified.
- Evidence: Status note.
- Readiness: untested

### SOP: Plan follow-up

- Trigger: A consult plan has steps due.
- Inputs: Saved plan under `.private/plans/`.
- Steps: Check each step against its done condition; propose revise or close.
- Done when: Every step has a state.
- Evidence: Private update.
- Readiness: untested

## Handoffs

| Receives | Delivers | May object to |
| --- | --- | --- |
| Plans and receipts from every team | Status and blockers to Leadership | Closing work without evidence |
| Budgets from Finance | Follow-up items to owners | Reopening closed budgets |

## Gaps

Measured against the [pilot mandate](../goals.md). Severity and stage are our judgement.

| ID | Normal practice and source | Lab today | Gap | Severity | Stage | Next step |
| --- | --- | --- | --- | --- | --- | --- |
| PGM-01 | our synthesis | Over 230 documents remain (`research/registry/readiness.json`, H2) | Hard to see current state quickly | S3 | pilot | Use the generated readiness view as the entry point |
| PGM-02 | our synthesis | no evidence in the lab of follow-up on team gaps | Gap list can go stale | S2 | pilot | Review the gap list monthly |

## Reuse

- Skill: [trade-research-management](../../.agents/skills/trade-research-management/SKILL.md).
- SOPs: [development workflow](../workflow.md), [readiness checklist](../readiness-checklist.md), [recursive research](../operations/recursive-research.md).
- Optional installed skill: `productivity:task-management`.
