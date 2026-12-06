---
name: consult
description: Use when unsure what to do and several teams may have a view. Asks the relevant ask-* advisers, shows agreements and disagreements, gets the user's decisions and saves a formal plan.
---

# Consult the teams

Turn `/consult <question>` into a plan the user has decided and approved.
See the [SOP](../../../docs/operations/consultation.md) and the
[teams and skills catalog](../../../docs/skills.md), which owns the roster.

```mermaid
flowchart TD
    Q[Question] --> S[Pick only the teams needed]
    S --> A[Apply each ask-team skill]
    A --> C[Agreements, disagreements, objections, unknowns]
    C --> D{Open decisions?}
    D -->|yes| U[Ask the user] --> D
    D -->|no| P[Show draft plan]
    P --> OK{User approves?}
    OK -->|changes| C
    OK -->|yes| F[Save plan]
```

## Steps

1. Restate the question and the activity it serves. Read current status, the
   [mandate](../../../docs/goals.md) and `.private/` files relevant to it.
   If `.private/` is missing or lacks a fact you rely on, continue and list each
   assumed legal, tax or money fact.
2. Pick the teams needed, usually two to four. Include `ask-risk` whenever money,
   leverage or live operation is involved, and `ask-compliance` whenever outside
   money, regulation or account rules are involved. Say who was picked and why.
3. For each, read its SKILL.md and apply it. These are viewpoints from one
   assistant, not independent review; say so in the result.
4. Show each view, then agreements, disagreements, objections from any team and
   unknowns. Do not blend a disagreement into a compromise nobody argued for.
5. Ask the open decisions one at a time, with a recommendation for each.
6. Show the draft using `docs/templates/consult-plan.md`.
7. Only after the user approves, save it to `.private/plans/<date>-<topic>-plan.md`.
   Any team's objection that the user overrides stays in the saved plan with the decision.

If the user stops before approving, nothing is saved unless they ask for a draft,
saved as `.private/plans/<date>-<topic>-draft.md` and marked draft.

Private facts the user states may be kept for later in `.private/facts.md`,
only if the user agrees; offer once. They go there or in the plan, never into tracked files,
and never into web searches. Consultation does not launch agents, run trials,
change the roadmap or touch a broker; carrying out a step is a separate request.
