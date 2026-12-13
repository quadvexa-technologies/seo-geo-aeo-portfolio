# Known Limitations & Post-Release Boundaries (2026-12-11)

All technical release gates passed within documented scope. The following explicit boundaries, unverified physical checks, and recommended post-release hygiene actions are preserved transparently without exaggeration:

1. **Legacy Firebase Host `quadvexa.web.app` (`D02` / `B.12`) — BLOCKED Outside Quadvexa Access**
   - `https://quadvexa.web.app/__/firebase/init.json` confirms the site belongs to separate Firebase project `quadvexa` (`projectNumber: 696226244812`).
   - Both `firebase projects:list` (`official company account`) and Firebase Console (`https://console.firebase.google.com/project/quadvexa/overview`) return **`HTTP 403` / no project access**, and Bing Webmaster shows `quadvexa.web.app` separately.
   - No deletion, redirect, migration, or access escalation was attempted. Until the holder of project `quadvexa` grants access, `https://quadvexa.web.app/` cannot be consolidated.

2. **`RESEND_API_KEY` Post-Exposure Rotation Hygiene — Recommended to Owner**
   - Historical `quadvexa-career-api` `v8` stored both `TURNSTILE_SECRET_KEY` and `RESEND_API_KEY` as Cloudflare `plain_text` variables.
   - `TURNSTILE_SECRET_KEY` was rotated on `Quadvexa Careers V2` and migrated to encrypted `secret_text`. `RESEND_API_KEY` was migrated from `plain_text` -> encrypted `secret_text` in Cloudflare `v10`, preserving live email continuity.
   - **Recommended hygiene:** Regenerate `RESEND_API_KEY` in the Resend dashboard and update `RESEND_API_KEY` (`secret_text`) on `quadvexa-career-api` via Cloudflare Settings so no prior plaintext key remains valid.

3. **Physical-Device Tests Not Performed in Automation Lab — Pending Owner Spot Check**
   - Automated Playwright and Lighthouse verified desktop (`1440x900`) and mobile (`390x844`) viewports, touch scroll locking, anchor scrolling, card flip QR DOM presence, and Chrome rendering.
   - Physical-phone touch ergonomics, live phone-camera QR scanning of `/digital-card`, physical mobile speaker output on `/internships` robot `"Say hello again"`, and client-side downloaded PDF file inspection of `Quadvexa-Two-Sided-Visiting-Card.pdf` (`hasVcfLink: false` — exports two-page PDF, no `.vcf` download) remain unverified by physical hardware.

4. **Turnstile Headless Automation Errors vs Live Browser Verification**
   - Under headless Playwright Chromium automation (`https://career.quadvexa.com/`), Cloudflare Turnstile's external script logs 4 DevTools-detection console entries (`%c%d font-size:0;color:transparent NaN` / `{}`) and suppresses its widget iframe (`turnstileIframeCount: 0`).
   - Zero console errors occurred across all tested `https://quadvexa.com/` desktop and mobile routes, and in real visible `authenticated owner desktop browser` Chrome, `https://career.quadvexa.com/` loaded `Quadvexa Careers V2` cleanly (`"Success!"`) and end-to-end submission succeeded (`HTTP 200`, `confirmationSent: true`).

5. **Non-Blocking Technical & Architecture Notes Preserved**
   - **Careers CSR Rendering:** `https://career.quadvexa.com/` keeps Vite client-side React rendering (`index-dF5BeMHV.js`) paired with full SEO `<meta>`, `<link rel="canonical">`, `robots.txt`, `sitemap.xml`, and genuine `404.html`, achieving Lighthouse SEO `100` and Mobile `99` / Desktop `100`.
   - **Uniform Sitemap `lastmod` (`2026-12-06`):** `check-sitemap.mjs` reports `1` warning (`24/26` URLs share `2026-12-06`). Preserved intentionally rather than fabricating per-route dates.
   - **Static `/api/internship-info` Fallback & `/digital-card` Internal Links:** `/digital-card` intentionally uses `<meta name="robots" content="noindex, follow">` while linked from the footer (generating `1` informational `noindex-linked` warning in `crawl-site.mjs`).

6. **External Search, CrUX & AI Citation Monitoring (`S02`)**
   - Technical release does not guarantee rankings, organic clicks, CrUX 28-day field data (`insufficient`), or AI citations. Initial GSC (`sc-domain:quadvexa.com`, `26` + `1` sitemaps `Success`) and Bing (`quadvexa.com`, sitemap resubmitted `12/11/2026`) baselines and **`Dec 17` / `Jan 2`** `S02` checkpoints remain active and must not be conflated with earlier pre-release impressions.
