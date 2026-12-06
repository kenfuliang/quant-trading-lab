---
status: active
updated: 2026-12-05
owner: project-maintainers
---

# Task record: quant company teams and `/consult`

- Work status: complete on the branch; uncommitted, awaiting user review
- Roadmap milestone and canonical owner links: none; [catalog](../skills.md), [design](2026-12-05-quant-company-teams-design.md), [plan](2026-12-05-quant-company-teams-plan.md)
- Outcome and scope: fourteen team files, nine new `ask-*` skills, `consult`, [gap list](../teams/gaps.md), team map layout
- Current evidence and implementation inputs: `research/registry/gates.json`, `research/registry/readiness.json`, branch base `cb8ea21`
- Acceptance criteria: `tests/test_company_teams.py` and `make check`
- Failure/recovery cases: private content stays in `.private/`; nothing saved from the trial
- Implementation steps: as in the plan, inline
- Validation commands, UTC timestamps, exits, and evidence links: 2026-12-05, in the
  branch worktree: `make check` exit 0 after the review fixes; team map regenerated and
  viewed. Baseline before changes: checks passed apart from the evidence index flagging
  the two new task documents, regenerated with `research_index.py --write`
- Trial: `consult` was followed by reading it, for "What should we do before the first
  real-money pilot order?", up to the first user decision. Teams: ask-ops, ask-risk,
  ask-trader, ask-compliance. First open decision: whether to confirm broker, account
  and employer facts before further execution work. Nothing saved. Same author as the
  skill, so this is not an independent exercise
- Review: one fresh reviewer found no critical issue; ownership, assumption, private
  file, objection and citation findings were fixed with regression tests
- Documentation impact: catalog, advisory contracts, documentation map, root README
- Remaining limitations/blockers: see below
- Next action: user review, then commit if requested

## Deferred minor findings

QR-02 wording compresses its registry note; TAL-02 omits that coverage depends on
employee count; FIN-01 applies a business recordkeeping page to an individual; the
catalog has no team-to-skill roster; new hierarchy tree entries use long wording;
older contracts still overlap new owners (point-in-time data, exposure, fills); the
retired planned name `ask-execution` is not noted; CMP-01's next step omits entity.

## What is sourced, synthesis, unverified and untested

- Public sources, checked 2026-12-05 and cited in team files: FINRA Notice 15-09 and
  Rule 4210 (read in part), Federal Reserve SR 26-2, NIST CSF 2.0 (landing page only)
  and SP 800-63B (read in part), GitHub secret scanning, IRS Topic 429, recordkeeping
  and contractor pages, SEC exempt offerings and adviser registration (2011 page),
  EEOC, GIPS, Google SRE book.
- Not obtained: SEC Rule 15c3-5, SEC settlement-cycle and cash-account pages. They are not cited.
- Most "normal practice" cells are our synthesis. Severity and stage are judgement.
- "Lab today" cells rest on the gate and readiness registries, which are recorded
  judgements and were not re-verified here.
- Open source licenses came from the GitHub API on 2026-12-05; nothing was installed.
- All new SOPs and skills are untested in real use. Structure tests do not judge advice.
