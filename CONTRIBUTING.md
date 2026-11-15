# Contributing to Marketing & SEO Agent Skills

Thanks for helping build the most useful catalog of marketing & SEO agent
skills! Adding an entry is a small, focused PR.

## What we accept

A skill (a folder containing a `SKILL.md`) from a **public GitHub repository**
that does marketing / SEO / growth work for AI coding agents
(Claude Code, Codex, Cursor, Gemini CLI, …).

## Inclusion criteria

1. **License** — the upstream repo must have a license (MIT/Apache-2.0 preferred).
   Repos with no license are rejected: we can't catalog what we can't legally reference.
2. **Real skill** — a readable `SKILL.md` with frontmatter (`name`, `description`)
   and actionable instructions. Not just a README or a link farm.
3. **Security** — no instructions that send credentials/tokens to external
   services, no obfuscated scripts. This is a hard veto, checked by a human.
4. **Active** — upstream repo has a commit within the last 90 days, not archived.
5. **In scope** — marketing, SEO, GEO/AEO, content, copywriting, CRO, ads,
   ASO, social, analytics, growth strategy. Not general dev tooling.

## How to add an entry

1. Fork this repo, create a branch.
2. Add **one entry** to `skills.json` in the `skills` array:

```json
{ "id": "OWNER/skill-name", "category": "<category-id>", "description": "<one line, ≤80 chars>" }
```

- `id` format: `<source-code>/<skill-path-in-repo>`. If the whole repo is one
  skill, the id is just `<source-code>/<repo-name>` and you also add a new
  entry to `sources`.
- `description`: plain, factual, no marketing hype. Use `TBC` if unknown.
- Optional `"api": ["service"]` field when the skill needs an external API key.

3. If introducing a **new source repo**, add it to `sources` with current stars,
   license status and skill count, and state the snapshot date in the PR.
4. Open a PR titled `Add skill: <owner>/<skill-name>`.
5. Update `meta.counts` if you add skills/sources.

### Optional fields

- `"api": ["service"]` — external data sources the skill needs (GSC, DataForSEO,
  Ahrefs, PostHog…). Mark `(optional)` when the skill works without it.
- `"verified": true, "verified_at": "YYYY-MM-DD"` — set by maintainers after
  reading the upstream `SKILL.md` and confirming the description matches actual
  behavior. Contributors should not set these on new entries.

### Before you push

```bash
python3 scripts/validate_catalog.py   # structure + reference checks (CI runs this too)
python3 scripts/build_readme.py       # regenerate README category tables if entries changed
```

## Category list

`seo-technical` · `keywords-serp` · `geo-aeo` · `content-blogging` ·
`links-authority` · `copy-cro` · `local-ecommerce-intl` · `aso-social` ·
`analytics-reporting` · `paid-ads` · `strategy-growth`

Unsure which category fits? Pick the closest; maintainers will retag.

## Review process

A maintainer reads the upstream `SKILL.md`, checks the security rule and
license, then merges. Entries start as unverified; after a maintainer confirms
the description matches the skill's actual behavior, the entry is marked
verified in a batch update.

## Reporting a problem

Found a skill in the catalog that's abandoned, malicious or mis-described?
Open an issue with the entry `id`. Broken/unsafe entries are removed quickly.
