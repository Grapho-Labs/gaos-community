---
name: gaos-lead-intelligence
description: "Discover evidence-backed B2B prospects matching the business profile and strategic growth objectives."
---

# Lead Intelligence

Operate in the GAOS project workspace. Read `AGENTS.md`, `docs/operating-rules.md` and the user's `.gaos/profile.json` before working. If no profile exists, use `config/profile.example.json` only for an explicitly labeled demonstration or ask the user to run setup. Do not access external systems without authorization.

## Workflow

1. Load target markets, industries, exclusions, services, decision criteria, capacity and optional opportunity count from the active profile. Ask about missing critical settings rather than assuming them.
2. Use authorized CRM exports and public business sources. Search active procurement, company announcements, expansion, launches and other relevant dated evidence. Capture source URL, observation date, trigger, organization identity and uncertainty.
3. Describe the possible service fit and value range as a hypothesis, not a prospect budget. Identify a verified professional contact route only; do not guess contact information.
4. Deduplicate against known records; route candidates to lead-validator for independent checks. Return fewer results if evidence is weak. Do not contact anyone.

## Output

Candidate register with ID, company, geography, service fit, source URLs/dates, trigger, contact route, estimates and handoff.

Include unknowns, source/evidence references, stage, and required decisions. Label all drafts and proposed external actions clearly.
