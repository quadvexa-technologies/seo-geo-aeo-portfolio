# Proposed Website Portfolio Section — Quadvexa Official Site (`Owner Approval Required`)

> **Governance Constraint:** This file contains a **proposed** content & layout specification for featuring Quadvexa's public GitHub SEO, GEO & AEO demonstrations cleanly on [`https://quadvexa.com/services/website-development`](https://quadvexa.com/services/website-development) or [`https://quadvexa.com/projects`](https://quadvexa.com/projects). **No production code or Firebase deployment has been touched (`main` remains at `c9da56ff`).**

---

## 1. Honesty & Compliance Design Rules
1. Label all six sandbox/showcase repositories **`Technical Demonstration`** (and **`Live Production Verified`** strictly on **`DEMO-00` Quadvexa Official Website & Careers**).
2. Cite zero unverified rankings, organic traffic multipliers, revenue claims, or client testimonials.
3. Preserve Lighthouse `100 / 98+ / 100 / 100` (`CLS 0`): render compact static cards inline via existing SSG `siteContent.js` (`0` external iframe embeds, `0` un-dimensioned third-party screenshots, `<= 4` concise bullet points per card).

---

## 2. Proposed Card Matrix Data (`siteContent.js` Compatible)

```js
export const seoPortfolioProofItems = [
  {
    id: 'demo-00-quadvexa',
    badge: 'Live Production Verified',
    title: 'Quadvexa Web & Careers Architecture',
    stack: 'React 19 · Vite SSG · Firebase Hosting · Cloudflare Workers',
    summary: '27/27 intended indexable pages scoring Lighthouse SEO 100, Mobile Performance 97–99 (CLS 0), pre-consent privacy controls, and verified Turnstile form protection.',
    repoUrl: 'https://github.com/quadvexa-technologies/seo-geo-aeo-portfolio',
  },
  {
    id: 'demo-06-fastapi',
    badge: 'Technical Demonstration (1,067 URLs)',
    title: 'AtlasLearn Dynamic Directory Architecture',
    stack: 'FastAPI · SQLite FTS5 · Jinja2 SSR',
    summary: '4.6x–142.3x indexed SQL speedups, clean pagination canonization, 45/45 single-hop redirects, 34/34 Lighthouse SEO 100, and zero WCAG A/AA errors across 1,067 URLs.',
    repoUrl: 'https://github.com/quadvexa-technologies/seo-demo-fastapi-directory',
  },
  {
    id: 'demo-04-nextjs',
    badge: 'Technical Demonstration (Bilingual SSR+SSG)',
    title: 'FlowPilot SaaS Multilingual App Router',
    stack: 'Next.js 16.5.1 · React 19 · App Router Proxy',
    summary: '34 reciprocal EN/HI routes, live request-time SSR catalog updates without rebuilding, single-hop 301s, 34/34 Lighthouse SEO 100, and Desktop 100/100/100/100.',
    repoUrl: 'https://github.com/quadvexa-technologies/seo-demo-nextjs',
  },
  {
    id: 'demo-01-wordpress',
    badge: 'Technical Demonstration (Local Service)',
    title: 'Kalinga Climate & Cooling Care',
    stack: 'WordPress 7.2 · Child Theme · Custom Plugin · WP_CACHE',
    summary: 'Zero-core-edit remediation achieving 100/100/100/100 Mobile & Desktop Lighthouse, ~101 ms cached TTFB, valid HVACBusiness @graph schema, and 0 axe-core violations.',
    repoUrl: 'https://github.com/quadvexa-technologies/seo-demo-wordpress',
  },
  {
    id: 'demo-02-woocommerce',
    badge: 'Technical Demonstration (Restricted Lab Scope)',
    title: 'VexaCraft Outfitters E-Commerce Store',
    stack: 'WooCommerce 11.3.1 HPOS · Storefront Child Theme',
    summary: 'Resolved default store crawler lockout & pre-consent attribution cookies (8 -> 0), Desktop 98/100/100/100, 41/41 clean sitemap, and validated 32-SKU RSS XML feed.',
    repoUrl: 'https://github.com/quadvexa-technologies/seo-demo-woocommerce',
  },
  {
    id: 'demo-03-shopify',
    badge: 'Technical Demonstration (Partner Dev Store)',
    title: 'PeakDrift Alpine Co. Shopify Storefront',
    stack: 'Shopify Dawn v16.2.0 · Liquid · Shopify CLI 5.2.3',
    summary: 'Fixed Dawn critical #Quantity label & scroll-reveal contrast bugs (0/16 axe fails), eliminated empty JSON-LD placeholders, and implemented facet noindex & AI crawler rules.',
    repoUrl: 'https://github.com/quadvexa-technologies/seo-demo-shopify',
  },
  {
    id: 'demo-05-hosted-builders',
    badge: 'Capability Audit & SOP Matrix',
    title: 'Wix, Webflow & Squarespace Benchmark',
    stack: 'Wix Free · Webflow Starter · Squarespace Trial',
    summary: 'Hands-on free/trial editor audit documenting plan paywalls, .webflow.io staging indexing risks, Squarespace binary crawler limits, and native audit blind spots.',
    repoUrl: 'https://github.com/quadvexa-technologies/seo-demo-hosted-builders',
  },
];
```

---

## 3. Approval Checklist Before Website Integration
- [ ] Owner confirms publication visibility of all 7 GitHub repositories under `@quadvexa-technologies`.
- [ ] Owner approves displaying cross-platform demonstration cards alongside **Quadvexa Live Website Architecture** on `/services/website-development` and `/projects`.
- [ ] Run standard `npm run verify:release` (`26+` route SEO/axe/Perf parity check) prior to Firebase preview & promotion.
