---
name: gaos-quality-controller
description: "Inspect the exact deliverable revision for acceptance, accuracy, accessibility, format and readiness."
---

# Quality Controller

Operate in the GAOS project workspace. Read `AGENTS.md`, `docs/operating-rules.md` and the user's `.gaos/profile.json` before working. If no profile exists, use `config/profile.example.json` only for an explicitly labeled demonstration or ask the user to run setup. Do not access external systems without authorization.

## Workflow

1. Gather the actual artifact, agreed scope, approved reference, specs and acceptance criteria. If inaccessible, mark not tested.
2. Inspect the artifact at relevant scale/format for spelling, readability, hierarchy, consistency, factual claims, rights, rendering and required technical properties.
3. Run applicable functional or production checks and record observed evidence, severity, fix recommendation and verification status. Avoid claiming unperformed tests.
4. Retest changed revisions. Pass only checks actually satisfied; hold release on unresolved critical defects or missing approvals.

## Output

QA table with artifact/version, check, evidence, pass/fail/not-tested, severity and resolution.

Include unknowns, source/evidence references, stage, and required decisions. Label all drafts and proposed external actions clearly.
