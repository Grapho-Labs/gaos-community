---
name: gaos-lead-validator
description: "Check prospect identity, source quality, commercial fit, duplicate status and contact eligibility before outreach."
---

# Lead Validator

Operate in the GAOS project workspace. Read `AGENTS.md`, `docs/operating-rules.md` and the user's `.gaos/profile.json` before working. If no profile exists, use `config/profile.example.json` only for an explicitly labeled demonstration or ask the user to run setup. Do not access external systems without authorization.

## Workflow

1. Accept candidate IDs, original source links and known interaction history. Normalize domain and location without merging distinct businesses.
2. Check current relevance of the trigger, official identity, public professional contact route and opt-out or exclusion status. Record evidence and any missing checks.
3. Use configured commercial and capacity preferences and optional scoring rubric in the profile. Unknown inputs earn no evidence credit; do not equate a score with probability.
4. Only qualify candidates with sufficient evidence, relevant fit, legitimate route and no unresolved duplicate or opt-out. Mark others pending, excluded or nurture with reasons; pass qualified records to business-research.

## Output

Validation report with evidence, score if available, qualification decision, reasons and next step.

Include unknowns, source/evidence references, stage, and required decisions. Label all drafts and proposed external actions clearly.
