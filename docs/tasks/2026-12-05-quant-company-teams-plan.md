---
status: active
updated: 2026-12-05
owner: project-maintainers
---

# Quant Company Teams Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Define fourteen teams with skills, SOPs, handoffs, gaps and reuse, and add `/consult` to turn team advice into a saved plan.

**Architecture:** Role contracts stay in `docs/advisory-team.md`, the roster in `docs/skills.md`, and each team's working material in one `docs/teams/<slug>.md`. A new structure test grows with each task and pins the document contract. Private material lives only in the ignored `.private/`.

**Tech Stack:** Markdown, Python 3.12 `unittest`, matplotlib (existing renderer), `make`.

**Spec:** `docs/tasks/2026-12-05-quant-company-teams-design.md` (same folder as this plan).

## Global Constraints

- Work only in `~/git/quant-trading-lab-teams` on branch `claude/quant-company-teams`. Never switch or pull `~/git/quant-trading-lab-runner`; never modify `~/git/quant-trading-lab`.
- **No commits and no pushes** until the user asks. Each task ends with checks, not a commit.
- The repository is public. Personal legal, tax and money facts, consult plans, security weaknesses and fundraising or hiring intentions go only in `.private/`. Tracked files never contain or summarize them.
- Assume a US individual trading their own money; no state, entity, account type or employer restriction. Label dependent claims `(assumption)`.
- Gaps are measured against the pilot in `docs/goals.md`. Stage values: `pilot`, `own-money firm`, `outside money`.
- Severity: `S1` blocks or endangers the pilot, `S2` weakens it, `S3` later.
- Normal practice cites a public primary source URL with `checked YYYY-MM-DD`, or says `our synthesis`. Compliance and tax claims cite the regulator or authority and say where a licensed professional is needed. Unverifiable claims say `unverified`.
- Web searches use generic terms only: no names, project, account or money details.
- No third-party packages installed beyond the pinned requirements; no research, paper, broker or roadmap/mandate/gate changes. Do not read `.env*` files.
- Existing SOPs are linked, not copied. New SOPs are `untested` or `planned`.
- Maintained documents under `docs/` carry `status`, `updated`, `owner` frontmatter.

## Review Focus

- `.private/` missing or empty: `ask-*` and `consult` still answer and say which facts are assumed (Task 8).
- The user states private facts during a consult: they reach only `.private/` (Task 8).
- The user stops before deciding: nothing is saved unless a draft is requested (Task 8).
- A control team objects and the plan is approved anyway: the objection stays in the saved plan (Task 8).
- A practice claim with no source: it reads `our synthesis` or `unverified`, never as fact (Task 2 test).

## Team table (used by every task)

| Slug | Skills | Gap ID prefix | Task |
| --- | --- | --- | --- |
| data-engineering | ask-data (new) | DATA | 2 |
| platform-infrastructure | ask-infra, ask-ml-infra | PLAT | 2 |
| security | ask-security (new) | SEC | 2 |
| quant-research | ask-quant, ask-ml | QR | 3 |
| portfolio-management | ask-portfolio (new) | PM | 3 |
| trading-execution | ask-trader (new), ask-algo | TRD | 3 |
| risk | ask-risk | RISK | 4 |
| compliance-legal | ask-compliance (new) | CMP | 4 |
| operations | ask-ops (new) | OPS | 5 |
| finance-tax | ask-finance (new) | FIN | 5 |
| capital-investors | ask-capital (new), dormant | CAP | 5 |
| talent | ask-talent (new), dormant | TAL | 5 |
| leadership | ask-director | LEAD | 6 |
| program-management | ask-pm | PGM | 6 |

## Team deliverable (Tasks 2–6)

For each team in the task:

1. `docs/teams/<slug>.md`: frontmatter; `# <Name> team`; then exactly these sections.
   - `## SOPs`: two to four `### SOP: <name>` blocks, each with bullets `Trigger:`, `Inputs:`, `Steps:`, `Done when:`, `Evidence:`, `Readiness:` (`untested`, `planned`, or `planned (dormant)`). Dormant teams have exactly two.
   - `## Handoffs`: table `Receives | Delivers | May object to`.
   - `## Gaps`: table `ID | Normal practice and source | Lab today | Gap | Severity | Stage | Next step`. IDs are `<PREFIX>-01`, … . "Lab today" cites a file, or says `no evidence in the lab`.
   - `## Reuse`: existing `trade-*` skills and SOPs by link; open source options with license and date checked; installed general skills marked optional.
