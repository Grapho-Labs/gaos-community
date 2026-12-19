# Maintainer release checklist

- [x] Stage the Community Edition separately from the proprietary GAOS implementation.
- [x] Apply founder-approved MIT License, copyright 2026 Grapho Design Studio.
- [x] Create Grapho-Labs/gaos-community under organization ownership and stage source on main.
- [x] Confirm the initial package tree, local unit tests and six CI matrix checks.
- [x] Run targeted private identifier and common credential screening; exclude real profiles, reports and secrets.
- [ ] Review final documentation and the latest CI results for the release revision.
- [ ] Complete live Codex, Claude Code, Gemini CLI and Cursor smoke tests, or explicitly approve a public preview with unverified compatibility prominently disclosed.
- [ ] Confirm the exact release revision and approve public visibility. Public source may be copied or forked under MIT; changing visibility back will not recall copies.
- [ ] Configure branch and tag protections supported by the repository's GitHub plan. Keep maintainer control over the official release.
- [ ] Publish the version tag and GitHub release (use a pre-release version if releasing a preview). Verify the public repository and release links.

See [verification](verification.md), [changelog](../CHANGELOG.md) and [governance](governance.md). Never publish proprietary GAOS configurations or customer data. Public publication is a separate maintainer decision.
