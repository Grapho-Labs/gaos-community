# Beginner quick start

1. Install Python 3.10 or later (optional if manually editing JSON) and an AI coding assistant that supports Agent Skills. GAOS ships canonical Codex/Gemini project skills and an adapter installer for Claude Code and Cursor.
2. Download the release ZIP or clone the repository, then extract/open the **root folder** in your assistant. Keep the hidden `.agents/skills/` directory. Open a new assistant session in that folder.
3. In macOS/Linux Terminal run `python3 gaos.py setup`. In Windows PowerShell run `py -3 gaos.py setup` (or use `python` if that is your working command). Answer the prompts or press Enter for the shown defaults.
4. Change any preference later by editing `.gaos/profile.json`. Run `python3 gaos.py validate` (Windows: `py -3 gaos.py validate`) to check your profile.
5. In the assistant, ask: “Use GAOS master orchestrator for a read-only readiness review of my business profile.” Then try the examples below.

Manual configuration: copy `config/profile.example.json` to `.gaos/profile.json`; edit the copy, not the shared example. No packages or API keys are installed by the wizard.

### Example requests

- “Use gaos-lead-intelligence. Research up to five potential prospects for my top configured market. Return evidence and uncertainty, not messages.”
- “Use gaos-outreach-strategist on these validated candidates. Draft only.”
- “Use gaos-proposal-generator to draft a conditional proposal from this brief.”
- “Use gaos-master-orchestrator to prioritize today's pipeline and projects using the files I provide. Require review before any external action.”

For Codex, the skill folders are already in the project-level location. See [OpenAI's CLI installation documentation](https://developers.openai.com/api/reference/cli). For Claude Code, run `python3 gaos.py install --agent claude-code`; Cursor uses `--agent cursor`. Gemini CLI recognizes the canonical path. Windows uses `py -3`. See [agent compatibility](compatibility.md) for details and limits.

### When something is missing

If the assistant does not discover skills, check that the complete hidden folder was extracted and that the current workspace is the repository root. Start a new session. Use `doctor` for a local inventory. Research, CRM, email and creative tools depend on the assistant and authorized connections; the CLI cannot enable those tools. Provide a safe export when a live connection is unavailable.

The CLI is cross-platform Python source. This package was locally tested on Linux; macOS and Windows runtime testing remains to be completed. The included CI workflow is designed to run the test suite on all three platforms after the repository is uploaded.