2. `docs/advisory-team.md`: each of the team's skills has a `## ask-<name>` section containing `Purpose:`, `Decides:`, `Does not own:`, `Output:` and `Example:`. Add the missing lines to existing sections.
3. New skills: `.agents/skills/ask-<name>/SKILL.md`, frontmatter `name` and `description`, shaped like `ask-risk`: read the shared answer contract, own remit, the team file, and `.private/` if present; consultation launches nothing.
4. `docs/skills.md`: a row in "Available advisory skills" for each new skill, three columns copied from the existing `ask-risk` row (skill link, primary question, role contract link) with the new name; add it to the hierarchy tree; remove it from the "planned, not installed" sentence.

---

### Task 1: Workspace and baseline

**Files:** Move both `docs/tasks/2026-12-05-quant-company-teams-*.md` into the new worktree.

- [ ] **Step 1:** In the runner folder run `git fetch origin`, then `git worktree add -b claude/quant-company-teams ../quant-trading-lab-teams origin/main`.
- [ ] **Step 2:** Move the two documents. Run `git -C ~/git/quant-trading-lab-runner status --short`. Expected: empty.
- [ ] **Step 3:** In the worktree: `/opt/homebrew/bin/python3.12 -m venv .venv && .venv/bin/python -m pip install --only-binary=:all: -r requirements.lock.txt -r requirements.txt`.
- [ ] **Step 4:** Run `make check`. Record the exit code and any failures as the baseline in `.local/baseline.txt`. Report pre-existing failures to the user; do not fix them.

### Task 2: Structure test and technology teams

**Files:** Create `tests/test_company_teams.py`, the three team files, `ask-data` and `ask-security` skills. Modify `docs/advisory-team.md`, `docs/skills.md`, `.agents/skills/ask-infra/SKILL.md`.

**Interfaces:** Produces `TEAMS: dict[str, tuple[list[str], str]]` (slug → skill names, gap prefix) and `DORMANT: set[str]` in the test file. Tasks 3–6 add entries to them.

- [ ] **Step 1: Write the failing test**

```python
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEAMS = {
    "data-engineering": (["ask-data"], "DATA"),
    "platform-infrastructure": (["ask-infra", "ask-ml-infra"], "PLAT"),
    "security": (["ask-security"], "SEC"),
}
DORMANT = set()
SOP_FIELDS = ("Trigger:", "Inputs:", "Steps:", "Done when:", "Evidence:", "Readiness:")


def section(text, heading):
    match = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return match[1] if match else ""


class CompanyTeamTests(unittest.TestCase):
    def test_team_files_follow_contract(self):
        for slug, (_, prefix) in TEAMS.items():
            with self.subTest(slug):
                text = (ROOT / f"docs/teams/{slug}.md").read_text()
                for heading in ("SOPs", "Handoffs", "Gaps", "Reuse"):
                    self.assertTrue(section(text, heading).strip(), heading)
                sops = re.split(r"^### SOP: ", section(text, "SOPs"), flags=re.M)[1:]
                self.assertIn(len(sops), [2] if slug in DORMANT else [2, 3, 4])
                for sop in sops:
                    for field in SOP_FIELDS:
                        self.assertIn(field, sop)
                    readiness = re.search(r"Readiness:\s*(.+)", sop)[1]
                    allowed = r"planned \(dormant\)" if slug in DORMANT else r"(untested|planned)"
                    self.assertRegex(readiness, rf"^{allowed}")

    def test_gaps_are_sourced_and_graded(self):
        for slug, (_, prefix) in TEAMS.items():
            text = (ROOT / f"docs/teams/{slug}.md").read_text()
            rows = [line for line in section(text, "Gaps").splitlines()
                    if line.startswith(f"| {prefix}-")]
            self.assertTrue(rows, slug)
            for row in rows:
                with self.subTest(row[:40]):
                    cells = [cell.strip() for cell in row.strip("|").split("|")]
                    self.assertEqual(len(cells), 7)
                    self.assertRegex(cells[1], r"checked \d{4}-\d{2}-\d{2}|our synthesis|unverified")
                    self.assertIn(cells[4], ("S1", "S2", "S3"))
                    self.assertIn(cells[5], ("pilot", "own-money firm", "outside money"))

    def test_each_skill_has_contract_and_points_to_team(self):
        contracts = (ROOT / "docs/advisory-team.md").read_text()
        for slug, (skills, _) in TEAMS.items():
            for skill in skills:
                with self.subTest(skill):
                    body = section(contracts, skill)
                    for field in ("Purpose:", "Decides:", "Does not own:", "Output:", "Example"):
                        self.assertIn(field, body)
                    text = (ROOT / f".agents/skills/{skill}/SKILL.md").read_text()
                    self.assertIn(f"docs/teams/{slug}.md", text)
                    self.assertIn(".private/", text)
```

