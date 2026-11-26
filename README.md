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

The production origin is `https://dsa.blckzero.com`, used in canonical, social and schema URLs, sitemap.xml and robots.txt. Publish only the HTML page directories, css, js, assets, sitemap.xml and robots.txt; keep reports and scripts out of the public deployment.

Verify HTTPS and host cache/security headers after deployment. Submit the sitemap to your verified Search Console property. Google Tag Manager container `GTM-PHQGW8LW` is installed once in the head of every page using the supplied snippet. Configure and publish the Google tag with your real GA4 Measurement ID inside GTM, then verify it with Tag Assistant and GA4 Realtime. Container installation alone does not confirm GA4 collection. Update privacy details to reflect the tags you publish. Capture mobile PageSpeed before/after measurements using identical settings. Check the article's two external links in a browser; the SEONALabs fetch could not be verified by the research tool.

The supplied coursework template expects WordPress, an SEO plugin and an UpdraftPlus backup. This repository is static and does not satisfy those WordPress-specific requirements. Confirm the permitted architecture with your facilitator or supply the WordPress project for integration. No live deployment, Search Console submission or Google Drive sharing was performed.

## Performance assets

After editing `css/style.css` or `js/main.js`, run `python3 scripts/build_assets.py` and commit the generated assets and HTML together. The homepage embeds the compressed shared CSS to avoid a render-blocking stylesheet request. Other pages use content-hashed CSS, and every page uses content-hashed JavaScript, so a deployment cannot reuse stale Cloudflare/browser asset URLs. Keep previous hashed files available for previously cached HTML. The homepage trades a larger HTML response for one fewer critical network round trip; compare fresh mobile PageSpeed runs after deployment. Analytics is not delayed or disabled.
