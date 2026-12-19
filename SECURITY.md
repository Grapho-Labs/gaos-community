# Security and responsible disclosure

GAOS Community Edition is currently a public beta. It is a portable instruction library, not a sandbox or technical authorization system. Treat outputs as drafts, evaluate with synthetic data, and enforce integration permissions separately.

Do not store credentials or real customer data in tracked files. The local `.gaos/` folder is ignored by Git, but that does not make it a secure vault.

For vulnerabilities, prefer GitHub's private vulnerability reporting if available under the repository's Security tab. If it is not available, request a private contact route from the maintainers using a GitHub issue without exploit details, credentials, customer data or reproduction steps that expose a vulnerability. Coordinate disclosure with the maintainer before posting sensitive details.

Report affected revision, expected behavior, sanitized reproduction and potential impact privately. No response-time guarantee or bounty is offered.
