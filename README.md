# Quadvexa — Technical SEO, GEO & AEO Engineering Portfolio (`DEMO-00` through `DEMO-06`)

Engineering clean websites isn't just design polish—search crawlers (`Google`, `Bing`) and AI answer engines (`ChatGPT Search`, `Perplexity`, `Claude Search`) require **clean server-rendered HTML**, **exact canonical & redirect hygiene**, **factual structured data**, **WCAG 2.1 AA accessibility**, **fast Core Web Vitals (`CLS 0`)**, and **privacy-respecting consent and forms**.

This repository serves as Quadvexa's central, customer-readable portfolio covering **one live production system (`DEMO-00`)** and **six reproducible platform demonstrations (`DEMO-01`–`DEMO-06`)**. Every score, metric, and limitation below is backed by verifiable machine evidence rather than ranking guarantees or fabricated numbers.

> **Honest Scope Disclosure:** Only **`DEMO-00`** ([`https://quadvexa.com`](https://quadvexa.com) & [`https://career.quadvexa.com`](https://career.quadvexa.com)) is a live production system. Demonstrations `DEMO-01`–`DEMO-06` use clearly labeled fictional businesses to prove technical engineering across WordPress, WooCommerce, Shopify, Next.js, Hosted Builders, and Database-Driven Python architectures.

- **Detailed Live Production Case Study (`DEMO-00`):** [`CASE-STUDY.md`](./CASE-STUDY.md)
- **Customer Proof Pack (`Buyer Summary`):** [`docs/CUSTOMER-PROOF-PACK.md`](./docs/CUSTOMER-PROOF-PACK.md)
- **4-Layer Assessment Standard (`How We Score`):** [`docs/ASSESSMENT-METHODOLOGY.md`](./docs/ASSESSMENT-METHODOLOGY.md)
- **Provenance & Redactions (`Source Lineage`):** [`docs/PROVENANCE-AND-REDACTIONS.md`](./docs/PROVENANCE-AND-REDACTIONS.md)
- **Book a Technical SEO Audit or Website Project:** [`https://quadvexa.com/contact`](https://quadvexa.com/contact)

---

## 1. Cross-Platform Portfolio Index (`7` Repositories)

| Track | Platform & Stack | Target Scope Verified | Headline Verified Proof | Companion Repository / Guide |
|---|---|---|---|---|
| **`DEMO-00`** *(Live)* | **React 19 · Vite Prerendered SSG · Firebase Hosting · Cloudflare Workers** (`quadvexa.com` & `career.quadvexa.com`) | `27` live indexable routes (`26` main + `1` careers) | **`27/27` live LH SEO `100`** · Desktop Perf `100` (`407–446 ms`) · Mobile `97–99` (`CLS 0`) · `14/14` SEO / `11/12` GEO (`11/11` local) / `10/10` AEO | [`CASE-STUDY.md`](./CASE-STUDY.md) · [`evidence/demo-00-live-seo-summary.json`](./evidence/demo-00-live-seo-summary.json) |
| **`DEMO-01`** | **WordPress 7.2 · Child Theme · Custom Plugin · `The SEO Framework` · `WP_CACHE`** | `14`-page local HVAC demo (*Kalinga Climate & Cooling Care*) | **`100/100/100/100`** Mobile & Desktop Lighthouse (`~101 ms` TTFB, `CLS 0`), `9/9` RankX templates `0 err/0 warn`, `0` `axe-core` fails | [`seo-demo-wordpress`](https://github.com/quadvexa-technologies/seo-demo-wordpress) |
| **`DEMO-02`** | **WooCommerce 11.3.1 HPOS · Storefront Child Theme** *(Restricted Lab Scope)* | `25` canonical products (`41`-URL sitemap + `32`-SKU RSS feed) | Solved Woo `11.3.1` crawler lockout + **`8 -> 0`** pre-consent cookies; **`8/8`** RankX `0 err`; Desktop **`98/100/100/100`** (`8` lab limits documented) | [`seo-demo-woocommerce`](https://github.com/quadvexa-technologies/seo-demo-woocommerce) |
| **`DEMO-03`** | **Shopify Dawn v16.2.0 Liquid · Shopify CLI 5.2.3** *(Dev Store Scope)* | `17`-handle winter sports demo (*PeakDrift Alpine Co.*) | Fixed Dawn critical `#Quantity` label + scroll contrast (**`0/16` `axe-core` fails**); Home Mobile **`62 -> 74`** (`SEO 100`), clean AI bot rules (`11` limits noted) | [`seo-demo-shopify`](https://github.com/quadvexa-technologies/seo-demo-shopify) |
| **`DEMO-04`** | **Next.js 16.5.1 App Router · Bilingual SSG + Request-Time SSR (`EN` / `HI`)** | `34` indexable routes + `404` untranslated boundaries | Live `force-dynamic` SSR (`6->7->6` without rebuild), `6/6` single-hop `301`s, **`34/34` LH SEO `100`**, Desktop `100`, Mobile `94–98` (`CLS 0`) | [`seo-demo-nextjs`](https://github.com/quadvexa-technologies/seo-demo-nextjs) |
| **`DEMO-05`** | **Hosted SaaS Builders (`Wix Free` · `Webflow Starter` · `Squarespace Trial`)** | Native editor controls + `3` read-only vendor showcases | Exposed free-tier indexing hazards, built-in checklist blind spots, paywalls, & platform crawler constraints across all 3 platforms | [`seo-demo-hosted-builders`](https://github.com/quadvexa-technologies/seo-demo-hosted-builders) |
| **`DEMO-06`** | **FastAPI 0.168 · SQLite 3.50 `FTS5` · Jinja2 SSR Directory** | **`1,067` indexable URLs** (`20` tracks + `/page/2..N/` + `45` redirects) | **`4.6x–142.3x` SQL speedups**, **`1,067/1,067` clean crawl**, `45/45` single-hop `301`/`410`, **`34/34` SEO `100`**, **`100/100/100/100` (`CLS 0`)**, `240/240` load `0` err | [`seo-demo-fastapi-directory`](https://github.com/quadvexa-technologies/seo-demo-fastapi-directory) |

---

## 2. How Quadvexa Audits & Scores Readiness

We never invent vanity "AI visibility scores" or mix engineering facts with unverified external traffic claims. Our [`ASSESSMENT-METHODOLOGY.md`](./docs/ASSESSMENT-METHODOLOGY.md) strictly separates:
- **Layer A — Technical SEO (`14` checks):** Crawlability, status codes (`200`/`301`/`404`/`410`), canonicals, robots/sitemaps, metadata, media sizing, internal linking, Lighthouse SEO `100`.
- **Layer B — GEO Technical & Entity Readiness (`12` checks):** Valid `@graph` JSON-LD matching visible NAP/copy, non-JS raw HTML depth, AI search vs training bot policies, provenance & assistant parity.
- **Layer C — AEO Content Readiness (`10` checks):** Answer-first opening clarity, clean heading outlines, server-rendered keyboard-accessible `<details>` FAQs, truthful scope limits.
- **Layer D — External Search & AI Outcomes:** Observational metrics (`GSC`, `Bing`, `GA4`, `CrUX`) tracked post-launch—never promised upfront.

---

## 3. Repository Contents & Quick Verification

- `CASE-STUDY.md` — Complete 10-section live production case study for **`DEMO-00`** (`quadvexa.com` & `career.quadvexa.com`)
- `docs/` — [`CUSTOMER-PROOF-PACK.md`](./docs/CUSTOMER-PROOF-PACK.md), [`ASSESSMENT-METHODOLOGY.md`](./docs/ASSESSMENT-METHODOLOGY.md), [`PROVENANCE-AND-REDACTIONS.md`](./docs/PROVENANCE-AND-REDACTIONS.md), & [`PROPOSED-WEBSITE-PORTFOLIO-SECTION.md`](./docs/PROPOSED-WEBSITE-PORTFOLIO-SECTION.md)
- `evidence/` — Live sanitized Lighthouse `12.6.1` JSON summaries (`27/27` SEO `100` + `3x` CWV medians), [`KNOWN-LIMITATIONS.md`](./evidence/KNOWN-LIMITATIONS.md), & visually inspected before/after screenshots
- `scripts/verify_clean_repo.py` — Validates JSON integrity, secret/PII hygiene, and zero broken relative links (`python scripts/verify_clean_repo.py`)

Licensed under [`LICENSE`](./LICENSE) (`MIT` for central documentation & scripts) with full multi-repo license separation documented in [`THIRD-PARTY-NOTICES.md`](./THIRD-PARTY-NOTICES.md).
