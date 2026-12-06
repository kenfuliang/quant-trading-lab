import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEAMS = {
    "data-engineering": (["ask-data"], "DATA"),
    "platform-infrastructure": (["ask-infra", "ask-ml-infra"], "PLAT"),
    "security": (["ask-security"], "SEC"),
    "quant-research": (["ask-quant", "ask-ml"], "QR"),
    "portfolio-management": (["ask-portfolio"], "PM"),
    "trading-execution": (["ask-trader", "ask-algo"], "TRD"),
    "risk": (["ask-risk"], "RISK"),
    "compliance-legal": (["ask-compliance"], "CMP"),
    "operations": (["ask-ops"], "OPS"),
    "finance-tax": (["ask-finance"], "FIN"),
    "capital-investors": (["ask-capital"], "CAP"),
    "talent": (["ask-talent"], "TAL"),
    "leadership": (["ask-director"], "LEAD"),
    "program-management": (["ask-pm"], "PGM"),
}
DORMANT = {"capital-investors", "talent"}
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
            with self.subTest(slug):
                text = (ROOT / f"docs/teams/{slug}.md").read_text()
                rows = [line for line in section(text, "Gaps").splitlines()
                        if line.startswith(f"| {prefix}-")]
                self.assertTrue(rows, slug)
                for row in rows:
                    cells = [cell.strip() for cell in row.strip("|").split("|")]
                    self.assertEqual(len(cells), 7, row)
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

    def test_roster_is_complete(self):
        self.assertEqual(len(TEAMS), 14)
        listed = {skill for skills, _ in TEAMS.values() for skill in skills}
        installed = {p.parent.name for p in (ROOT / ".agents/skills").glob("ask-*/SKILL.md")}
        self.assertEqual(len(listed), 17)
        self.assertEqual(listed, installed)

    def test_gap_list_covers_every_team_gap_in_severity_order(self):
        combined = (ROOT / "docs/teams/gaps.md").read_text()
        listed = re.findall(r"^\| ([A-Z]+-\d{2}) \| (S[123]) \|", combined, re.M)
        expected = set()
        for slug, (_, prefix) in TEAMS.items():
            text = (ROOT / f"docs/teams/{slug}.md").read_text()
            expected |= set(re.findall(rf"^\| ({prefix}-\d{{2}}) \|", text, re.M))
        self.assertEqual({gap for gap, _ in listed}, expected)
        self.assertEqual([s for _, s in listed], sorted(s for _, s in listed))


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


class TeamMapTests(unittest.TestCase):
    def test_sixteen_cards_do_not_overlap(self):
        from scripts.current.render_team_skills import card_positions
        cards = card_positions(16)
        self.assertEqual(len(set(cards)), 16)
        self.assertEqual(cards[0], (4, 58))
        self.assertEqual(cards[4], (4, 43))
        self.assertEqual(len({y for _, y in cards}), 4)


def read(path):
    return (ROOT / path).read_text()


class ReviewRegressionTests(unittest.TestCase):
    def test_data_ownership_is_not_still_claimed_by_infra(self):
        skill = read(".agents/skills/ask-infra/SKILL.md")
        self.assertNotIn("covering data acquisition", skill)
        self.assertNotIn("source/identity/calendar/actions", skill)
        catalog = read("docs/skills.md")
        self.assertNotIn("platform/data/operational design", catalog)
        self.assertIn("`ask-data`", section(catalog, "Infrastructure calling map"))

    def test_infra_no_longer_owns_security_or_incidents_alone(self):
        row = next(line for line in section(read("docs/advisory-team.md"), "ask-infra").splitlines()
                   if line.startswith("| Operations and stewardship"))
        self.assertIn("ask-security", row)
        self.assertIn("ask-ops", row)

    def test_assumptions_stated_when_fact_is_missing_not_only_folder(self):
        for path in (ROOT / ".agents/skills").glob("ask-*/SKILL.md"):
            with self.subTest(path.parent.name):
                self.assertIn("is missing or lacks", path.read_text())
        self.assertIn("is missing or lacks", read(".agents/skills/consult/SKILL.md"))

    def test_private_facts_and_drafts_have_a_destination_and_consent(self):
        text = read(".agents/skills/consult/SKILL.md")
        self.assertIn(".private/facts.md", text)
        self.assertIn("only if the user agrees", text)
        self.assertIn("-draft.md", text)

    def test_any_team_objection_survives_an_override(self):
        for path in (".agents/skills/consult/SKILL.md", "docs/templates/consult-plan.md",
                     "docs/operations/consultation.md"):
            with self.subTest(path):
                self.assertIn("any team's objection", read(path).lower())

    def test_corrected_citations(self):
        def row(slug, gap):
            return next(l for l in read(f"docs/teams/{slug}.md").splitlines() if l.startswith(f"| {gap} |"))
        self.assertIn("our synthesis", row("compliance-legal", "CMP-03").split("|")[2])
        self.assertIn("margin", row("compliance-legal", "CMP-03"))
        self.assertIn("only for a qualifying trader", row("finance-tax", "FIN-02"))
        self.assertIn("E1", row("operations", "OPS-01"))
        self.assertIn("E4", row("platform-infrastructure", "PLAT-02"))

    def test_public_security_file_omits_setup_weaknesses(self):
        text = read("docs/teams/security.md") + read("docs/teams/gaps.md")
        self.assertNotIn("Automated secret detection not verified", text)
        self.assertNotIn("no evidence in the lab of a security risk review", text)


if __name__ == "__main__":
    unittest.main()
