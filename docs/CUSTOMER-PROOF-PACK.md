# Quadvexa Technical SEO, GEO & AEO — Customer Proof Pack

> **Transparent Scope Notice:** This proof pack summarizes verifiable engineering outcomes from Quadvexa's own live websites (**`DEMO-00`**) alongside six controlled cross-platform demonstrations (**`DEMO-01` through `DEMO-06`**). Fictional demo businesses (*Kalinga Climate & Cooling Care*, *VexaCraft Outfitters*, *PeakDrift Alpine Co.*, *FlowPilot Workspace*, *Cedar & Stone Interiors*, *AtlasLearn Directory*) are **not** presented as real commercial clients or guaranteed search-ranking promises. Pricing is scoped individually per website complexity, platform tier, and audit goals rather than fixed here.

---

## 1. What Business Owners Actually Get From Technical SEO, GEO & AEO

Search engines (`Google`, `Bing`) and AI answer systems (`ChatGPT Search`, `Perplexity`, `Claude Search`, Google AI features) can only understand, index, and cite what your website cleanly renders and allows them to read:
1. **Clean Server-Readable HTML (`AEO` & `Technical SEO`):** Critical headlines, service explanations, comparisons, and FAQs appear in initial HTML immediately—not hidden inside broken client JavaScript shells or orphaned URLs.
2. **Accurate Indexation & Crawl Budget (`Technical SEO`):** Sitemaps list canonical, live pages only (`0` draft/admin leaks); facet filters, cart/checkout, and internal search are kept `noindex`; retired URLs resolve with clean `301`/`410` status rather than soft-200 dead ends.
3. **Unambiguous Entity & Schema Signals (`GEO`):** Verified `Organization`, `LocalBusiness`, `Service`, `Product` / `ProductGroup`, `BreadcrumbList`, and `WebSite` graphs match visible business details cleanly—with **zero fake star ratings or synthetic reviews**.
4. **Speed, Stability & WCAG 2.1 AA Accessibility (`CWV` + `axe-core`):** Fast Largest Contentful Paint, `0` layout shift (`CLS 0`), responsive mobile layout without overlapping banners, high color contrast, and keyboard-accessible controls.
5. **Opt-In Privacy & Reliable Forms (`Privacy` + `CRO`):** Zero tracking scripts before user consent, PII query parameter scrubbing (`?email=`, `?token=`), and idempotent enquiry handling so double-clicks or upstream timeouts never corrupt lead counts.

---

## 2. Proven Cross-Platform Capabilities (`7` Verified Tracks)

| Track | Platform / Stack | What Quadvexa Verified (`Concrete Proof`) | Important Boundaries Disclosed Clearly |
|---|---|---|---|
| **`DEMO-00`** *(Live Production)* | **React 19 + Vite Prerendered SSG + Firebase Hosting + Cloudflare Workers** (`quadvexa.com` & `career.quadvexa.com`) | **`27/27` live routes `Lighthouse SEO 100`**; Mobile Perf `97–99` (`LCP 1.70–1.74s`), Desktop `100` (`407–446ms`), A11y `100`, BP `100`, `CLS 0`; `14/14` SEO, `11/12` GEO (`11/11` local), `10/10` AEO; Turnstile + email delivery (`R11`) verified | Legacy `.web.app` host (`D02` `403`) outside account access; historical Resend key rotation hygiene & physical device spot checks noted separately; Search performance takes weeks/months |
| **`DEMO-01`** | **WordPress 7.2 + Child Theme + Custom Plugin + `The SEO Framework` + Atomic Cache** | `14/14` pages `0` orphans; `100/100/100/100` Mobile & Desktop Lighthouse (`CLS 0`, cached TTFB `~101ms`); `9/9` valid `@graph`; `0` `axe-core` fails; clean `.ht.sqlite` SHA-256 recovery | Validated on isolated local WASM Playground runtime without external Google Business Profile or production Apache/MySQL load |
| **`DEMO-02`** | **WooCommerce 11.3.1 HPOS + Storefront Child Theme** (`25` canonical products) | Fixed Woo `11.3.1` `coming_soon` crawler lockout; `8/8` RankX `0 err/0 warn`; `41/41` sitemap clean; `32`-SKU XML feed (`200`); `8 -> 0` pre-consent cookies; Desktop LH `98/100/100/100`; real HPOS Order `#109` | Accepted under **restricted lab scope**: `1` remaining V-neck contrast item, `2` orphan warnings, Mobile Perf `72–76` (`4.39–5.13s`), lab SQLite `ReserveStock` workaround (`not` production MySQL locking), unverified production multi-worker cache |
| **`DEMO-03`** | **Shopify Partner Store + Dawn v16.2.0 Liquid** (`17` handles, Bogus checkout) | `0` Theme Check err (`27` untouched Dawn warn); fixed `#Quantity` critical `label` & offscreen contrast (`0/16` `axe-core` fails); clean `Organization`/`BreadcrumbList`; Liquid `noindex` facet protection + AI bot `robots.txt.liquid`; Home Mobile LH `62 -> 74` (`SEO 100`); Order `#1001` & rollback | Accepted under **dev-store scope**: Product Mobile Perf `53` (`~8.32s` via CLI tunnel), password-walled sitemap `/sitemap_products_1.xml`, Shopify-controlled `/llms.txt` & `.liquid` `text/html` MIME header, Partner IDV gate for Catalog API |
| **`DEMO-04`** | **Next.js 16.5.1 App Router (Bilingual EN/HI Hybrid SSG + Request-Time SSR)** | Fixed static-only/broken build starter into `34` reciprocal EN/HI/portal routes + live `force-dynamic` SSR (`6->7->6` without rebuild); `6/6` single-hop `301`s (`skipTrailingSlashRedirect`); **`34/34` SEO `100`**, Desktop `100/100/100/100`, Mobile `94–98` (`CLS 0`); `6/6` negative defect detectors | Isolated localhost only (`Layer B.12` CDN logs N/A); pins `next@16.5.1` (`0` current vulns `2026-12-13`, must upgrade post Dec 15 `16.5.x` security release before client production) |
| **`DEMO-05`** | **Hosted Builders (`Wix Free` / `Webflow Starter` / `Squarespace 14-Day Trial`)** | Mapped real native SEO/GEO limits across all 3 editors (`2026-12-12`) + caught Webflow Starter `.webflow.io` indexing trap, Webflow `Audits` lazy-hero miss, Squarespace binary `Crawlers`-only toggle & mobile stacking, & `6/10` showcase sitemap `404`s | Sandbox limits dated `2026-12-12`; unpublished drafts do not establish live HTML output; read-only Section 17 external showcases are vendor observations, not Quadvexa client results |
| **`DEMO-06`** | **FastAPI + SQLite FTS5 + Jinja2 Dynamic Directory** (`1,067` indexable URLs) | Eliminated `1,067` missing canonicals/descs + `87` dup pagination titles; `45/45` single-hop `301`/`410`; `1,000` sitemap + chunked index; `4.6x–142.3x` `EXPLAIN QUERY PLAN` SQL speedups (`FTS5` `46.6x`); **`34/34` SEO `100`**, **`100/100/100/100` (`CLS 0`)**; `240/240` concurrent requests `0` errors (`13.38 ms` med); clean restore | Local loopback test only; `34`-route stratified Lighthouse sweep paired with `1,067`-URL HTTP/HTML crawl; single-node SQLite read ceiling vs PostgreSQL on write-heavy enterprise scale |

