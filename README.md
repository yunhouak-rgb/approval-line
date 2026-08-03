# The Approval Line

English-language site on how Korean companies actually work, written from an HR practitioner's seat.

## Conventions (same as dangguel-site)
- Every page is a single self-contained HTML file with **inlined CSS**. No external stylesheets.
- All pages live in `index/`. Cloudflare Pages build output directory = `index`.
- **Cloudflare build command must be left empty.**
- `_redirects` maps clean URLs to `.html` files. Do not add catch-all rules.
- `.github/workflows/seo.yml` regenerates `_redirects` and `sitemap.xml` on every push that
  touches `index/*.html`.

## Before going live
1. Replace `G-XXXXXXXXXX` in `build.py` with the new GA4 measurement ID, then `python3 pages.py`.
2. Replace `approvalline.pages.dev` with the real hostname in `build.py`, `robots.txt`,
   and `.github/workflows/seo.yml`.
3. Fill the dashed "Insert: your case" blocks — they are the only part of each page that a
   competitor cannot copy.

## Adding a page
Add a block in `pages.py`, run `python3 pages.py`, push. The workflow handles the rest.
