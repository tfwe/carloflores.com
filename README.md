# carloflores.com

Static personal portfolio site for Carlo Flores, hosted on **Cloudflare Pages** (project: `carloflores`).

## Structure

- `public/` — Static assets deployed to `https://carloflores.com` (`index.html`, `styles.css`, `script.js`, `_headers`, `robots.txt`)
- `AGENTS.md` — Guidelines and content guardrails for AI agents editing this repo
- `.github/workflows/deploy.yml` — Auto-deploys `public/` to Cloudflare Pages on pushes to `main`

## Automated Deploy Setup (One-Time)

Add these two repository secrets under **Settings → Secrets and variables → Actions**:

1. `CLOUDFLARE_ACCOUNT_ID` — Your Cloudflare Account ID
2. `CLOUDFLARE_API_TOKEN` — Scoped Cloudflare API token (**Account → Cloudflare Pages → Edit**)

Once configured, any push to `main` that changes `public/` deploys automatically — no local or agent-side Cloudflare API keys needed.

## Manual Deploy (Optional)

```bash
npx wrangler pages deploy public --project-name=carloflores --branch=main
```
