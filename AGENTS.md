# AGENTS.md — `tfwe/carloflores.com`

Guidance for AI agents (Antigravity, Hermes, or local coding agents) working on Carlo Flores's personal portfolio.

## Repository Layout

- `public/` — **The only directory deployed to production** (`https://carloflores.com`, Cloudflare Pages project `carloflores`).
  - `public/index.html` — Semantic portfolio markup
  - `public/styles.css` — Vanilla CSS design tokens & responsive layout
  - `public/script.js` — Copy-email button & subtle scroll reveals
  - `public/_headers` — Security headers served by Cloudflare Pages
  - `public/robots.txt` — Search indexing rules
  - `public/loopgate/` — Live WebGPU digital-logic transformer demo
  - `public/writing/loopgate/` — Technical deep-dive essay on `loopgate`
- `.github/workflows/deploy.yml` — Automated Cloudflare Pages deployment on push to `main` touching `public/**` or the workflow file.

## Deployment & Secrets

- **Never commit secrets** (no API keys, `.env` files, or SOPS private keys) — this repository is **public**.
- Do **not** ask Carlo for a Cloudflare API token to deploy static site changes. Pushing to `main` triggers GitHub Actions using encrypted repository secrets (`CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`).
- Only deploy `public/` so documentation and workflow files are never served publicly.

## Content Guardrails (Aligned with 2026-12-30 AI Research Pivot)

- **Positioning:** Early-career AI Research, ML Systems & Python Engineer based in **Calgary, AB** (open to remote & relocation) — transitioning from cybersecurity toward inspectable AI systems, model security, adversarial evals, and verifiable ML systems (keep Triton/GPU kernels scoped to the loopgate card & Skills rather than site-wide H1) while keeping past Bell Cyber experience honest.
- **Primary anchors:**
  - **Bell Cyber** (`09/2025 – 02/2026`) — keep as **one continuous stretch** ("Security Content Engineer (converted from SOC Analyst Co-op)"), never split into two entries.
  - **Wireless Wave** (`05/2024 – 08/2024`) — one plain line (retail technical sales; no compliance/privacy framing).
  - **Carleton University** (`09/2019 – 05/2025`) — B.C.S., Honours (AI & ML specialization).
  - **Certifications:** CrowdStrike **CCFA** (Microsoft SC-200 expired Oct 2026 and removed).
- **Featured projects:** Lead with `loopgate` (linking to `/writing/loopgate/`, `/loopgate/`, and the live `XOR → OR` ablation), followed by `ai-triage-agent` (with honest rules-baseline disclosure) and `calgary-permit-pipeline`. Secondary "Systems & Tooling" lists `nixos`/`pi-nixos` and `llm-arbiter`.
- **Keep off the page unless Carlo explicitly asks:** LoRA / `soc-triage-lora`, `hermes-ops-layer`, `emotion-vectors-repro`, `activation-steering-lab`, and `jobsearch-public`.
- **Contact:** Use `hi@carloflores.com`, GitHub (`https://github.com/tfwe`), and LinkedIn (`https://www.linkedin.com/in/carlo-flores/`). **Never publish Carlo's personal phone number.**

## Single Source of Truth & Drift Prevention

- `profile.json` is the canonical source of truth for Carlo's positioning, active certifications, featured projects, systems/tooling repos, contact links, and excluded slugs.
- `scripts/check_profile.py` validates `profile.json` against `public/index.html` (bio length, active cert presence & expiry dates, featured/tooling repo URLs, contact links, and excluded slugs) and deterministically renders `tfwe/tfwe/README.md` via `--render-github-readme`.
- `.github/workflows/profile-ci.yml` runs `check_profile.py` on every PR, push to `main`, and monthly on the 1st (`0 9 1 * *`) to catch expired certifications before they go stale.
- `.github/workflows/sync-github-profile.yml` automatically updates `tfwe/tfwe/README.md` on merge to `main` whenever `profile.json` changes (requires a `PROFILE_SYNC_TOKEN` repository secret with `contents:write` on `tfwe/tfwe`; skips cleanly if unset).
