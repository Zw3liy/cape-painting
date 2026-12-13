# Cloudflare Pages preview — Cape Painting

This branch is a staging deployment source only. It does not change the existing production branch or any DNS records.

## Pages build settings

- Repository: `Zw3liy/cape-painting`
- Branch to preview: `cloudflare-pages-preview`
- Root directory: `/`
- Build command: leave blank (plain static HTML)
- Build output directory: `public`

## Preview safeguards

- All pages retain `noindex,follow`.
- `public/robots.txt` disallows crawling.
- `public/_headers` emits `X-Robots-Tag: noindex` and baseline browser security headers.
- No custom domain is configured on this preview.
- No DNS, Tunnel, Oracle or email settings are changed.

## Before production

1. Review every page, image, mobile layout, menu, quote form and WhatsApp handoff.
2. Confirm the legal business name, service descriptions, service areas and contact number with the owner.
3. Review the privacy notice against actual operations.
4. Replace preview-only noindex controls with production indexing rules.
5. Add a production sitemap and canonical URLs.
6. Add `capepaintings.co.za` and `www.capepaintings.co.za` through Pages > Custom domains. Review resulting DNS changes before confirming.
7. Keep the old Tunnel DNS records unchanged until the Pages preview is approved and the Pages custom-domain activation is ready.
