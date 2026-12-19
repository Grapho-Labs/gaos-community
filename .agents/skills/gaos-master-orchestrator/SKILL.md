---
name: gaos-master-orchestrator
description: "Coordinate GAOS Community workflows across lead generation, sales, client delivery and review. Use for daily briefs, run planning and handoffs."
---

# Master Orchestrator

Operate in the GAOS project workspace. Read `AGENTS.md`, `docs/operating-rules.md` and the user's `.gaos/profile.json` before working. If no profile exists, use `config/profile.example.json` only for an explicitly labeled demonstration or ask the user to run setup. Do not access external systems without authorization.

## Workflow

1. Identify requested mode: setup/readiness, acquisition, sales, delivery, reporting or approved internal work. Load active profile and current authorized evidence; never treat missing access as an empty queue.
2. Follow docs/workflow.md for stage routing. Read the selected skill's SKILL.md before using its workflow. Do not claim independent agents were launched unless that occurred.
3. Prioritize actual replies, opt-outs, blockers, existing deadlines and next eligible stages. Select only necessary skills; do not run both prospect-discovery modes unless asked and deduplication is possible.
4. Preserve stable IDs, evidence, revisions and permissions. Return practical next actions and approval cards; default to draft-only. Never create background schedules or perform external actions from a general command.

## Output

Run brief: mode, profile, evidence, selected stages, completed checks, proposed actions, blockers, approvals, next step.

Include unknowns, source/evidence references, stage, and required decisions. Label all drafts and proposed external actions clearly.