---

## 3. What Can Be Measured Immediately vs. Over Time

- **Immediately Measurable on Engineering Sign-Off (Days `1–7`):**
  - HTTP `200`/`301`/`404`/`410` correctness, canonical alignment, XML sitemap validity, `robots.txt` rules, raw server HTML content parity, `@graph` JSON-LD syntax, `axe-core` WCAG 2.1 AA compliance, Lighthouse Accessibility / Best Practices / SEO / Lab Performance & CLS, opt-in cookie gating, and form error/idempotency resilience.
- **Gradual Real-World Search Outcomes (Weeks `3–12+`, Strictly Un-Guaranteed):**
  - Google & Bing recrawl speed, canonical consolidation in Search Console, rich-result appearance, organic click/impression trends, Core Web Vitals 28-day field CrUX thresholds, and external AI engine citations—all depend on third-party search algorithms, domain age, competition, and consistent editorial publishing.

---

## 4. Verified Public GitHub Repositories

All seven sanitized public repositories under [`https://github.com/quadvexa-technologies`](https://github.com/quadvexa-technologies) are live, tagged (`portfolio-v1.0.0`), and verified via GitHub Actions CI:

| Track | Repository URL | Tagged Commit (`portfolio-v1.0.0`) | CI Status |
|---|---|---|---|
| **`DEMO-00` + Portal** | [`https://github.com/quadvexa-technologies/seo-geo-aeo-portfolio`](https://github.com/quadvexa-technologies/seo-geo-aeo-portfolio) | `ad6abbf6c8c4c8ce8b13657235eb0b0f551d35a5` | Verified (`success`) |
| **`DEMO-01`** *(WordPress)* | [`https://github.com/quadvexa-technologies/seo-demo-wordpress`](https://github.com/quadvexa-technologies/seo-demo-wordpress) | `28938b525b3c8f10126166169f35ab5cb7bd8714` | Verified (`success`) |
| **`DEMO-02`** *(WooCommerce)* | [`https://github.com/quadvexa-technologies/seo-demo-woocommerce`](https://github.com/quadvexa-technologies/seo-demo-woocommerce) | `76683e04e01acbf80cc24b522fb7e4b020acdeb3` | Verified (`success`) |
| **`DEMO-03`** *(Shopify)* | [`https://github.com/quadvexa-technologies/seo-demo-shopify`](https://github.com/quadvexa-technologies/seo-demo-shopify) | `05e8b8b35ce5800f086c8f98e2a159f472a7c257` | Verified (`success`) |
| **`DEMO-04`** *(Next.js)* | [`https://github.com/quadvexa-technologies/seo-demo-nextjs`](https://github.com/quadvexa-technologies/seo-demo-nextjs) | `926896e937cc002aaf109a26fecdb175977fb94c` | Verified (`success`) |
| **`DEMO-05`** *(Hosted Builders)* | [`https://github.com/quadvexa-technologies/seo-demo-hosted-builders`](https://github.com/quadvexa-technologies/seo-demo-hosted-builders) | `7160761c1556985e201639d7d357c37939be33ae` | Verified (`success`) |
| **`DEMO-06`** *(FastAPI Directory)* | [`https://github.com/quadvexa-technologies/seo-demo-fastapi-directory`](https://github.com/quadvexa-technologies/seo-demo-fastapi-directory) | `2cdb65d242b86f28e91040815103f17b528c6e94` | Verified (`success`) |

---

## 5. Next Step for Prospective Customers
Ready for an honest, engineering-led technical SEO, GEO & AEO audit on **WordPress, WooCommerce, Shopify, Next.js, React/Vite, Custom Python/Node apps, or Hosted Builders**?
- Contact Quadvexa directly: [`https://quadvexa.com/contact`](https://quadvexa.com/contact)
