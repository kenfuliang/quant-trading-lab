---
status: active
updated: 2026-12-05
owner: project-maintainers
---

# Consolidated team gaps

General gaps from all fourteen team files, ordered by severity against the [pilot mandate](../goals.md).
These are proposals for the [roadmap](../roadmap.md), which still owns priority. Severity is our judgement.
Weaknesses specific to this setup belong in `.private/security/` and are not listed here.
Sources and current evidence are in each team file.

S1 blocks or endangers the pilot, S2 weakens it, S3 is later.

| ID | Severity | Stage | Team | Gap | Proposed next step |
| --- | --- | --- | --- | --- | --- |
| DATA-01 | S1 | pilot | [data-engineering](data-engineering.md) | Research and live bars never audited to agree | Run the bar agreement SOP |
| DATA-02 | S1 | pilot | [data-engineering](data-engineering.md) | Corporate actions incomplete | Qualify actions for the pilot's chosen universe |
| PLAT-01 | S1 | pilot | [platform-infrastructure](platform-infrastructure.md) | No broker-verified restart | Close gates G5.3 to G5.5 |
| PLAT-02 | S1 | pilot | [platform-infrastructure](platform-infrastructure.md) | A failure can go unnoticed | Test a remote alert and dead-worker detection |
| PLAT-03 | S1 | pilot | [platform-infrastructure](platform-infrastructure.md) | Evidence can be lost with one disk | Back up the data root and run the restore drill |
| SEC-01 | S1 | pilot | [security](security.md) | Account protection not reviewed | Run the access review before funding |
| QR-01 | S1 | pilot | [quant-research](quant-research.md) | No candidate has forward evidence | Wait; do not read or retune the window early |
| PM-02 | S1 | pilot | [portfolio-management](portfolio-management.md) | Nothing approved to allocate to | Choose the selection rule and its evidence bar |
| TRD-01 | S1 | pilot | [trading-execution](trading-execution.md) | Execution path unproven | Choose a broker when the user asks, then build the client path |
| TRD-02 | S1 | pilot | [trading-execution](trading-execution.md) | No broker-verified failure behavior | Repeat fixtures in supervised paper operation |
| TRD-03 | S1 | pilot | [trading-execution](trading-execution.md) | Backtest versus live gap unmeasured | Collect paper fills and compare with replay |
| TRD-04 | S1 | pilot | [trading-execution](trading-execution.md) | No tested way to flatten | Design and test a flatten procedure |
| RISK-01 | S1 | pilot | [risk](risk.md) | Limits do not yet protect a session | Wire the pilot check into the session and test it |
| RISK-02 | S1 | pilot | [risk](risk.md) | Open losses do not trip a halt | Add a mark-based stop with fixtures |
| RISK-03 | S1 | pilot | [risk](risk.md) | Broker behavior assumed | Verify cash-account and order limits in paper |
| CMP-01 | S1 | pilot | [compliance-legal](compliance-legal.md) | Obligations unknown before funding | Confirm residence, account type and broker terms privately |
| CMP-02 | S1 | pilot | [compliance-legal](compliance-legal.md) | Personal trading may be restricted (assumption) | User confirms employer policy before real-money trading |
| OPS-01 | S1 | pilot | [operations](operations.md) | Daily reconciliation unproven | Build and exercise it in paper operation |
| OPS-02 | S1 | pilot | [operations](operations.md) | Unknown orders need manual handling | Wire and drill recovery |
| FIN-01 | S1 | pilot | [finance-tax](finance-tax.md) | Records not ready for real trades | Set up private record keeping before funding |
| DATA-03 | S2 | pilot | [data-engineering](data-engineering.md) | Stock selection cannot clear the evidence gate | Source former members' prices and ticker changes from free data |
| DATA-04 | S2 | pilot | [data-engineering](data-engineering.md) | Staleness depends on manual runs | Define a refresh routine with a freshness check |
| QR-02 | S2 | pilot | [quant-research](quant-research.md) | Overfitting estimates are weak | Recompute with a matched benchmark and full trial counts |
| QR-03 | S2 | pilot | [quant-research](quant-research.md) | Net results may flatter | Calibrate costs from paper fills |
| PM-01 | S2 | pilot | [portfolio-management](portfolio-management.md) | No qualified allocation method for the pilot | Define the pilot allocation rule before paper operation |
| PM-03 | S2 | pilot | [portfolio-management](portfolio-management.md) | Capital changes undefined | User decides before the pilot start date |
| CMP-03 | S2 | pilot | [compliance-legal](compliance-legal.md) | Broker account and settlement rules for the pilot unverified | Read the broker's cash-account rules before funding |
| CMP-04 | S2 | pilot | [compliance-legal](compliance-legal.md) | Tax elections and deadlines not assessed | Ask a tax professional before the first trading year |
| OPS-03 | S2 | pilot | [operations](operations.md) | Missed days are possible | Define missed-run handling and freshness limits |
| FIN-02 | S2 | pilot | [finance-tax](finance-tax.md) | After-tax outcome unknown | Review with a tax professional |
| LEAD-01 | S2 | pilot | [leadership](leadership.md) | Pilot timing and funding rules undecided | Decide after the paper period |
| LEAD-02 | S2 | pilot | [leadership](leadership.md) | Reviews happen only when asked | Set a monthly review |
| PGM-02 | S2 | pilot | [program-management](program-management.md) | Gap list can go stale | Review the gap list monthly |
| RISK-04 | S2 | own-money firm | [risk](risk.md) | No independent risk challenge | Assign a second person when there is staff |
| FIN-03 | S3 | pilot | [finance-tax](finance-tax.md) | Cash returns omitted | Model it when comparing cash-heavy candidates |
| PGM-01 | S3 | pilot | [program-management](program-management.md) | Hard to see current state quickly | Use the generated readiness view as the entry point |
| PLAT-04 | S3 | own-money firm | [platform-infrastructure](platform-infrastructure.md) | No ML training or model operations | Wait until a model study needs it |
| QR-04 | S3 | own-money firm | [quant-research](quant-research.md) | Thin signal research tooling | Add when a feature study needs it |
| TAL-01 | S3 | own-money firm | [talent](talent.md) | No engagement process | Define before first engagement |
| TAL-02 | S3 | own-money firm | [talent](talent.md) | No employer obligations assessed | Counsel before first employee |
| CAP-01 | S3 | outside money | [capital-investors](capital-investors.md) | No offering structure | Counsel before any solicitation |
| CAP-02 | S3 | outside money | [capital-investors](capital-investors.md) | Adviser registration question unassessed | Counsel to assess |
| CAP-03 | S3 | outside money | [capital-investors](capital-investors.md) | No presentable track record | Build verified live records first |
