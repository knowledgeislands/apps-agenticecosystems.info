# Cloudflare

The Agentic Ecosystems microsite is deployed as a Cloudflare Worker, in the Knowledge Islands Cloudflare account, serving the static files generated in `apps/site/dist/`. The versioned Worker configuration lives in `apps/site/wrangler.jsonc`; this guide records the complementary settings owned by the Cloudflare dashboard.

Nothing here is live yet. The domain is registered; the Worker, its Workers Build and its domains are created at the first deploy.

## Workers Builds

Configure the Git-connected Workers Build from the repository root with these exact values:

- Production branch: `main`
- Build command: `bun run ki:site:build`
- Deploy command: `bun run ki:site:deploy`
- Root directory: repository root

Do not configure a Pages deploy directory. The `assets.directory` field in `apps/site/wrangler.jsonc` selects the generated output.

## Domains

The canonical domain is `agenticecosystems.info`. A proxied `www` DNS record (`AAAA 100::`) gives `www.agenticecosystems.info` an address, and a zone Single Redirect rule, `www to apex (301)`, sends it to the apex with a permanent (301) redirect that keeps the request path and query string: when `http.host eq "www.agenticecosystems.info"`, dynamic URL `wildcard_replace(http.request.full_uri, r"http*://www.agenticecosystems.info/*", r"https://agenticecosystems.info/${2}")`, status 301, preserve query string off. The record and rule live in the dashboard, not in `wrangler.jsonc`; a deploy leaves them alone (live, checked 17 December 2026).

Keep the `workers.dev` route disabled for the production service unless an operator explicitly decides to retain it as a diagnostic endpoint.

## Operations

Pushing `main` triggers Workers Builds once it is connected. Local build, audit, and conformance commands must not execute `ki:site:deploy` or `ki:site:upload`; both are credentialed remote mutations and require explicit operator authority.
