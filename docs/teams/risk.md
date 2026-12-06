---
status: active
updated: 2026-12-05
owner: project-maintainers
---

# Risk team

Skills: [/ask-risk](../../.agents/skills/ask-risk/SKILL.md). Role contracts: [advisory team](../advisory-team.md). Roster: [catalog](../skills.md).

Challenges exposure, loss limits, operational downside and readiness. It may record an objection that a plan must show. It holds no authority over the user.

## SOPs

### SOP: Limit and stress review

- Trigger: A candidate, allocation or rule change.
- Inputs: Mandate limits, exposures, adverse episodes.
- Steps: State loss mechanisms and stress cases; compare with [pilot limits](../goals.md).
- Done when: Breaches and unknowns are listed with proposed actions.
- Evidence: Review note.
- Readiness: untested

### SOP: Kill-switch check

- Trigger: Before a session and after changes to halt code.
- Inputs: Kill-switch state and tests.
- Steps: Run the offline tests; read status with `scripts/kill_switch.py status`; follow the [incident SOP](../operations/incidents.md).
- Done when: State is known and release rules are understood.
- Evidence: Command output.
- Readiness: untested

### SOP: Halt and resume review

- Trigger: Any loss budget or drawdown limit trips.
- Inputs: Journal, account state, cause.
- Steps: Keep halted; establish state; release only by the user with a journaled note.
- Done when: Cause and decision are recorded.
- Evidence: Incident record.
- Readiness: planned

## Handoffs

| Receives | Delivers | May object to |
| --- | --- | --- |
| Proposals from Portfolio Management and Trading | Objections, stress cases and limits | Any plan involving money, leverage or live operation |
| Breaks from Operations | Escalations to Leadership | Resuming with unknown state |

## Gaps

Measured against the [pilot mandate](../goals.md). Severity and stage are our judgement.

| ID | Normal practice and source | Lab today | Gap | Severity | Stage | Next step |
| --- | --- | --- | --- | --- | --- | --- |
| RISK-01 | our synthesis | Pilot limits are tested offline and not wired into a session (`research/registry/gates.json`, G0.4) | Limits do not yet protect a session | S1 | pilot | Wire the pilot check into the session and test it |
| RISK-02 | [FINRA Notice 15-09 (member-firm guidance)](https://www.finra.org/rules-guidance/notices/15-09), checked 2026-12-05: risk assessment and trading system controls | No unrealized-loss or portfolio drawdown stop (`research/registry/gates.json`, G4.4) | Open losses do not trip a halt | S1 | pilot | Add a mark-based stop with fixtures |
| RISK-03 | our synthesis | No broker-side verification of limits (`research/registry/gates.json`, G4.5) | Broker behavior assumed | S1 | pilot | Verify cash-account and order limits in paper |
| RISK-04 | our synthesis | Roles are self-reported and one assistant can play them all (`research/registry/readiness.json`, H1) | No independent risk challenge | S2 | own-money firm | Assign a second person when there is staff |

## Reuse

- Skills: [trade-portfolio-analysis](../../.agents/skills/trade-portfolio-analysis/SKILL.md), [trade-promotion-review](../../.agents/skills/trade-promotion-review/SKILL.md).
- SOPs: [incident SOP](../operations/incidents.md), [live-readiness plan](../live-readiness.md).
- Open source options (license checked 2026-12-05 via the GitHub API): quantstats (Apache-2.0), Riskfolio-Lib (BSD-3-Clause). NautilusTrader risk controls come first.