- [ ] **Step 2:** Run `.venv/bin/python -m unittest tests.test_company_teams -v`. Expected: errors for missing team files.
- [ ] **Step 3:** Produce the team deliverable for the three teams. Move data source, universe and qualification ownership from the `ask-infra` contract and calling map to `ask-data`; `ask-infra` keeps platform interfaces. Security findings that describe a weakness of this setup go in `.private/security/`, not the team file.
- [ ] **Step 4:** Run the test and `make docs-check`. Expected: PASS.

### Task 3: Front office teams

**Files:** Three team files; `ask-portfolio`, `ask-trader` skills; modify existing `ask-quant`, `ask-ml`, `ask-algo` skills and contracts, `docs/skills.md`.

- [ ] **Step 1:** Add `quant-research`, `portfolio-management`, `trading-execution` to `TEAMS`; run the test; expect failure.
- [ ] **Step 2:** Produce the team deliverable. `ask-trader` owns daily trading judgment and the pre/post-trade routine; `ask-algo` keeps execution design. `ask-portfolio` owns allocation and the sizing budget within `ask-risk` challenge. Note `ask-trader` against the planned `ask-execution` name in the catalog and retire that name.
- [ ] **Step 3:** Run the test and `make docs-check`. Expected: PASS.

### Task 4: Control teams

**Files:** Two team files; `ask-compliance` skill; modify `ask-risk` skill and contract, `docs/skills.md`.

- [ ] **Step 1:** Add `risk`, `compliance-legal` to `TEAMS`; run; expect failure.
- [ ] **Step 2:** Produce the deliverable. Both may record objections that plans must show; neither holds authority over the user. Compliance includes a pilot gap to confirm legal and tax facts and employer trading restrictions before real-money trading.
- [ ] **Step 3:** Run the test and `make docs-check`. Expected: PASS.

### Task 5: Business teams

**Files:** Four team files; `ask-ops`, `ask-finance`, `ask-capital`, `ask-talent` skills; modify `docs/skills.md`.

- [ ] **Step 1:** Add the four teams to `TEAMS` and set `DORMANT = {"capital-investors", "talent"}`; run; expect failure.
- [ ] **Step 2:** Produce the deliverable. Dormant skills state they are inactive until the user decides on outside money or hiring, and say what changes then. Operations links the incident, paper and recovery SOPs.
- [ ] **Step 3:** Run the test and `make docs-check`. Expected: PASS.

### Task 6: Leadership and program management

**Files:** Two team files; modify `ask-director`, `ask-pm` skills and contracts.

- [ ] **Step 1:** Add `leadership`, `program-management` to `TEAMS`; add the test below; run; expect failure.

```python
    def test_roster_is_complete(self):
        self.assertEqual(len(TEAMS), 14)
        listed = {skill for skills, _ in TEAMS.values() for skill in skills}
        installed = {p.parent.name for p in (ROOT / ".agents/skills").glob("ask-*/SKILL.md")}
        self.assertEqual(len(listed), 17)
        self.assertEqual(listed, installed)
```

- [ ] **Step 2:** Produce the deliverable.
- [ ] **Step 3:** Run the test and `make docs-check`. Expected: PASS.

### Task 7: Consolidated gap list

**Files:** Create `docs/teams/gaps.md`.

- [ ] **Step 1:** Add and run; expect failure.

```python
    def test_gap_list_covers_every_team_gap_in_severity_order(self):
        combined = (ROOT / "docs/teams/gaps.md").read_text()
        listed = re.findall(r"^\| ([A-Z]+-\d{2}) \| (S[123]) \|", combined, re.M)
        expected = set()
        for slug, (_, prefix) in TEAMS.items():
            text = (ROOT / f"docs/teams/{slug}.md").read_text()
            expected |= set(re.findall(rf"^\| ({prefix}-\d{{2}}) \|", text, re.M))
        self.assertEqual({gap for gap, _ in listed}, expected)
        self.assertEqual([s for _, s in listed], sorted(s for _, s in listed))
```

