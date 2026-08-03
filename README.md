# The Approval Line

English-language site on how Korean companies actually work, written from an HR practitioner's seat.

## Deploy (Cloudflare Workers static assets)
`wrangler.jsonc` serves `index/` directly from the edge with no Worker script.
In the Cloudflare UI: connect the repo, leave **Build command empty**, leave the deploy
command as `npx wrangler deploy`. Clean URLs and the 404 page are handled by
`html_handling` / `not_found_handling` in `wrangler.jsonc`, so `_redirects` is a fallback only.

## Conventions (same as dangguel-site)
- Every page is a single self-contained HTML file with **inlined CSS**. No external stylesheets.
- All pages live in `index/`. Cloudflare Pages build output directory = `index`.
- **Cloudflare build command must be left empty.**
- Clean URLs come from `html_handling` in `wrangler.jsonc`. Do NOT add a `_redirects` file — it collides with `html_handling` and causes 307 loops.
- `.github/workflows/seo.yml` regenerates `sitemap.xml` on every push that
  touches `index/*.html`.

## Before going live
1. Replace `G-XXXXXXXXXX` in `build.py` with the new GA4 measurement ID, then `python3 pages.py`.
2. Replace `approval-line.yunhouak.workers.dev` with the real hostname in `build.py`, `robots.txt`,
   and `.github/workflows/seo.yml`.
3. Fill the dashed "Insert: your case" blocks — they are the only part of each page that a
   competitor cannot copy.

## Adding a page
Add a block in `pages.py`, run `python3 pages.py`, push. The workflow handles the rest.
