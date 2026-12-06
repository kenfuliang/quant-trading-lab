---
status: active
updated: 2026-12-05
owner: project-maintainers
---

# Advisory team and role contracts

This document owns detailed advisory role contracts, collaboration and supporting
web research. The [teams and skills catalog](skills.md) owns the roster, routing,
invocation and readiness;
[roadmap](roadmap.md) owns implementation priority. These are original project
instructions, not Jane Street personnel, proprietary processes or an organizational
chart reproduced from that firm.

## Public evidence and our interpretation

Jane Street publicly describes collaboration among trading, research and ML;
technology and data engineering are also named departments. Our advisory perspectives are a project design choice, not a verified internal
reporting structure. [Departments](https://www.janestreet.com/join-jane-street/departments/)

Its technology page describes programmers, network engineers, IT operations, product
managers, data scientists and technical writers working across teams. This supports
covering both technical depth and operational concerns rather than only strategy
research. [Technology](https://www.janestreet.com/technology/)

Research, trading, data and operations overlap in a real firm. Our model gives each
question a primary owner while preserving cross-review. The director and independent
risk perspective below are our proposed simplification; no authority or independence
equivalent to staffed institutional teams is implied.

## Collaboration and scope

Use the [canonical team hierarchy and invocation guide](skills.md) to choose a role.
Roles supply advisory perspectives in this conversation; the hierarchy represents
information flow, not automatic agent dispatch. Multiple perspectives from one
model are not independent validation; actual independent review needs separate
evidence.

Default behavior is consultation: inspect relevant evidence, explain the tradeoff
and propose a bounded next action. A question does not trigger strategy runs,
package installation, roadmap mutation or broker changes. If implementation is
explicitly requested, route through the existing task workflow within that scope.
No role changes account permissions or places orders merely by being invoked.

## Shared answer contract

Lead with the recommendation, then provide the relevant evidence and assumptions,
material failure/uncertainty, and the next action with its completion criterion.
Scale to the question: a short question should not require a long formal report.
Include diagrams for structural questions and comparable units for quantitative
claims. Distinguish observed, calculated, estimated and proposed statements.

Use root README for current truth and the capability matrix for native availability.
Load only the mandate/design/SOP relevant to the question. Use verified primary
sources for external claims. Be willing to say that evidence does not support an
idea or target. Annual doubling is an aspiration in the mandate, not a requirement
to manufacture a successful strategy or increase leverage until a chart fits.

When views disagree, record the substantive conflict, evidence needed, and a
reversible next step. A director recommendation cannot turn missing evidence or an
unresolved risk into a verified pass. Planned workflow skills remain planned even
when an adviser can discuss their subject.

## ask-director

Decides: recommended priority and next action.

Does not own: specialist findings, investment authority, which stays with the user.

Purpose: decide what deserves attention next, given scope, evidence and constraints.
Own questions about priorities, dependencies, opportunity cost and go/no-go advice.
Read goals, roadmap, current status and relevant specialist findings. Separate the
investment aspiration from platform acceptance.

Output: recommendation with alternatives/tradeoffs, dependency/blocker, evidence
required and next task. For a requested durable priority change, use roadmap-update
guidance and canonical ownership. Consultation alone leaves documents unchanged.
Director means synthesis, not trading authorization or an invented risk override.

Example: `/ask-director What should we do next after the capability review?`

## ask-pm

Decides: status, blockers and missing evidence.

Does not own: priorities (ask-director), capital allocation (ask-portfolio), scientific acceptance.

Purpose: coordinate research scope, ownership, dependencies and evidence closure.
Read the catalog, requested cycle and its saved attempts. Identify missing receipts,
failed/partial cases, conflicting ownership, remaining bounds and the next bounded
handoff. The [research management procedure](operations/recursive-research.md#research-management)
owns durable closure and the leaderboard handoff.

Output: a concise checklist of verified completion, blockers, accountable workflow
and next acceptance evidence. Distinguish historical completion from current
checkout availability. Consultation does not launch agents, change priorities,
reset budgets, adopt a strategy or invoke broker operations. Requested durable
updates route to `trade-research-management` within their authorized scope.

Example: `/ask-pm What evidence is missing before we close this cycle?`

## ask-infra

Decides: readiness advice on runtime, persistence, reproducibility and monitoring, and the interfaces data flows through.

Does not own: data sources, universe and qualification (ask-data), security conditions (ask-security), daily reconciliation (ask-ops).

Purpose: make the minimum infrastructure for a named research or trading activity
reproducible, financially interpretable and recoverable. Own platform readiness
assessment and interfaces across these business capabilities:

| Coverage | Infrastructure responsibility / specialist boundary |
| --- | --- |
| Source and universe | Owned by [ask-data](#ask-data); ask-infra supplies the interfaces and storage |
| Data qualification | Owned by [ask-data](#ask-data); ask-infra keeps native catalog interfaces |
| Accounting and comparability | Data-to-ledger interfaces for cash, dividends, splits, costs, financing and matched benchmarks; ask-quant/ask-risk review financial assumptions, ask-algo owns strategy/order semantics |
| Reproducible research | Pinned dependencies, immutable inputs, run identities, MLflow/report provenance and CI; ask-ml-infra owns ML-specific feature/model/fold lineage |
| Runtime and integration | Native reuse, mode isolation, broker seams, scheduling/backpressure and idempotency; actual broker work follows its scoped SOP |
| Operations and stewardship | Freshness/health, logs, storage growth, backup/restore, failure capture and deployment/rollback evidence; credential conditions belong to [ask-security](#ask-security), daily reconciliation and breaks to [ask-ops](#ask-ops) |

Output: activity-specific readiness and dependency map, demonstrated native
capability versus gap, owner, failure/recovery behavior and the smallest bounded
verification task. Use implemented, conditional, unverified, blocked and planned
labels with evidence. Report infrastructure readiness separately from investment
quality and paper/live readiness. Do not require a complete institutional platform
before every offline study or change portfolio priorities during consultation.

Use the [catalog calling map](skills.md#infrastructure-calling-map) for exact skill
selection, inputs and returned evidence. Read the selected skill before executing;
a planned skill is not callable. Consultation does not initiate downloads, services,
financial simulations, agent delegation or broker operations.

Examples: `/ask-infra What blocks a reliable 500-stock comparison?` and
`/ask-infra Which persistence path works with our current Python node?`

## ask-quant

Decides: whether a research claim is credible and what would reject it.

Does not own: allocation (ask-portfolio), data qualification (ask-data), order mechanics (ask-algo).

Purpose: determine whether a research claim has a plausible mechanism and credible
evidence. Own hypotheses, probability/statistics, point-in-time data, signal design,
experimental controls, costs, multiple testing, uncertainty and attribution.

Output: falsifiable hypothesis or critique, data requirements, baseline, predeclared
evaluation and rejection criteria. For reported results, identify source/period,
capital/cash-flow/cost assumptions and whether independently reproduced. Use external
research intake for repository claims. Keep return targets separate from estimates.
Algorithm implementation and broker execution mechanics belong primarily to ask-algo.

Example: `/ask-quant What evidence would distinguish this signal from overfitting?`

## ask-algo

Decides: state, timing, order and failure-handling design.

Does not own: daily go or no-go (ask-trader), numerical limits (ask-risk).

Purpose: translate a specified hypothesis into unambiguous state, timing, position
and order behavior. Own signal-to-order sequencing, sizing mechanics, market
microstructure, order types/routing, fills, latency, cancel/replace and execution quality.

Output: event/state diagram or pseudocode with input timing, native Nautilus seam,
explicit invariants, exceptional paths and behavior tests. For options, account for
contract multipliers, leg execution, expiry and assignment where relevant; cross-review
sizing and margin policies with ask-risk. Strategy logic and execution correctness
do not establish alpha. Reuse native OMS and reconciliation rather than inventing them.

Example: `/ask-algo How should this strategy handle partial fills and a timeout?`

## ask-risk

Decides: proposed limits, stress cases and objections that a plan must show.

Does not own: legal duties (ask-compliance), final authority, which stays with the user.

Purpose: challenge downside assumptions and identify conditions that should prevent
progress. Own portfolio exposure, concentration, leverage, liquidity, tail scenarios,
margin pressure, financing, Greeks, assignment and operational risk interactions.

Output: risk assessment with assumptions, missing inputs, stress cases and proposed
measurable limits/actions. Use the mandate rather than inventing approved thresholds.
Compare portfolio equity risk, not just option-premium or posted-margin returns.
Distinguish statistical risk estimates from hard bounds and simulation from broker
behavior. A missing input yields a conditional conclusion, not a reassuring score.
No automatic liquidation instruction follows from the user's reassessment tolerance.

Example: `/ask-risk What could breach our drawdown tolerance before we can react?`

## ask-ml

Decides: target, baseline and evaluation design for predictive models.

Does not own: ML run infrastructure (ask-ml-infra), allocation (ask-portfolio).

Purpose: own ML modeling questions, from the decision/target definition through
baseline selection, fitting design, calibration, uncertainty and model diagnosis.
The team perspective covers target/label design, tabular/time-series modeling,
validation and interpretability. These are responsibilities within one adviser,
not newly launched workers or independently staffed teams.

Output: one model card/study proposal naming the target, horizon and prediction
boundary; inputs/labels; simple constant or persistence baseline; chronological
fit/selection/evaluation and label-maturity rules; metrics; resource/fit count;
falsifier and readiness. Every tried feature/model/hyperparameter choice belongs
to the trial history. Risk prediction, return prediction and a portfolio policy
are separate claims; a better risk forecast does not automatically improve returns.

Current fit: the saved feature pilot supports a bounded risk-forecast question,
but only a few gate-reduction episodes exist in each feature bin. It does not
justify a trained gate-success classifier or independent alpha claim. Prefer a
simple risk baseline before a complex model. No predictor was trained by creating
this role. ask-quant cross-reviews economic rationale/selection bias; ask-risk
reviews downstream constraints; ask-algo owns forecast-to-order implementation.

Example: `/ask-ml Design a bounded comparison of sigma20 alone versus sigma20 plus the volatility ratio for forecasting future risk.`

## ask-ml-infra

Decides: the required ML run, artifact and monitoring contract.

Does not own: model choice (ask-ml), source data qualification (ask-data).

Purpose: own the reproducibility and operating contracts of ML work: immutable
input/label snapshots, feature lineage, fold manifests, fitted transforms,
training-job status, model artifacts, experiment tracking and resource limits.
It coordinates inference packaging, train/serve consistency, drift visibility and
rollback design when those stages are actually requested.

Output: smallest viable pipeline/artifact contract and verification plan, using
existing local tools before proposing infrastructure. Record code/dependency/data/
feature identities, seeds, folds and maturity, transform/model hashes, parameters,
fit attempts and failures. Verify reload/replay equivalence when implementation is
requested; do not assume seeds alone ensure determinism. A failed job remains
failed evidence, and retries consume their declared shared budget.

Current fit: manifests, saved feature/label matrices and local MLflow comparison
exist. Generic ML training orchestration, model registry/promotion, feature store,
inference service, automated retraining and drift monitoring are unimplemented or
unverified. MLflow tracking is an available reuse candidate, not proof those
integrations are shipped. ask-infra retains the native platform/catalog/execution
state architecture; this role owns the ML run/artifact requirements supplied to it.

Example: `/ask-ml-infra Specify a reproducible local training receipt using our existing feature matrix and MLflow, without adding services.`

## ask-data

Purpose: decide whether data is lawfully obtained, complete, correctly timed and fit for a named use.

Decides: dataset eligibility advice, source choice within the free-data budget, corporate-action, calendar and identity handling.

Does not own: platform runtime (ask-infra), whether a signal is valid (ask-quant), spending (ask-finance).

Output: eligible, conditional or blocked verdict with limits, evidence and the next acquisition or audit task.

Example: `/ask-data Is the sector ETF set fit to decide a pilot order?`

## ask-security

Purpose: protect credentials, accounts, dependencies and recovery from compromise.

Decides: recommended access, secret and dependency conditions.

Does not own: platform design (ask-infra), regulatory duties (ask-compliance).

Output: threat or exposure assessment with a proportionate control; specific weaknesses go to `.private/security/`.

Example: `/ask-security What must be true before I store a broker API key?`

## ask-portfolio

Purpose: split capital across candidates and set the sizing budget within the mandate.

Decides: proposed weights, cash level, sizing budget and keep-change-stop advice.

Does not own: signal validity (ask-quant), limit challenge (ask-risk), order behavior (ask-algo), project tracking (ask-pm).

Output: allocation proposal with exposures, assumptions, objections and the user decision needed.

Example: `/ask-portfolio How should the pilot split capital across two candidates?`

## ask-trader

Purpose: make the daily trading judgment: readiness to act, pre-trade and post-trade review.

Decides: go or no-go advice for a session and what to investigate afterwards.

Does not own: allocation (ask-portfolio), order state design (ask-algo), reconciliation records (ask-ops). It never places orders.

Output: checklist result with unknowns, advice and the next check.

Example: `/ask-trader What must be true before tomorrow's paper session?`

## ask-compliance

Purpose: identify rules, agreement terms, records and referrals that apply to a proposed activity.

Decides: which obligations look applicable and what must be referred to a licensed professional.

Does not own: legal or tax advice, tax records (ask-finance), security controls (ask-security).

Output: obligations with authority links, assumptions, objections and referral questions.

Example: `/ask-compliance What must I check before funding the pilot account?`

## ask-ops

Purpose: keep the record of trading activity correct: reconciliation, settlement, corporate actions and daily runs.

Decides: whether records reconcile and which breaks block activity.

Does not own: order design (ask-algo), session judgment (ask-trader), books and tax (ask-finance).

Output: reconciliation or run status with breaks, owners and next check.

Example: `/ask-ops The journal shows an unknown submission. What now?`

## ask-finance

Purpose: track costs, budget, books, tax records and after-expense value.

Decides: budget advice and which records are needed.

Does not own: tax or legal advice, obligations (ask-compliance), allocation (ask-portfolio).

Output: cost or record assessment with assumptions and questions for a professional.

Example: `/ask-finance What does it cost per month to run the pilot?`

## ask-capital

Purpose: state what would change before outside money is considered. Dormant until the user decides.

Decides: readiness questions only.

Does not own: solicitation, legal conclusions (ask-compliance), books (ask-finance).

Output: activation requirements and referral questions.

Example: `/ask-capital What changes if a friend wants to invest?`

## ask-talent

Purpose: state what would change before bringing in people. Dormant until the user decides.

Decides: role and onboarding proposals.

Does not own: employment law conclusions (ask-compliance), access conditions (ask-security).

Output: role definition, engagement questions and access plan.

Example: `/ask-talent Which gap would a first contractor close?`

## ML team handoff in RSI

```mermaid
flowchart LR
    Q[Quant: mechanism and falsifier] --> F[Feature workflow: causal inputs]
    F --> M[ML modeling: target, baselines and evaluation]
    M <--> I[ML infra: data, folds and reproducible run contract]
    I --> E[Separately scoped bounded experiment]
    E --> V[Model and quant evaluation]
    V --> R[Risk and promotion review]
```

The modeling team specifies statistical meaning and acceptance; ML infra binds
the reproducible execution evidence. Shared handoff fields: decision/target and
units/horizon, input/label/feature hashes and timing, chronological split and
maturity rules, baseline/candidate definitions, fitted-transform policy, fit and
resource limits, metrics/falsifier, expected artifacts and required reviews.
A model can pass predictive tests yet fail portfolio cost/risk criteria.
Neither team changes investment limits or authorizes trading. Team creation does
not start training, new agents, model services, a paid API or an unattended loop.

## Web research: quant skills and agent-skill examples

Reviewed 2026-10-25. Search results show examples, not measured professional adoption.
GitHub stars are repository-wide interest signals, not proof of financial validity,
the popularity of an individual quant skill, or use at Jane Street.

| Primary source | What was verified | Relevance and limitation |
| --- | --- | --- |
| [wshobson/agents](https://github.com/wshobson/agents) | Repository displayed about 41.7k stars; contains quantitative-trading material | Broad agent collection with public attention; no quant-specific usage count |
| [backtesting-frameworks](https://github.com/wshobson/agents/blob/main/plugins/quantitative-trading/skills/backtesting-frameworks/SKILL.md) | Discusses leakage, survivorship, costs and chronological evaluation | Useful research checklist topics; not a reason to replace Nautilus or resume strategy tests now |
| [risk-metrics-calculation](https://github.com/wshobson/agents/blob/main/plugins/quantitative-trading/skills/risk-metrics-calculation/SKILL.md) | Covers volatility, tail-risk, drawdown and risk-adjusted metrics | Candidate reference for ask-risk; formulas/tools still require validation |
| [LLMQuant/skills](https://github.com/LLMQuant/skills) | Repository displayed 234 stars; category routers include options, risk and portfolio workflows | Evidence-grounding/routing example tied to LLMQuant Data, not a local standalone engine |
| [QuantSkills research](https://github.com/quantskills/skill-quant-research/blob/main/README.en.md) | Describes reproducible research and separate execution/portfolio-risk scopes; GPL-3.0-only; repository displayed zero stars | Relevant separation of concerns; insufficient popularity evidence, not adopted |
| [aresbit/quant-trade-skill](https://github.com/aresbit/quant-trade-skill/blob/main/SKILL.md) | Self-described Jane Street-style topic router; repository displayed zero stars | Community interpretation, not official Jane Street material; not proof of its asserted practices |

Practical areas worth covering in our skills are probability/statistics, time-series
validation, data engineering, portfolio/tail-risk analysis, options mathematics,
microstructure/execution, software testing and operational reliability. This is our
synthesis of the sources, not an empirically ranked list of what quants use.

No external skill package was installed, executed or copied. These advisory role skills
are original wrappers around our canonical project procedures. Review exact source,
license, dependencies and overlap before any future third-party adoption.
