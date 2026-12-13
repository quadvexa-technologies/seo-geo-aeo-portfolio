# Case Study: Production Website & Careers Architecture — Technical SEO, GEO, AEO & Core Web Vitals (`DEMO-00`)

> **Live Production Disclosure:** Covers Quadvexa's own live public properties ([`https://quadvexa.com`](https://quadvexa.com) and [`https://career.quadvexa.com`](https://career.quadvexa.com)). Search Console (`sc-domain:quadvexa.com`) and Bing Webmaster baselines are continuously monitored post-release rather than claimed as finished commercial ROI, and full private application backend/Worker source/secrets remain intentionally undisclosed.

---

## 1. Executive Summary
- **Platforms & Architecture:** React `19.3.1` + Vite `8.3.5` prerendered static build + Firebase Hosting (`26` main routes + `1` careers portal) + edge-protected Cloudflare Workers (`quadvexa-api` assistant + `quadvexa-career-api` application handler)
- **Live Verification Scope:** All `26` `quadvexa.com` sitemap routes + `https://career.quadvexa.com/` (`27` intended indexable URLs), `/digital-card` (`noindex, follow`), and genuine `404.html` boundaries
- **Headline Live Outcomes (`2026-12-11` Production Release):**
  - **`27 / 27` intended indexable live pages achieved Lighthouse `12.6.1` SEO `100` (`0` failed weighted audits)**
  - **Lighthouse `3x` Medians:** Home Desktop **`100` (`407 ms` LCP, `0 ms` TBT)** · Home Mobile **`98` (`1,737 ms` LCP)** · Internships Mobile **`97` (`1,726 ms` LCP)** · Careers Desktop **`100`** / Mobile **`99`** · **`A11y 100`, `Best Practices 100`, `CLS 0` across every tested route**
  - **Framework Readiness (`4-Layer Standard`):** Layer A Technical SEO **`14 / 14` (`100%`)**, Layer B GEO **`11 / 12` (`91.7%` overall / `11 / 11` locally controllable)**, Layer C AEO **`10 / 10` (`100%`)**, `6/6` live `axe-core` WCAG 2.1 AA scans **`0` violations**, and `9/9` live assistant prompts passing parity checks.

---

## 2. Project Background & Business Challenge
Quadvexa needed its flagship software/AI company website (`quadvexa.com`) and standalone Careers portal (`career.quadvexa.com`) to achieve spotless technical SEO, non-JS AI/search crawler clarity, smooth Light/Dark visual polish across `26+` routes, fast mobile Core Web Vitals despite 3D interactive hero scenes, and hardened spam/privacy security—all on lean Firebase Hosting + Cloudflare Workers infrastructure with zero vendor bloat.

---

## 3. Initial Technical, Visual, Performance & Security Baseline
Comprehensive production audits prior to release surfaced several interrelated issues:
- **SPA Routing & Soft-200 Risk:** Direct navigation/reload on `/internships` initially risked `404` while retired `/services/crm-erp-dashboards` risked soft-200 behavior; `career.quadvexa.com` initially shipped without a meta description and served HTML fallbacks for `/robots.txt` (`Lighthouse SEO 83`) alongside missing `width`/`height` dimensions on navbar logos.
- **Visual Consistency & Mobile Overlay Collisions:** Desktop hero `<OrbitalScene />` animations were missing on inner pages (`/about`, services, contact), navbar `.qx-nav` overflow settings risked internal scrollbars on desktop, Light Mode styling conflicted inside `/internships`, and an oversized bottom-left consent popup overlapped homepage hero CTA buttons before dismissal.
- **Performance & Worker Security Hygiene:** Mobile `/internships` suffered render blocking and LCP spikes (`~3,116 ms` in candidate QA before `content-visibility: auto`), while legacy Careers Worker configs exposed plaintext bindings and lacked per-IP rate limiting and strict preview origin blocks.

---

## 4. Key Fixes & Engineering Changes Implemented
1. **Prerendered Multi-Route HTML & Careers SEO Hygiene:** Enforced Vite build + Node `prerender.mjs` generating distinct HTML, canonical tags, and `26`-URL `sitemap.xml` plus genuine `404.html`; updated `career.quadvexa.com` with valid plain-text `robots.txt`, `sitemap.xml`, `579x431` dimensions, accessible `>= 4.5:1` contrast, `2.5.3` label parity, and `noindex`-safe production verification gates.
2. **UI Consistency, Light/Dark Themes & Consent Placement:** Restored consistent `<OrbitalScene />` components cleanly across `23` marketing routes, harmonized Light/Dark tokens cleanly across `/internships`, fixed navbar overflow scoping by breakpoint, and moved the Consent banner to a non-occluding inline bar verified at `320–1920px`.
3. **CWV Tuning (`f618dfc8`):** Deferred WebGL/robot initialization off critical LCP paint (`~2,600 ms` / viewport scheduling + lightweight CSS fallback for reduced-motion/no-WebGL), added `.intern-section` `content-visibility: auto; contain-intrinsic-size: auto 700px` and `scrollToInternshipSection`, and served immutable hashed assets (`LCP 407 ms` Desktop / `1,702–1,997 ms` Mobile, `CLS 0`).
4. **Coordinated Assistant Parity, Turnstile & Privacy:** Synchronized `quadvexa-api` knowledge base with public website terms (`R24` no ranking guarantees, `R26` internship wording, verified phone `+91 94378 13134`), enforced opt-in GA4 gating (`0` pre-consent cookies/scripts) + URL PII parameter scrubbing, and hardened `quadvexa-career-api` with `secret_text` bindings, `CAREER_LIMITER` rate limits, and Turnstile checks (`R11` isolated QA pass).

