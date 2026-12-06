---
status: active
updated: 2026-12-05
owner: project-maintainers
---

# Platform and Infrastructure team

Skills: [/ask-infra](../../.agents/skills/ask-infra/SKILL.md), [/ask-ml-infra](../../.agents/skills/ask-ml-infra/SKILL.md). Role contracts: [advisory team](../advisory-team.md). Roster: [catalog](../skills.md).

Owns the runtime, reproducibility, persistence, monitoring and ML run contracts that other teams depend on.

## SOPs

### SOP: Infrastructure change

- Trigger: A capability gap is accepted for work.
- Inputs: Gap, native seam, acceptance and failure case.
- Steps: Follow the [development workflow](../workflow.md) through `trade-infra-change`.
- Done when: Offline checks pass and canonical documents are updated.
- Evidence: Task record.
- Readiness: untested

### SOP: Local health and incident

- Trigger: A check, scheduled run or service fails.
- Inputs: Mode, symptom, logs.
- Steps: Use `trade-local-ops` and the [incident SOP](../operations/incidents.md).
- Done when: State is classified as failed, stale or unknown with a next action.
- Evidence: Redacted incident record.
- Readiness: untested

### SOP: Restore drill

- Trigger: Before relying on saved state or evidence, and after storage changes.
- Inputs: Shared data root and evidence bundles.
- Steps: Copy to a separate location, verify hashes, restore, follow [evidence recovery](../operations/evidence-recovery.md) where it applies.
- Done when: A restored copy is verified.
- Evidence: Drill receipt.
- Readiness: planned

### SOP: Reproducible ML run

- Trigger: A model fit is requested.
- Inputs: Dataset, label and feature hashes, folds, resource limits.
- Steps: Define the run contract with `ask-ml-infra` before any fit.
- Done when: The run can be identified and replayed from its receipt.
- Evidence: Run manifest.
- Readiness: planned

## Handoffs

| Receives | Delivers | May object to |
| --- | --- | --- |
| Requirements from every team | Capability and readiness assessments | Operating on unverified infrastructure |
| Data expectations from Data Engineering | Run, storage and alert facilities | Untested recovery claims |

## Gaps

Measured against the [pilot mandate](../goals.md). Severity and stage are our judgement.

| ID | Normal practice and source | Lab today | Gap | Severity | Stage | Next step |
| --- | --- | --- | --- | --- | --- | --- |
| PLAT-01 | our synthesis | Journal recovery offline, no node persistence (`research/registry/readiness.json`, E3) | No broker-verified restart | S1 | pilot | Close gates G5.3 to G5.5 |
| PLAT-02 | [Google SRE book, monitoring](https://sre.google/sre-book/monitoring-distributed-systems/), checked 2026-12-05: alerts that page should be actionable | Alert sinks are offline (`research/registry/readiness.json`, E4); remote path and dead-worker detection are open (`research/registry/gates.json`, G6.3, G6.4) | A failure can go unnoticed | S1 | pilot | Test a remote alert and dead-worker detection |
| PLAT-03 | our synthesis | No backup of the shared data root (`research/registry/readiness.json`, H6) | Evidence can be lost with one disk | S1 | pilot | Back up the data root and run the restore drill |
| PLAT-04 | our synthesis | Advisory only (`research/registry/readiness.json`, H7) | No ML training or model operations | S3 | own-money firm | Wait until a model study needs it |

## Reuse

- Skills: [trade-infra-change](../../.agents/skills/trade-infra-change/SKILL.md), [trade-local-ops](../../.agents/skills/trade-local-ops/SKILL.md), [trade-capability-review](../../.agents/skills/trade-capability-review/SKILL.md).
- SOPs: [local operations](../operations/local.md), [evidence recovery](../operations/evidence-recovery.md), [performance browser](../operations/performance.md).
- Open source options (license checked 2026-12-05 via the GitHub API): NautilusTrader (LGPL-3.0, already pinned), MLflow (Apache-2.0), Prometheus (Apache-2.0), Grafana (AGPL-3.0), restic (BSD-2-Clause) for backups.
- Optional installed skills: `engineering:testing-strategy`, `engineering:incident-response`.
