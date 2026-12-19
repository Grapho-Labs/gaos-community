# GAOS Community Edition v1.0.0-beta.1

**Agency operations, on your terms.**

An open-source AI agency workflow library created by Grapho Design Studio and maintained by Grapho Labs.

[![GAOS local checks](https://github.com/Grapho-Labs/gaos-community/actions/workflows/test.yml/badge.svg)](https://github.com/Grapho-Labs/gaos-community/actions/workflows/test.yml)

[Download the public beta](https://github.com/Grapho-Labs/gaos-community/releases/tag/v1.0.0-beta.1) · [Quick start](#quick-start) · [Report a compatibility result](https://github.com/Grapho-Labs/gaos-community/issues/new/choose) · [Roadmap](docs/roadmap.md)

GAOS connects 18 modular workflows covering prospect discovery, validation, research, audits, outreach drafts, sales, proposals, onboarding, planning, creative production, marketing, quality assurance and delivery. Use a single orchestrator or choose an individual skill.

**Public beta:** This early-access release is intended for experimentation and community feedback, not production-critical automation. It is a separate, public-oriented adaptation of the internal GAOS architecture, not a copy of the confidential production configuration. No real client records, credentials, business targets or internal schedules are included.

## Quick start

For a fresh checkout, use the [release ZIP](https://github.com/Grapho-Labs/gaos-community/releases/tag/v1.0.0-beta.1) or clone:

```sh
git clone https://github.com/Grapho-Labs/gaos-community.git
cd gaos-community
```

The project includes a **private, local browser profile builder** in [`docs/index.html`](docs/index.html). Open that file from a complete checkout to configure your business and download a JSON profile. The builder is intended for GitHub Pages deployment after maintainer review; no hosted URL is assumed. The Python wizard below remains available.

Download the source (including its hidden `.agents/` folder), or clone the repository into a fresh directory. Ensure that `gaos.py`, `examples/demo-profile.json` and `.agents/skills/gaos-master-orchestrator/SKILL.md` are physically present before opening a new assistant session. An empty Git checkout or a GitHub connection alone cannot discover project skills.

Open this repository folder as your Codex project. The project-level skills already ship under `.agents/skills/`. Python 3.10+ is used for the optional local configuration wizard; no third-party Python packages are required.

**macOS / Linux**

```sh
python3 gaos.py setup
python3 gaos.py validate
python3 gaos.py doctor
```

**Windows PowerShell**

```powershell
py -3 gaos.py setup
py -3 gaos.py validate
py -3 gaos.py doctor
```

If Python is not installed, configure manually using [the quick-start guide](docs/quick-start.md). For Claude Code or Cursor, run the matching installer first (see [compatibility](docs/compatibility.md)). Gemini CLI uses the included canonical folder. Then open a new assistant session in this folder:

> Use gaos-master-orchestrator to review my profile and recommend the next three internal actions. Draft only.

## Make it your own

| Setting | Editable examples |
| --- | --- |
| Geography | City, region, country, worldwide, priority order |
| Target audience | Industries, customer types, exclusions |
| Business services | Design, consulting, development, marketing or your own |
| Commercial preferences | Currency, project fees, retainers |
| Revenue and growth goals | Monthly targets, six- and twelve-month targets |
| Operations | Work days, follow-up cadence, counts, capacity |
| Lead qualification | Adjustable scoring weights and optional threshold |
| Tools and language | Your chosen CRM, email, storage, research sources and languages |

Edit your private `.gaos/profile.json` anytime; no skill editing required. Empty and null fields allow you to define preferences later. Data and reports in `.gaos/` are deliberately excluded from Git.

## Beta verification status

- **Passed:** nine local checks and six CI matrix jobs on Linux, macOS and Windows with Python 3.10 and 3.12.
- **Reported passed:** native Codex registry discovery of 18 of 18 enabled project skills in an isolated macOS test project; profile edits and instruction-based workflows.
- **Outstanding:** fresh independent Codex model invocation, native live testing in Claude Code, Gemini CLI and Cursor, and technical integration/permission enforcement. A later Codex session opened an empty local checkout and could not discover the skills; use the complete project folder.

GAOS provides instruction-based approval guidance, not a technical guarantee against unauthorized actions. Keep external integrations disabled while evaluating the beta. See [verification](docs/verification.md) for the scope of the evidence.

## Documentation

- [Setup and prompts](docs/quick-start.md)
- [Workflow map and 18 skill stages](docs/workflow.md)
- [Human approval, evidence and privacy](docs/operating-rules.md)
- [Editable profile reference](config/README.md)
- [Examples](examples/README.md)
- [Cross-assistant compatibility](docs/compatibility.md)
- [Governance and contributions](docs/governance.md)
- [Maintainer release checklist](docs/release-checklist.md)
- [Release verification and assistant smoke tests](docs/verification.md)
- [Changelog](CHANGELOG.md)
- [Community roadmap](docs/roadmap.md)
- [Responsible disclosure](SECURITY.md)
- [Landing page and builder maintenance](docs/site-maintenance.md)

GAOS is not a hosted SaaS or autonomous sales engine. An assistant capable of interpreting skills is required; research and other actions require available, authorized tools. Local setup and planning are free of third-party package dependencies; AI subscriptions, APIs, hosting and integrations may have separate fees. The user remains in control of external actions.

## Development

```sh
python3 -m unittest discover -s tests -v
node --test tests/test-profile-builder.cjs
```

The initial staging revision passed the GitHub Actions matrix on Linux, macOS and Windows with Python 3.10 and 3.12. See [verification](docs/verification.md) for scope and outstanding live assistant tests.

## License

GAOS Community Edition is licensed under the [MIT License](LICENSE), copyright (c) 2026 Grapho Design Studio. The license applies to the Community Edition content included in this repository; Grapho's proprietary implementation is separate and not included. Live assistant verification continues during the public beta.