---

## 5. Structured Data, Crawling & Indexing Architecture
- Prerendered unified `@graph` JSON-LD (`Organization` with verified LinkedIn + GitHub `sameAs`, `Khordha, Odisha, India` `PostalAddress`, `WebSite`, `BreadcrumbList`, and route-specific `Service` / `AboutPage` / `CollectionPage` / `ContactPage`) verified across all `26` `quadvexa.com` routes with zero fabricated `Review` or `JobPosting` schema.
- Plain-text `/robots.txt` explicitly welcomes `11` open-allow AI & search crawlers (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`, `Googlebot`, `Bingbot`, etc.) alongside clean `26 + 1` XML sitemaps submitted and showing `Success` in Google Search Console & Bing Webmaster Tools.

---

## 6. Before-and-After Comparison Table (`Live Production Verification`)

| Metric | Initial QA / Earlier Production Baseline | Final Live Production (`2026-12-11`) |
|---|---|---|
| Live Indexable Lighthouse SEO | Careers `83` (missing desc / invalid robots); preview channels `69` (`noindex`) | **`27 / 27` (`quadvexa.com` `26` + `career` `1`) = `100`** |
| Home Desktop Lighthouse (`3x` Med) | Baseline `99` (`CLS 0`) | **`100 / 100 / 100 / 100` (`LCP 407 ms`, `TBT 0 ms`, `CLS 0`)** |
| Home Mobile Lighthouse (`3x` Med) | Earlier `80` (`LCP ~2.9s`, `CLS 0.27`) -> hard QA fix | **`98 / 100 / 100 / 100` (`LCP 1,737 ms`, `TBT 44 ms`, `CLS 0`)** |
| Internships Mobile Lighthouse | Pre-optimization local candidate `87` (`LCP 3,116 ms`) | **`97 / 100 / 100 / 100` (`LCP 1,726 ms`, `CLS 0`)** |
| Careers Portal Desktop / Mobile | Live pre-release SEO `83`, missing logo dimensions | **Desktop `100` (`446 ms`) · Mobile `99` (`1,997 ms`), `CLS 0`, `SEO 100`** |
| Accessibility (`axe-core`) & Overflow | Unfixed contrast & consent overlap | **`6 / 6` live `axe-core` `0` fails · `0 px` overflow (`18` viewport checks)** |
| Assistant Parity (`B.10` / `C.10`) | Earlier copy out of sync | **`9 / 9` live `quadvexa-api` prompts verified on live UI** |

---

## 7. Visual Evidence & Screenshots

| Before (`Consent Overlay / Missing Sphere`) | Live Production (`https://quadvexa.com` & `career.quadvexa.com`) |
|---|---|
| ![Before Home Occlusion](evidence/screenshots/before-home-consent-occlusion.png) | ![Live Home Desktop](evidence/screenshots/live-desktop-home.png) |
| ![Before About Missing Sphere](evidence/screenshots/before-about-missing-sphere.png) | ![Live About Desktop](evidence/screenshots/live-desktop-about.png) |
| ![Live Internships](evidence/screenshots/live-desktop-internships.png) | ![Live Careers Portal](evidence/screenshots/live-desktop-careers.png) |

---

## 8. How to Reproduce / Verify Public Surface
Unlike standalone client starters, Quadvexa's live production codebase remains inside a private company repository for infrastructure security. External reviewers and prospective buyers can inspect:
- Live rendered HTML, headers, `/robots.txt`, `/sitemap.xml`, and JSON-LD directly at [`https://quadvexa.com`](https://quadvexa.com) and [`https://career.quadvexa.com`](https://career.quadvexa.com)
- Full `27`-route Lighthouse SEO & `3x` CWV summaries in [`evidence/demo-00-live-seo-summary.json`](./evidence/demo-00-live-seo-summary.json) and [`evidence/demo-00-live-perf-medians.json`](./evidence/demo-00-live-perf-medians.json)
- Companion open-source reproducible platform templates (`DEMO-01`–`DEMO-06`) linked from [`README.md`](./README.md).

---

## 9. Known Limitations & Unproven External Outcomes
- **Legacy Firebase Host `quadvexa.web.app` (`D02` / `B.12` Blocked):** Controlled by an external Firebase project (`696226244812`, `HTTP 403` to company credentials); remains cleanly flagged without access bypass.
- **Physical Device & Owner Hygiene Items Pending:** Automated desktop/mobile emulation passed cleanly, while physical-phone camera QR scanning (`/digital-card`), hardware robot audio playback (`/internships`), and recommended Resend API key rotation hygiene remain separate post-release checks.
- **Search Traffic & AI Citations Monitored Over Time (`Layer D`):** Post-release GSC & Bing checkpoints track gradual organic search visibility without claiming guaranteed SERP positions or AI citations. Full list: [`evidence/KNOWN-LIMITATIONS.md`](./evidence/KNOWN-LIMITATIONS.md).

---

## 10. Related Demonstrations & Contact
- Dynamic 1,000+ URL Directory Demo (`DEMO-06`): [`seo-demo-fastapi-directory`](https://github.com/quadvexa-technologies/seo-demo-fastapi-directory)
- Bilingual Next.js SSR+SSG Demo (`DEMO-04`): [`seo-demo-nextjs`](https://github.com/quadvexa-technologies/seo-demo-nextjs)
- WordPress (`DEMO-01`), WooCommerce (`DEMO-02`), Shopify (`DEMO-03`), & Hosted Builders (`DEMO-05`): linked cleanly in [`README.md`](./README.md)
- **Contact Quadvexa for Your Audit or Engineering Project:** [`https://quadvexa.com/contact`](https://quadvexa.com/contact)
