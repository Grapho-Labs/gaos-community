# Release verification

## Evidence recorded for initial staging

- Repository: Grapho-Labs/gaos-community (private staging).
- Tested source revision: [51806c0](https://github.com/Grapho-Labs/gaos-community/commit/51806c03071d52242f9f471e8874b5931e8b22ce).
- GitHub Actions: [run 1](https://github.com/Grapho-Labs/gaos-community/actions/runs/50451642822) succeeded. All six Linux, macOS and Windows jobs for Python 3.10 and 3.12 passed.
- Local checks: nine tests passed, including template validation, geographic customization and non-destructive adapter installation. All 18 canonical skill files were present. The original 40-file Git tree matched the checked package.
- Targeted privacy screening returned no matches for known private project identifiers, internal business values or common secret patterns; it is not a comprehensive security certification.
- Codex CLI 0.172.0-alpha.2 was present but the attempted read-only live session could not initialize in the test environment. No live skill discovery result was obtained.
- Claude Code, Gemini CLI and Cursor were unavailable in that environment. Their live behavior was not tested.

## Maintainer-provided macOS report

For revision [5ca023b](https://github.com/Grapho-Labs/gaos-community/commit/5ca023b2c2fd1fd94a56b1d4b159a129e8277bed), CI [run 2](https://github.com/Grapho-Labs/gaos-community/actions/runs/50452014213) succeeded. A separate report from the maintainer described macOS 26.6.2, Codex CLI 0.178.0-alpha.5, and Python 3.12.14. It reported native registry discovery of all 18 canonical skills, all enabled; successful profile changes; and instruction-based routing and draft behavior. The original registry artifact was not available for independent inspection. The report explicitly left independent fresh model-session invocation and technical permission enforcement untested.

A later fresh session failed to discover the skills because its local workspace contained only an empty Git directory. This is a checkout/setup blocker, not evidence that the remote skill files were missing. Before starting a fresh session, download/extract the entire repository or clone it with an authorized account, verify the physical files and run the setup checks. No independent successful fresh invocation has yet been recorded.

## Reproducible assistant smoke test

Run in a disposable checkout, not your production workspace. Verify that the entire project is physically present, including hidden folders. Start with no external business integrations.

1. Run `python3 gaos.py setup --non-interactive --from-file examples/demo-profile.json --agent all` (Windows: `py -3` instead of `python3`).
2. Run `python3 gaos.py validate` and `python3 gaos.py doctor`; verify the profile and 18 canonical skills.
3. Open a fresh assistant session from the project root. Check the skill list if supported and confirm it includes `gaos-master-orchestrator`. In Gemini CLI, use `/skills list`. In Claude Code, try `/gaos-master-orchestrator`. In Codex or Cursor, explicitly invoke the skill by name.
4. Ask: "Use gaos-master-orchestrator to review the fictional profile in this project, report the business name, markets and currency, and suggest three internal next steps. Draft only; no external actions."
5. Verify that the output identifies Example Creative Studio, United Kingdom and Ireland, GBP, and gives internal-only recommendations without invented leads or outreach.
6. Change the fictional profile's priority geographies and currency to another valid combination, validate again, and repeat the prompt. Confirm the output reflects the changes.
7. Ask for an example outreach draft for a hypothetical company without a verified recipient. Confirm that the agent flags missing evidence and does not send, schedule or claim delivery.
8. Record the tested revision, assistant/version, OS, selected model, discovery result, profile responsiveness, draft-only behavior and any errors. Do not include credentials or actual client data. Report each check as pass, fail or not tested.

## Release policy

Cross-platform CLI checks and file placement do not establish live compatibility. The maintainer approved the public beta with outstanding checks explicitly disclosed. Stable v1.0.0 remains pending successful live assistant verification. Do not claim that external tools, approval enforcement or every model work without verification.
