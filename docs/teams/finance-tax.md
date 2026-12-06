---
status: active
updated: 2026-12-05
owner: project-maintainers
---

# Finance and Tax team

Skills: [/ask-finance](../../.agents/skills/ask-finance/SKILL.md). Role contracts: [advisory team](../advisory-team.md). Roster: [catalog](../skills.md).

Owns costs, budget, books, tax records and what a result is worth after expenses. Tax statements are `(assumption)` for a US individual and are not tax advice.

## SOPs

### SOP: Monthly cost and budget review

- Trigger: Month end.
- Inputs: Data, hosting, tool and trading costs.
- Steps: Total them privately; compare with budget and pilot capital; keep or cut each.
- Done when: A dated total and decisions exist.
- Evidence: Private ledger.
- Readiness: untested

### SOP: Trading and tax records

- Trigger: Any real trade, and year end.
- Inputs: Statements, confirmations, lots, transfers.
- Steps: Keep originals; track lots and adjustments; list questions for a tax professional.
- Done when: Records reproduce positions and gains from originals.
- Evidence: Private records.
- Readiness: planned

## Handoffs

| Receives | Delivers | May object to |
| --- | --- | --- |
| Reconciled records from Operations | Budget limits to Leadership | Spending that breaks the free-data budget |
| Tax questions from Compliance | After-cost views to Portfolio Management | Reporting gross results as net |

## Gaps

Measured against the [pilot mandate](../goals.md). Severity and stage are our judgement.

| ID | Normal practice and source | Lab today | Gap | Severity | Stage | Next step |
| --- | --- | --- | --- | --- | --- | --- |
| FIN-01 | [IRS recordkeeping (assumption: US)](https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping), checked 2026-12-05: records must clearly show income and expenses | No tax-lot tracking (`research/registry/readiness.json`, H4) | Records not ready for real trades | S1 | pilot | Set up private record keeping before funding |
| FIN-02 | [IRS Topic 429 (assumption: US individual)](https://www.irs.gov/taxtopics/tc429), checked 2026-12-05: a mark-to-market election, open only for a qualifying trader, changes how wash sale and capital loss rules apply | Pre-tax stance only (`docs/goals.md`) | After-tax outcome unknown | S2 | pilot | Review with a tax professional |
| FIN-03 | our synthesis | Idle cash interest not modelled (`research/registry/readiness.json`, R3) | Cash returns omitted | S3 | pilot | Model it when comparing cash-heavy candidates |

## Reuse

- SOPs: [goals](../goals.md) for the budget and pilot size.
- Open source options (license checked 2026-12-05 via the GitHub API): Beancount (GPL-2.0) for private books.
- Optional installed skills: `finance:variance-analysis`, `finance:reconciliation`.
