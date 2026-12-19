# Maintainer release checklist

1. Review the source and confirm the public Community Edition scope; keep proprietary GAOS separately.
2. License approved on 19 December 2026: MIT, copyright (c) 2026 Grapho Design Studio, applying to the included Community Edition. The LICENSE file and README are updated. Confirm the exact staged content before making it public; the private implementation is excluded.
3. Confirm the repository owner/name (suggested: `gaos-community` under the Grapho-controlled GitHub account). Create a **private** repository first for staging, without an automatically generated README. Review tracked files.
4. Exclude actual profiles, reports, client data, secrets and integrations. Review Git's staged files. Use official Git authentication; never embed tokens in commands or files.
5. From the extracted root, initialize and push:

   ```sh
   git init -b main
   git add .
   git status --short
   git commit -m "Prepare GAOS Community Edition v1.0"
   git remote add origin https://github.com/YOUR-ACCOUNT/gaos-community.git
   git push -u origin main
   ```

   Replace YOUR-ACCOUNT with the verified repository owner. If a repo was previously created, do not initialize or push over its existing history.
6. Check the actual CI runs and review behavior on all platforms. Perform fresh smoke tests in Codex, Claude Code, Gemini CLI and Cursor (skill discovery, profile and draft-only output). Record actual results; do not claim untested behavior.
7. Approve the exact reviewed release, make the repository public and publish a signed or ordinary version tag/release per your chosen workflow. Verify public access and links separately.

This candidate contains no Git history or live account integration. Publishing is a separate maintainer step.
