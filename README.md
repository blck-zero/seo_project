# DSA Starter Hub

Static HTML/CSS/JavaScript SEO learning project, CSET489 Milestone II.

## Preview

Run `python3 -m http.server 8000` from this directory and open http://localhost:8000.
Deploy the site at the domain root (not a GitHub Pages repository subpath), because navigation uses root-relative URLs.

## Validation

Install `lxml` in your Python environment and run `python3 scripts/audit_seo.py --strict`.
The audit checks titles, descriptions, H1 counts, canonical paths, internal destinations and fragments, JSON-LD syntax, crawl files and sitemap route coverage.
Evidence is in `reports/audit-before.json`, `reports/audit-after.json` and `reports/browser-checks.json`.
A passing local audit does not establish indexing, rankings, external link health, rich-result eligibility or Core Web Vitals.

## Before deployment

The source retains the original project's `https://dsastarterhub.com` origin. Ownership and live hosting have not been verified. Replace that origin across HTML, sitemap.xml and robots.txt if your actual domain differs. Publish only the HTML page directories, css, js, assets, sitemap.xml and robots.txt; keep reports and scripts out of the public deployment.

Verify HTTPS and host cache/security headers after deployment. Submit the sitemap to your verified Search Console property. Add GA4 only with your real Measurement ID and update the privacy wording when tracking is enabled. Capture mobile PageSpeed before/after measurements using identical settings. Check the article's two external links in a browser; the SEONALabs fetch could not be verified by the research tool.

The supplied coursework template expects WordPress, an SEO plugin and an UpdraftPlus backup. This repository is static and does not satisfy those WordPress-specific requirements. Confirm the permitted architecture with your facilitator or supply the WordPress project for integration. No live deployment, Search Console submission or Google Drive sharing was performed.
