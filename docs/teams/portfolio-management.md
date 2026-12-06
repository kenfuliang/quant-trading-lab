---
status: active
updated: 2026-12-05
owner: project-maintainers
---

# Portfolio Management team

Skills: [/ask-portfolio](../../.agents/skills/ask-portfolio/SKILL.md). Role contracts: [advisory team](../advisory-team.md). Roster: [catalog](../skills.md).

Owns how capital is split across candidates and how much each may use, inside the mandate's limits and Risk's challenge.

## SOPs

### SOP: Allocation proposal

- Trigger: A candidate may enter or leave the pilot.
- Inputs: Candidate evidence, run outputs, mandate limits.
- Steps: Assess with `trade-portfolio-analysis`; propose weights, cash and the sizing budget; ask Risk to challenge.
- Done when: A proposal with exposures and objections is ready for the user.
- Evidence: Private plan or study record.
- Readiness: untested

### SOP: Periodic allocation review

- Trigger: Monthly during paper or pilot operation.
- Inputs: Holdings, performance against benchmark, drawdown.
- Steps: Compare with the plan; list drift and reasons; propose keep, change or stop.
- Done when: A dated decision is recorded.
- Evidence: Private review note.
- Readiness: planned

## Handoffs

| Receives | Delivers | May object to |
| --- | --- | --- |
| Frozen candidates from Quant Research | Target weights and sizing budget to Trading | Allocation that ignores shared exposure |
| Limits and objections from Risk | Review notes to Leadership | Adding capital without new evidence |

## Gaps

Measured against the [pilot mandate](../goals.md). Severity and stage are our judgement.

| ID | Normal practice and source | Lab today | Gap | Severity | Stage | Next step |
| --- | --- | --- | --- | --- | --- | --- |
| PM-01 | our synthesis | Combiner shown once on engineering data, sleeve level only (`research/registry/readiness.json`, P2) | No qualified allocation method for the pilot | S2 | pilot | Define the pilot allocation rule before paper operation |
| PM-02 | our synthesis | No candidate is pre-selected for the pilot (`docs/goals.md`) | Nothing approved to allocate to | S1 | pilot | Choose the selection rule and its evidence bar |
| PM-03 | our synthesis | Funding and withdrawal rules are open (`docs/goals.md`) | Capital changes undefined | S2 | pilot | User decides before the pilot start date |

## Reuse

- Skills: [trade-portfolio-analysis](../../.agents/skills/trade-portfolio-analysis/SKILL.md), [trade-promotion-review](../../.agents/skills/trade-promotion-review/SKILL.md).
- SOPs: [goals](../goals.md), [live-readiness plan](../live-readiness.md).
- Open source options (license checked 2026-12-05 via the GitHub API): cvxpy (Apache-2.0), PyPortfolioOpt (MIT), Riskfolio-Lib (BSD-3-Clause), quantstats (Apache-2.0).
