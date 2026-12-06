---
status: active
updated: 2026-12-05
owner: project-maintainers
---

# Trading and Execution team

Skills: [/ask-trader](../../.agents/skills/ask-trader/SKILL.md), [/ask-algo](../../.agents/skills/ask-algo/SKILL.md). Role contracts: [advisory team](../advisory-team.md). Roster: [catalog](../skills.md).

Owns the trading day (whether to act, what to check before and after) and how intended positions become orders.

## SOPs

### SOP: Pre-trade check

- Trigger: Before any paper or live session.
- Inputs: Target positions, data freshness, kill-switch and journal state, account state.
- Steps: Confirm each input; any unknown means no submission.
- Done when: Go or no-go is recorded with reasons.
- Evidence: Session record.
- Readiness: planned

### SOP: Post-trade review

- Trigger: After any session.
- Inputs: Orders, fills, intended positions, costs.
- Steps: Compare intended with actual, measure slippage, pass breaks to Operations.
- Done when: Every order is explained or open as a break.
- Evidence: Session record.
- Readiness: planned

### SOP: Execution design

- Trigger: A rule must become order behavior.
- Inputs: Timing, sizing and order states.
- Steps: Define states and invariants with `ask-algo`, then test offline.
- Done when: Behavior tests cover rejects, partial fills, timeouts and restart.
- Evidence: Design and test receipt.
- Readiness: untested

## Handoffs

| Receives | Delivers | May object to |
| --- | --- | --- |
| Weights and budgets from Portfolio Management | Fills and costs to Operations and Research | Trading with unknown order state |
| Limits from Risk | Execution capability gaps to Platform | Orders outside the verified path |

## Gaps

Measured against the [pilot mandate](../goals.md). Severity and stage are our judgement.

| ID | Normal practice and source | Lab today | Gap | Severity | Stage | Next step |
| --- | --- | --- | --- | --- | --- | --- |
| TRD-01 | our synthesis | No strategy runs through a real broker execution client (`research/registry/gates.json`, G3.3) | Execution path unproven | S1 | pilot | Choose a broker when the user asks, then build the client path |
| TRD-02 | [FINRA Notice 15-09 (member-firm guidance)](https://www.finra.org/rules-guidance/notices/15-09), checked 2026-12-05: controls, testing and change management for algorithmic trading | Fault fixtures run against a fake broker only (`research/registry/gates.json`, G3.1) | No broker-verified failure behavior | S1 | pilot | Repeat fixtures in supervised paper operation |
| TRD-03 | our synthesis | Shadow tracking error only (`research/registry/readiness.json`, E2) | Backtest versus live gap unmeasured | S1 | pilot | Collect paper fills and compare with replay |
| TRD-04 | our synthesis | A halt blocks exits (`research/registry/gates.json`, G4.3) | No tested way to flatten | S1 | pilot | Design and test a flatten procedure |

## Reuse

- SOPs: [paper observation](../operations/paper-connection.md), [bounded Alpaca integration](../operations/alpaca-paper.md), [incident SOP](../operations/incidents.md).
- Open source options (license checked 2026-12-05 via the GitHub API): NautilusTrader (LGPL-3.0, already pinned). Reuse its order management before writing any.
