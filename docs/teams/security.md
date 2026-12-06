---
status: active
updated: 2026-12-05
owner: project-maintainers
---

# Security team

Skills: [/ask-security](../../.agents/skills/ask-security/SKILL.md). Role contracts: [advisory team](../advisory-team.md). Roster: [catalog](../skills.md).

Owns protection of credentials, accounts, the code supply chain and recovery from compromise. Findings that describe a weakness of this particular setup are kept in `.private/security/`.

## SOPs

### SOP: Secret handling and exposure

- Trigger: A credential is added, or may have been committed or shared.
- Inputs: Where it is stored and who or what reads it.
- Steps: Keep it outside tracked files; scan before publishing; if exposed, revoke and rotate first, then clean up; record privately.
- Done when: Old credential is dead and the exposure path is closed.
- Evidence: Private incident record.
- Readiness: untested

### SOP: Account access review

- Trigger: Before a broker account holds money, then quarterly.
- Inputs: List of broker, data, code and email accounts.
- Steps: Confirm unique strong passwords, phishing-resistant second factors where offered, recovery methods and least-privilege API keys.
- Done when: Each account is reviewed or has a dated exception.
- Evidence: Private checklist.
- Readiness: planned

### SOP: Dependency change review

- Trigger: A dependency is added or upgraded.
- Inputs: Package, source, license, lock change.
- Steps: Check provenance and known vulnerabilities; install only from the pinned lock; record the decision.
- Done when: Reviewed lock change passes checks.
- Evidence: Task record.
- Readiness: untested

## Handoffs

| Receives | Delivers | May object to |
| --- | --- | --- |
| New integrations from Platform and Trading | Conditions for safe use | Credentials in tracked files or logs |
| Account list from Operations | Access review results (privately) | A pilot start without an access review |

## Gaps

Measured against the [pilot mandate](../goals.md). Severity and stage are our judgement.

| ID | Normal practice and source | Lab today | Gap | Severity | Stage | Next step |
| --- | --- | --- | --- | --- | --- | --- |
| SEC-01 | [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html), checked 2026-12-05: phishing-resistant options for stronger assurance | Key custody and two-factor review is open (`research/registry/gates.json`, G8.2) | Account protection not reviewed | S1 | pilot | Run the access review before funding |

## Reuse

- SOPs: [incident SOP](../operations/incidents.md), [local operations storage rules](../operations/local.md).
- Open source options (license checked 2026-12-05 via the GitHub API): gitleaks (MIT), Trivy (Apache-2.0), pip-audit (Apache-2.0). None is installed by this work.
- Optional installed skill: `security-review`.
