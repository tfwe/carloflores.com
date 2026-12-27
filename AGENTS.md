# AGENTS.md — `tfwe/carloflores.com`

Guidance for AI agents (Antigravity, Hermes, or local coding agents) working on Carlo Flores's personal portfolio.

## Repository Layout

- `public/` — **The only directory deployed to production** (`https://carloflores.com`, Cloudflare Pages project `carloflores`).
  - `public/index.html` — Semantic portfolio markup
  - `public/styles.css` — Vanilla CSS design tokens & responsive layout
  - `public/script.js` — Copy-email button & subtle scroll reveals
  - `public/_headers` — Security headers served by Cloudflare Pages
  - `public/robots.txt` — Search indexing rules
- `.github/workflows/deploy.yml` — Automated Cloudflare Pages deployment on push to `main` touching `public/**` or the workflow file.

## Deployment & Secrets

- **Never commit secrets** (no API keys, `.env` files, or SOPS private keys) — this repository is **public**.
- Do **not** ask Carlo for a Cloudflare API token to deploy static site changes. Pushing to `main` triggers GitHub Actions using encrypted repository secrets (`CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`).
- Only deploy `public/` so documentation and workflow files are never served publicly.

## Content Guardrails (Aligned with 2026-12-22 Decisions)

- **Positioning:** Early-career Security Automation, Detection Engineering & Python Backend Engineer based in **Calgary, AB** (open to remote & relocation in Canada).
- **Primary anchors:**
  - **Bell Cyber** (`09/2025 – 02/2026`) — keep as **one continuous stretch** ("Security Content Engineer (converted from SOC Analyst Co-op)"), never split into two entries.
  - **Wireless Wave** (`05/2024 – 08/2024`) — one plain line (retail technical sales; no compliance/privacy framing).
  - **Carleton University** (`09/2019 – 05/2025`) — B.C.S., Honours (AI & ML specialization).
  - **Certifications:** Microsoft **SC-200** and CrowdStrike **CCFA**.
- **Featured projects:** Keep focused on `ai-triage-agent` (with honest rules-baseline disclosure) and `calgary-permit-pipeline`. Secondary "Systems & Tooling" lists `nixos`/`pi-nixos` and `llm-arbiter`.
- **Keep off the page unless Carlo explicitly asks:** LoRA / `soc-triage-lora`, `hermes-ops-layer`, `emotion-vectors-repro`, `activation-steering-lab`, and `jobsearch-public`.
- **Contact:** Use `hi@carloflores.com`, GitHub (`https://github.com/tfwe`), and LinkedIn (`https://www.linkedin.com/in/carlo-flores/`). **Never publish Carlo's personal phone number.**
