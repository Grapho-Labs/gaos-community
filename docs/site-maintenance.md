# Landing page and profile builder

The static landing page is in `docs/index.html`. Run it locally by opening that file in a browser. No external JavaScript, tracking, server-side processing or profile submission is required.

## Deploy
After maintainer review and successful CI, enable GitHub Pages from the repository settings, selecting branch `main`, folder `/docs`. Verify its actual URL and test downloads before announcing the website. A custom domain needs separate DNS setup and verification; do not assume one is already configured.

## Verify
Run `node --test tests/test-profile-builder.cjs` with Node 22+ and the existing Python suite. The embedded templates must match canonical JSON. For manual browser testing, load the fictional demo, change markets and currency, inspect and download the JSON, import it into an isolated GAOS project, verify invalid inputs prevent download, and inspect desktop/mobile layout and keyboard accessibility. No live integrations are needed.

The builder exposes common commercial and market preferences; advanced scoring, portfolio and integration preferences can be edited in the generated JSON after downloading. It does not grant authorization, estimate client budgets or convert currencies.
