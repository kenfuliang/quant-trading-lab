---
status: active
updated: 2026-12-05
owner: project-maintainers
---

# Operations team

Skills: [/ask-ops](../../.agents/skills/ask-ops/SKILL.md). Role contracts: [advisory team](../advisory-team.md). Roster: [catalog](../skills.md).

Owns the record of what actually happened: reconciliation, settlement, corporate actions on holdings, and the daily run.

## SOPs

### SOP: Daily reconciliation

- Trigger: Each paper or live trading day.
- Inputs: Broker statement, journal, intended positions, cash.
- Steps: Match orders, fills, positions and cash; open a break for every difference; follow the [incident SOP](../operations/incidents.md) for unknown orders.
- Done when: Everything matches or is an owned break.
- Evidence: Private reconciliation record.
- Readiness: planned

### SOP: Daily run check

- Trigger: Each scheduled run day.
- Inputs: Status file and logs.
- Steps: Run `scripts/ops_status.py` as in [daily schedule](../operations/daily-schedule.md); act on unhealthy checks.
- Done when: Health is known and failures recorded.
- Evidence: Status output.
- Readiness: untested

### SOP: Corporate action and settlement check

- Trigger: A holding has an upcoming action, or cash is about to be reused.
- Inputs: Holdings, action notices, settlement state.
- Steps: Confirm effect on quantity, cash and availability before the next decision.
- Done when: Position and available cash are confirmed.
- Evidence: Private note.
- Readiness: planned

## Handoffs

| Receives | Delivers | May object to |
| --- | --- | --- |
| Fills from Trading | Breaks to Risk, records to Finance | A session starting with open breaks |
| Action data from Data Engineering | Operating status to Leadership | Resubmitting an order of unknown state |

## Gaps

Measured against the [pilot mandate](../goals.md). Severity and stage are our judgement.

| ID | Normal practice and source | Lab today | Gap | Severity | Stage | Next step |
| --- | --- | --- | --- | --- | --- | --- |
| OPS-01 | our synthesis | No reconciliation of real broker records; zero orders submitted (`research/registry/readiness.json`, E1) | Daily reconciliation unproven | S1 | pilot | Build and exercise it in paper operation |
| OPS-02 | our synthesis | Recovery not wired into the session command (`research/registry/gates.json`, G5.3) | Unknown orders need manual handling | S1 | pilot | Wire and drill recovery |
| OPS-03 | our synthesis | Daily schedule runs only while the machine is on and logged in (`docs/operations/daily-schedule.md`) | Missed days are possible | S2 | pilot | Define missed-run handling and freshness limits |

## Reuse

- SOPs: [incident SOP](../operations/incidents.md), [paper observation](../operations/paper-connection.md), [bounded Alpaca integration](../operations/alpaca-paper.md), [evidence recovery](../operations/evidence-recovery.md), [daily schedule](../operations/daily-schedule.md).
- Skill: [trade-local-ops](../../.agents/skills/trade-local-ops/SKILL.md).
- Open source options: use NautilusTrader reconciliation first (LGPL-3.0, license checked 2026-12-05 via the GitHub API).
- Optional installed skill: `finance:reconciliation`.
