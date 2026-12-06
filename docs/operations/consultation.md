---
status: active
updated: 2026-12-05
owner: project-maintainers
---

# Consultation SOP

This file owns when to use [`/consult`](../../.agents/skills/consult/SKILL.md) and
how its plans are kept. The [catalog](../skills.md) owns the roster and the
[advisory contracts](../advisory-team.md) own the answer contract. Not yet exercised
beyond the construction trial.

## Which to use

| Situation | Use |
| --- | --- |
| One team clearly owns the question | its `/ask-*` skill |
| Unsure who owns it, teams may disagree, or you want a saved plan | `/consult` |

## Plans

- Format: [consult plan template](../templates/consult-plan.md).
- Confirmed legal, tax and money facts are kept in `.private/facts.md`, only with
  the user's agreement. `.private/` belongs to one checkout; use the same one each time.
- Location: `.private/plans/`, ignored by git. It is **not backed up by GitHub** and
  is lost if the worktree or folder holding it is removed. Copy it somewhere safe.
- A plan does not replace the [roadmap](../roadmap.md). A roadmap change is a
  separate request.
- Revise by adding a dated change to the plan. Supersede with a new plan that names
  the old one, and mark the old one superseded. Do not delete decisions, or
  any team's objection.
- Follow-up: `/ask-pm` checks each step against its done condition.
