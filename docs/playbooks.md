# Playbooks — skill combinations for complete marketing jobs

Individual skills do one thing well. These playbooks chain catalog entries into
workflows that solve a bigger job. ✅ marks entries whose descriptions are
verified against the upstream `SKILL.md`.

Status: **v0.1 suggestions** — assembled from verified entry descriptions and
upstream READMEs; not yet end-to-end tested. PRs welcome with real-world results.

---

## 1. New-site SEO launch (from zero)

For a brand-new site that needs technical foundations, then content.

| Step | Skill | What it does |
|------|-------|--------------|
| 1 | `SEO/seo-technical` ✅* | Crawl/index/render basics, agent-readiness (`seo-agentic` for llms.txt) |
| 2 | `MKT/site-architecture` | Plan site structure before content exists |
| 3 | `SEO/seo-sitemap` | Generate + validate XML sitemap |
| 4 | `SEO/seo-schema` ✅* | Structured data from day one |
| 5 | `KM/keyword-mapping` | Assign keywords to (planned) pages |
| 6 | `SEO/seo-content-brief` | Briefs for the first content batch |
| 7 | `SEO/seo-content` | Write the pages |

\* same-repo entries verified via the category's verified representative; treat
unmarked steps as unverified but low-risk.

## 2. GEO / AEO visibility program

Make the site citable by ChatGPT, Perplexity, AI Overviews, Claude.

| Step | Skill | What it does |
|------|-------|--------------|
| 1 | `SEO/seo-geo` ✅ | Audit citability, get GEO-ANALYSIS.md + readiness score |
| 2 | `RYZE/ai-visibility-audit` ✅ | 30–50 prompt panel; benchmark mentions vs competitors |
| 3 | `ILY/seo/proof-kb` | Build the citable "proof" knowledge base the audits ask for |
| 4 | `ILY/seo/block-ai-scrapers` | Decide crawler policy (don't block what you want cited) |
| 5 | `RYZE/citation-source-gap-finder` | Find the sources AI cites that you're missing |
| 6 | re-run 1–2 monthly | Track movement |

## 3. Content engine (research → publish)

| Step | Skill | What it does |
|------|-------|--------------|
| 1 | `KM/keyword-research` ✅ | Discovery → clustering → opportunity → page mapping |
| 2 | `SEO/seo-content-brief` | Brief per page |
| 3 | `ILY/content/unslop-seo` | Keep AI drafts off the "AI slop" pattern |
| 4 | `SEO/seo-content` | Draft |
| 5 | `ILY/seo/seo-title-optimization` | Titles that earn clicks |
| 6 | `ILY/seo/blog-refresher` | Quarterly: refresh decaying posts |

## 4. Paid-ads account rescue

For an account that spends but doesn't convert.

| Step | Skill | What it does |
|------|-------|--------------|
| 1 | `RYZE/google-ads-audit` or `RYZE/meta-ads-audit` | Platform-native audit |
| 2 | `RYZE/wasted-spend-finder` | Kill wasted spend first |
| 3 | `RYZE/quality-score-breakdown` | Fix the quality levers |
| 4 | `RYZE/ad-copy-variant-generator` | Rebuild creative |
| 5 | `RYZE/weekly-account-summary` | Keep reporting honest |

## 5. Client / stakeholder marketing audit

One report a non-marketer can act on.

| Step | Skill | What it does |
|------|-------|--------------|
| 1 | `AMC/market-audit` ✅ | Five parallel analyses → graded MARKETING-AUDIT.md |
| 2 | `ILY/seo/seo-roast` ✅ | The blunt technical layer (ships actual fixes) |
| 3 | `AMC/market-report-pdf` | Client-ready PDF |
| 4 | `WDL/one-page-marketing` ✅ | If they need strategy, not just diagnosis |

## 6. ASO for an app (pairs well with settlement/ASO data pipelines)

| Step | Skill | What it does |
|------|-------|--------------|
| 1 | `ASO1/aso-skills` | Keyword + metadata + competitor analysis |
| 2 | `MKT/aso` | General ASO workflow |
| 3 | `MKT/free-tools` | Build a free tool site to earn store/organic links |

---

## Notes

- Playbooks reference catalog ids (`SOURCE/path`) — look them up in
  [`skills.json`](../skills.json) for the upstream link and API requirements.
- Check each skill's `api` field before running: several need GSC, DataForSEO,
  Ahrefs or PostHog credentials.
- License caveat: `ILY` and `RYZE` upstream repos have no license yet — fine for
  personal use, do not redistribute their files.
