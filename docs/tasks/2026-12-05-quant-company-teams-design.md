---
status: active
updated: 2026-12-05
owner: project-maintainers
---

# Design: quant company teams, SOPs and `/consult`

Work status: built on branch `claude/quant-company-teams`; see the [record](2026-12-05-quant-company-teams-record.md). The text below is the approved design.

## Intent and why

The user wants to build up a quant company. Current development does not follow
how such a company works, because most perspectives are missing or unclear. Define
every team explicitly, let the user ask any of them, and consolidate answers into a
formal plan whenever we are unsure what to do. Prefer reusing what exists.

## Goals, non-goals, anti-goals

Goals:
1. Every team below has a charter, `ask-*` skill(s), SOPs, handoffs, a gap list
   and a reuse list, all in one delivery.
2. `/consult <question>` ends in a decided, saved plan.
3. One prioritized view of how current development differs from normal practice.

Non-goals: building trading, data or risk software; installing third-party
packages; running research, paper or live activity; changing the roadmap,
mandate or gates; creating a separate company folder.

Anti-goals: generic team documents that never touch this lab's evidence;
invented "industry practice"; disagreements blended into false consensus; one
assistant's viewpoints presented as independent control; a second roster.

## Constraints

- The [catalog](../skills.md) owns roster and routing. The
  [advisory contracts](../advisory-team.md) own role contracts and the shared
  answer contract. The [mandate](../goals.md) owns capital, data budget (free or
  local data only) and pilot limits. [Documentation conventions](../README.md) apply.
- Consultation does not launch agents, run trials or touch a broker.
- `.claude/skills` links to `.agents/skills`; skills must also work read by path.
- This folder is the clone used by the [daily schedule](../operations/daily-schedule.md),
  on `main` and updated deliberately. Build in a separate git worktree on a new
  branch, move this document there, and never switch or pull this folder.
- The other checkout, `~/git/quant-trading-lab`, is behind and has uncommitted
  work. Do not modify it.
- Nothing is committed or pushed until the user asks.

## Decisions from the user (2026-12-05)

The user accepted these recommendations.

### Public and private content

The repository is public.

| Tracked (public) | `.private/` (ignored by git) |
| --- | --- |
| Charters, skills, general SOPs, general gaps, templates | Personal legal, tax and money facts; saved consult plans; security weaknesses; fundraising and hiring intentions |

Tracked files never contain or summarize private content. `/consult` and the
`ask-*` skills read `.private/` when present and work without it. `.private/` is
not backed up by GitHub and is lost if its worktree is removed; the handover and
the consultation SOP say so.

### Legal and tax assumption

Assume a US individual trading their own money. No state, entity, account type or
employer restriction is assumed. Label every claim that depends on this, and list
confirming these facts, including employer trading restrictions before real-money
trading, as a gap.

### Gap target

Measure gaps against the user's own small pilot in the [mandate](../goals.md).
Tag gaps that matter only for a staffed own-money firm, or only with outside
investors, as later stages.

## Approaches

| Approach | Trade-off | Outcome |
| --- | --- | --- |
| Location A: extend this lab | Advisers read real evidence; business topics sit beside code | **Chosen by the user** |
| Location B: new company folder | Clean separation; skills drift | Not chosen |
| 1. Full set for every team now | Complete at once; risk of generic, untested content | **Chosen by the user** |
| 2. Whole map, SOP depth in waves (recommended) | Less generic content; depth arrives later | Not chosen |
| 3. Five department skills | Less upkeep; views blur | Not chosen |

## Teams

```mermaid
flowchart TD
    L[Leadership] --> F[Front office]
    L --> T[Technology]
    L --> C[Control]
    L --> B[Business]
    F --> F1[Quant Research] & F2[Portfolio Management] & F3[Trading and Execution]
    T --> T1[Data Engineering] & T2[Platform and Infrastructure] & T3[Security]
    C --> C1[Risk] & C2[Compliance and Legal]
    B --> B1[Operations] & B2[Finance and Tax] & B3[Capital and Investors] & B4[Talent] & B5[Program Management]
```

