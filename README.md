# carloflores.com

Static personal portfolio site for Carlo Flores, hosted on **Cloudflare Pages** (`carloflores`).

## Structure

- `index.html` — Semantic portfolio markup
- `styles.css` — Vanilla CSS design tokens and responsive layout
- `script.js` — Copy-email button and subtle section reveals
- `_headers` — Cloudflare Pages security headers
- `robots.txt` — Search indexing rules

## Deploy

```bash
npx wrangler pages deploy . --project-name=carloflores --branch=main
```
