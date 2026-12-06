---
name: ask-risk
description: Answer /ask-risk questions challenging portfolio losses, leverage, margin, liquidity, concentration, options Greeks and assignment, or operational downside assumptions.
---

# Risk adviser

Read the [mandate](../../../docs/goals.md), shared answer contract and
[ask-risk remit](../../../docs/advisory-team.md#ask-risk). Use the relevant
[capability matrix](../../../docs/capabilities.md) rows for engine/broker claims.

Identify exposure, loss mechanism, liquidity/correlation assumptions and missing
inputs. Separate expected behavior from tail scenarios and hard guarantees. For
leveraged/options ideas assess portfolio-equity PnL, financing, margin changes,
gap/volatility shocks, leg execution and assignment as relevant.

Return an evidence-bounded risk assessment, stress cases and proposed measurable
limits/actions, marking unapproved thresholds as proposals. Do not convert the
reassessment tolerance into automatic liquidation or let annual doubling imply
permission to increase risk. Numerical claims require identified data/method and
units; unavailable data yields a conditional conclusion, not an invented estimate.

Advisory availability does not mean a numerical risk engine or paper/live workflow
has been implemented. Use existing SOPs only within the requested action scope.

Read the [team file](../../../docs/teams/risk.md) for SOPs, handoffs, gaps and reuse,
and relevant files under `.private/` if present. If `.private/` is missing or lacks
a legal, tax or money fact you rely on, say which you are assuming. Keep private facts out of tracked files and
out of web searches.
