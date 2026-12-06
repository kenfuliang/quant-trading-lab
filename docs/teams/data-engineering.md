---
status: active
updated: 2026-12-05
owner: project-maintainers
---

# Data Engineering team

Skills: [/ask-data](../../.agents/skills/ask-data/SKILL.md). Role contracts: [advisory team](../advisory-team.md). Roster: [catalog](../skills.md).

Owns whether the data a study or session uses is acquired lawfully, complete, correctly timed and traceable.

## SOPs

### SOP: Bounded data acquisition

- Trigger: A study needs data that is not saved.
- Inputs: Universe, window, feed, free-source rights, budget.
- Steps: Follow the [acquisition procedure](../data-library.md#bounded-acquisition-procedure) through `trade-data-acquisition`.
- Done when: Raw, normalized and manifest artifacts exist with coverage and failures listed.
- Evidence: Acquisition receipt.
- Readiness: untested

### SOP: Dataset fitness before use

- Trigger: A study or pilot decision will read a dataset.
- Inputs: Frozen paths and hashes, study window and timing needs.
- Steps: Run `trade-data-audit`; write the quality report; list corporate-action, calendar and identity limits.
- Done when: Dataset is marked eligible, conditional or blocked for that named use.
- Evidence: Quality report and audit receipt.
- Readiness: untested

### SOP: Research and live bar agreement

- Trigger: Before any paper or live decision uses a new feed.
- Inputs: Same sessions from the research and live sources.
- Steps: Compare bars including a corporate-action date; list differences and decide which source governs.
- Done when: Differences are explained or the activity is blocked.
- Evidence: Comparison receipt.
- Readiness: planned

## Handoffs

| Receives | Delivers | May object to |
| --- | --- | --- |
| Study data requirements from Quant Research | Eligibility verdict and data limits to Quant Research and Portfolio Management | A study or session using data without a fitness verdict |
| Feed and storage constraints from Platform | Freshness and quality expectations to Platform and Operations | Silent source changes |

## Gaps

Measured against the [pilot mandate](../goals.md). Severity and stage are our judgement.

| ID | Normal practice and source | Lab today | Gap | Severity | Stage | Next step |
| --- | --- | --- | --- | --- | --- | --- |
| DATA-01 | our synthesis | History is SIP and live quotes are IEX (`research/registry/gates.json`, G1.3) | Research and live bars never audited to agree | S1 | pilot | Run the bar agreement SOP |
| DATA-02 | our synthesis | 160 missing payment dates in the sector ETF set (`research/registry/gates.json`, G1.2) | Corporate actions incomplete | S1 | pilot | Qualify actions for the pilot's chosen universe |
| DATA-03 | our synthesis | Stock universe has partial member coverage and stays survivor-biased (`research/registry/readiness.json`, D3) | Stock selection cannot clear the evidence gate | S2 | pilot | Source former members' prices and ticker changes from free data |
| DATA-04 | our synthesis | No automated refresh (`research/registry/readiness.json`, D1) | Staleness depends on manual runs | S2 | pilot | Define a refresh routine with a freshness check |

## Reuse

- Skills: [trade-data-acquisition](../../.agents/skills/trade-data-acquisition/SKILL.md), [trade-data-audit](../../.agents/skills/trade-data-audit/SKILL.md).
- SOPs: [local data library](../data-library.md), [daily schedule](../operations/daily-schedule.md).
- Open source options (license checked 2026-12-05 via the GitHub API): DuckDB (MIT), Polars (MIT), Pandera (MIT), Great Expectations (Apache-2.0), Dagster (Apache-2.0). None is a new dependency.
- Optional installed skills: `data:validate-data`, `data:explore-data`.
