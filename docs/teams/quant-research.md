---
status: active
updated: 2026-12-05
owner: project-maintainers
---

# Quant Research team

Skills: [/ask-quant](../../.agents/skills/ask-quant/SKILL.md), [/ask-ml](../../.agents/skills/ask-ml/SKILL.md). Role contracts: [advisory team](../advisory-team.md). Roster: [catalog](../skills.md).

Owns hypotheses, evidence, predictive modeling and whether a claimed result should be believed.

## SOPs

### SOP: Study design

- Trigger: A new idea or amended study.
- Inputs: Mechanism, data, costs, trial budget.
- Steps: Use `trade-research-design` under the [research standard](../research-standard.md).
- Done when: Control, treatment, falsifier and budget are frozen.
- Evidence: Frozen plan.
- Readiness: untested

### SOP: Leakage and robustness review

- Trigger: Before trusting an improvement.
- Inputs: Code, receipts, trial history.
- Steps: Run `trade-leakage-audit`, then `trade-robust-evaluation`.
- Done when: A scoped verdict with limits is recorded.
- Evidence: Review receipt.
- Readiness: untested

### SOP: Cycle closure

- Trigger: A cycle finishes or fails.
- Inputs: All attempts and evidence.
- Steps: Follow [research management](../operations/recursive-research.md#research-management).
- Done when: Lesson and registry disposition recorded.
- Evidence: Registry entry.
- Readiness: untested

## Handoffs

| Receives | Delivers | May object to |
| --- | --- | --- |
| Data verdicts from Data Engineering | Frozen candidates and evidence to Portfolio Management and Risk | Promotion without trial history |
| Cost and fill observations from Trading | Revised hypotheses | Retuning on a sealed window |

## Gaps

Measured against the [pilot mandate](../goals.md). Severity and stage are our judgement.

| ID | Normal practice and source | Lab today | Gap | Severity | Stage | Next step |
| --- | --- | --- | --- | --- | --- | --- |
| QR-01 | our synthesis | Forward window runs to 2027-11-09 and is unread (`research/registry/gates.json`, G2.4) | No candidate has forward evidence | S1 | pilot | Wait; do not read or retune the window early |
| QR-02 | [Federal Reserve SR 26-2 on model risk (aimed at banks)](https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm), checked 2026-12-05: model oversight scaled to risk | Overfitting statistics rest on illustrative inputs (`research/registry/readiness.json`, R6) | Overfitting estimates are weak | S2 | pilot | Recompute with a matched benchmark and full trial counts |
| QR-03 | our synthesis | Cost tiers are modelled, not calibrated to quotes (`research/registry/readiness.json`, R2) | Net results may flatter | S2 | pilot | Calibrate costs from paper fills |
| QR-04 | our synthesis | Three-feature registry and no information-coefficient tools (`research/registry/readiness.json`, R7) | Thin signal research tooling | S3 | own-money firm | Add when a feature study needs it |

## Reuse

- Skills: [trade-research-design](../../.agents/skills/trade-research-design/SKILL.md), [trade-leakage-audit](../../.agents/skills/trade-leakage-audit/SKILL.md), [trade-robust-evaluation](../../.agents/skills/trade-robust-evaluation/SKILL.md), [trade-feature-engineering](../../.agents/skills/trade-feature-engineering/SKILL.md).
- SOPs: [research development](../research-development.md), [research intake](../research-intake.md), [scoring](../research-scoring.md).
- Open source options (license checked 2026-12-05 via the GitHub API): Qlib (MIT), alphalens-reloaded (Apache-2.0), MLflow (Apache-2.0).
- Optional installed skill: `data:statistical-analysis`.