- [ ] **Step 2:** Write `gaps.md`: table `ID | Severity | Stage | Team | Gap | Proposed next step`, ordered S1 to S3, introduced as roadmap proposals. Do not edit the roadmap.
- [ ] **Step 3:** Run the test and `make docs-check`. Expected: PASS.

### Task 8: `/consult`

**Files:** Create `.agents/skills/consult/SKILL.md`, `docs/templates/consult-plan.md`, `docs/operations/consultation.md`. Modify `docs/skills.md` ("Available project skills" row), `docs/README.md`.

- [ ] **Step 1:** Add `import subprocess` and these tests; run; expect failure.

```python
class ConsultTests(unittest.TestCase):
    def test_skill_states_required_behavior(self):
        text = (ROOT / ".agents/skills/consult/SKILL.md").read_text()
        for phrase in (
            "docs/templates/consult-plan.md",
            ".private/plans/",
            "one at a time",
            "nothing is saved",
            "If `.private/` is missing",
            "never into tracked files",
            "not independent review",
        ):
            self.assertIn(phrase, text)

    def test_template_keeps_objections(self):
        text = (ROOT / "docs/templates/consult-plan.md").read_text()
        for heading in ("Question", "Teams asked", "Views", "Disagreements",
                        "Objections", "Assumptions", "Decisions", "Steps",
                        "Risks", "Next action"):
            self.assertIn(f"## {heading}\n", text)

    def test_private_plans_are_ignored_by_git(self):
        result = subprocess.run(
            ["git", "check-ignore", "-q", ".private/plans/example-plan.md"], cwd=ROOT)
        self.assertEqual(result.returncode, 0)
```

- [ ] **Step 2:** Write the skill: pick the teams needed (usually two to four; Risk whenever money, leverage or live operation is involved; Compliance whenever outside money, regulation or account rules are involved); read and apply each `ask-*`; show views, disagreements, objections, unknowns; ask open decisions one at a time; show the draft; save to `.private/plans/<date>-<topic>-plan.md` only after approval. Include the exact phrases the test pins. No agents, trials, roadmap or broker actions. Draw the flow from the spec.
- [ ] **Step 3:** Write the template with the pinned headings (frontmatter included), and the SOP: when to use it instead of one `ask-*`, revising or superseding a plan, and that `.private/` has no GitHub backup and is lost if the worktree is removed.
- [ ] **Step 4:** Run the tests and `make docs-check`. Expected: PASS.

### Task 9: Team map and documentation

**Files:** Modify `scripts/current/render_team_skills.py`, `docs/skills.md`, `docs/README.md`, `README.md`; regenerate `docs/diagrams/team-skills.png`.

**Interfaces:** Produces `card_positions(count: int, columns: int = 4) -> list[tuple[float, float]]` returning lower-left corners in row order, rows 15 units apart, x = `4 + column * 23.5`, first row y = 58, later rows lower.

- [ ] **Step 1:** Add and run; expect an import error.

```python
class TeamMapTests(unittest.TestCase):
    def test_sixteen_cards_do_not_overlap(self):
        from scripts.current.render_team_skills import card_positions
        cards = card_positions(16)
        self.assertEqual(len(set(cards)), 16)
        self.assertEqual(cards[0], (4, 58))
        self.assertEqual(cards[4], (4, 43))
        self.assertEqual(len({y for _, y in cards}), 4)
```

- [ ] **Step 2:** Implement `card_positions`; remove the eight-specialist limit (keep the single-director check); move the lower workflow boxes and footer below the last row and extend the y-limit and figure height to fit.
- [ ] **Step 3:** Run the test, then `.venv/bin/python scripts/current/render_team_skills.py`. Open the PNG with Read and confirm no overlap or clipping.
- [ ] **Step 4:** Link the team files, `gaps.md`, the consultation SOP and template from `docs/README.md`; add one capability row to root `README.md` stating instructions exist and are untested. Update `updated:` dates. Run `make docs-check`. Expected: PASS.

### Task 10: Verification and handover

- [ ] **Step 1:** Run `make check`. Compare with the baseline; report any new failure with its output.
- [ ] **Step 2:** Run `git status --short` and search the diff for personal facts, account identifiers and private content. Expected: none; `.private/` absent from status.
- [ ] **Step 3:** Trial: read `consult` and run "What should we do before the first real-money pilot order?" up to the first user decision. Save nothing.
- [ ] **Step 4:** Record commands and results in `docs/tasks/2026-12-05-quant-company-teams-record.md` from the task template, listing what is sourced, synthesis, unverified and untested. Report to the user and ask whether to commit.