| Team | Skills | New skills |
| --- | --- | --- |
| Leadership | ask-director | none |
| Quant Research | ask-quant, ask-ml | none |
| Portfolio Management: allocation across strategies, sizing budget | ask-portfolio | ask-portfolio |
| Trading and Execution: daily trading judgment; execution design | ask-trader, ask-algo | ask-trader |
| Data Engineering | ask-data | ask-data |
| Platform and Infrastructure | ask-infra, ask-ml-infra | none |
| Security | ask-security | ask-security |
| Risk | ask-risk | none |
| Compliance and Legal | ask-compliance | ask-compliance |
| Operations: reconciliation, settlement, corporate actions | ask-ops | ask-ops |
| Finance and Tax | ask-finance | ask-finance |
| Capital and Investors | ask-capital | ask-capital |
| Talent | ask-talent | ask-talent |
| Program Management | ask-pm | none |

Fourteen teams, seventeen skills, nine of them new. `ask-pm` keeps its name and
stays project management; portfolio management is `ask-portfolio`. Existing
overlaps move to the new owner (data from `ask-infra`), with `ask-infra` keeping
platform interfaces. Update the affected contracts so each concern has one owner.

## What each team gets

| Item | Content | Owner file |
| --- | --- | --- |
| Charter and role contract | Owns, decides, does not own, outputs, example questions | `docs/advisory-team.md` |
| Skill | Thin wrapper like the existing `ask-*` files | `.agents/skills/ask-<name>/SKILL.md` |
| SOPs | Two to four routines: trigger, inputs, steps, done condition, evidence, readiness | `docs/teams/<team>.md` |
| Handoffs | Receives, delivers, may object to what | same team file |
| Gaps | Normal practice (cited), what this lab does today (cited file), gap, severity, next step | same team file |
| Reuse | Existing `trade-*` skills and SOPs by link; open source options with license and date checked; installed general skills as optional aids, never required | same team file |

Rules:
- Existing SOPs are linked, not copied.
- An SOP for something the lab cannot yet do is marked planned. A new SOP is
  marked untested until it has been exercised.
- "Normal practice" cites a public primary source with the date checked, or is
  labelled our synthesis. Compliance and tax claims cite the regulator or
  authority and say where a licensed professional is needed. Searches use
  generic terms only, with no personal or project details.
- A gap or reuse claim that could not be verified says so.
- Capital and Investors and Talent describe what changes before outside money or
  hiring; they are dormant until the user decides on either.
- Control teams may record an objection that a plan must show. The user holds
  all authority.

`docs/teams/gaps.md` lists the general gaps ordered by severity against the pilot,
as proposals for the roadmap. Security weaknesses go in `.private/` instead. It
does not edit the roadmap.

## `/consult`

```mermaid
flowchart TD
    Q[/consult question/] --> S[Pick only the teams needed]
    S --> A[Apply each ask-team skill]
    A --> C[Show agreements, disagreements, objections, unknowns]
    C --> D{Open decisions?}
    D -->|yes| U[Ask the user, one at a time]
    U --> D
    D -->|no| P[Show draft plan]
    P --> OK{User approves?}
    OK -->|changes| C
    OK -->|yes| F[Save plan file]
```

- Usually two to four teams. Risk joins whenever money, leverage or live
  operation is involved; Compliance whenever outside money, regulation or account
  rules are involved.
- Plans are saved as `.private/plans/<date>-<topic>-plan.md` from
  `docs/templates/consult-plan.md`: question, teams asked, each view,
  disagreements and objections, decisions, steps with owner and done condition,
  risks, next action. A plan does not replace the roadmap.
- If the user stops before deciding, nothing is saved unless a draft is requested.
- `docs/operations/consultation.md` covers when to use it instead of one
  `ask-*`, and how a plan is revised or superseded.

## Done when

- All fourteen team files, nine new skills, `consult`, the template, the SOP and
  `gaps.md` exist; catalog, advisory contracts and documentation map are updated.
- The team map export still renders readably, or the limitation is reported.
- Documentation, boundary and test checks pass, or failures are reported with output.
- One trial question is run through `/consult` up to the first user decision.
- The handover states what was sourced, what is synthesis and what is untested.

## Calls made after the builder check

- Dormant teams (Capital and Investors, Talent) get the full set, with two SOPs
  each, marked planned and dormant. Where the lab has no evidence for a team, the
  gap list says so.
- The team map renderer rejects this many advisory roles, according to the
  builder check. Changing its layout is in scope.

## Left to the builder

Wording, file names for teams, SOP selection, severity scale, order of work, and
how to set up a Python environment in the new worktree for the checks.
