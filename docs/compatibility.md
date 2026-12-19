# Agent compatibility

GAOS uses the portable Agent Skills folder format and plain Markdown. The core workflows are model-independent; results depend on the host assistant, model, tool access and permissions.

| Host | Project setup |
| --- | --- |
| Codex | Native canonical .agents/skills/ (already included) |
| Gemini CLI | Native .agents/skills/ alias (already included); trust workspace if prompted |
| Claude Code | Run the local installer to copy skills to .claude/skills/ |
| Cursor | Run the local installer to copy skills to .cursor/skills/ |
| Other assistants | Manually point the assistant to AGENTS.md, profile and relevant SKILL.md; automatic discovery is not guaranteed |

From the root use `python3 gaos.py install --agent claude-code` or `python3 gaos.py install --agent cursor`. On Windows use `py -3` instead of `python3`. Use `--agent all` to prepare both adapter directories in one command. The local installer is non-destructive; if it finds changed files, it stops rather than overwriting them. After installing, open a new assistant session from the repository root. Claude Code: try `/gaos-master-orchestrator`. Gemini CLI: `/skills list`. Codex or Cursor: name the master orchestrator skill in your prompt. Official references:

- [OpenAI Codex skill installation](https://developers.openai.com/api/reference/cli)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Gemini CLI skills](https://geminicli.com/docs/cli/skills/)
- [Cursor Agent Skills](https://cursor.com/changelog/2-4)

The adapter file placement and manifest were locally tested. A maintainer-provided Codex report recorded native discovery of all 18 project skills in an isolated macOS project, but independent fresh invocation remains unverified. Actual session discovery and live tool behavior have not been end-to-end tested on each assistant; versions and organizational settings can affect discovery. There is no claim of compatibility with every AI model, and no need for a particular model vendor to edit the profile.

For a reproducible, synthetic test procedure and recorded verification status, see [release verification](verification.md). Passing local or CI tests does not prove that an assistant discovers or follows a skill in a live session.
