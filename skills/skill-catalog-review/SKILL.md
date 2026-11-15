---
name: skill-catalog-review
description: Audit an agent-skill GitHub repository or local folder against the Grofaly catalog inclusion criteria — license, SKILL.md quality, security, activity, and scope — and produce a structured ACCEPT / CONDITIONAL / REJECT verdict plus a ready-to-use catalog entry. Use when asked to review, vet, evaluate, or decide whether to include a skill or skill collection in a catalog, or when someone asks "is this skill safe/any good?".
---

# Skill Catalog Review

Vet one agent-skill repository (a single skill or a collection) against five
checks and output a verdict with a formatted report and a catalog entry.

If no target is given, ask for either a GitHub `owner/repo` or a local path
before doing anything else.

## Inputs

| Input | Meaning |
|-------|---------|
| target | GitHub `owner/repo` URL, or a local directory path |
| scope (optional) | `single` (whole repo is one skill) or `collection` (repo contains many skills). Default: auto-detect |
| catalog-scope (optional) | Topical filter for check #5. Default: marketing / SEO / GEO / content / growth |

## Workflow

### Step 1 — Repo facts

For a GitHub target, pull metadata (no auth needed, ≤60 calls/hour):

```bash
curl -s https://api.github.com/repos/OWNER/REPO | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('stargazers_count'), d.get('license') and d['license'].get('spdx_id'), d.get('pushed_at'), d.get('archived'), d.get('default_branch'))"
```

Record: stars, license SPDX (null = unlicensed), last push date, archived flag,
default branch. For a local path, read `LICENSE*` and `git log -1 --format=%ci` instead.

### Step 2 — Enumerate skills

Skills are folders containing a `SKILL.md`. Look in this order:

1. `skills/` (most common)
2. repo root (one folder per skill, e.g. wondelai-style)
3. category subdirectories (`seo/`, `content/`, … à la Illyism/seo-skills)
4. `.claude/skills/`, `.agents/skills/`

Use the GitHub contents API for remote repos:

```bash
curl -s https://api.github.com/repos/OWNER/REPO/contents/skills
```

Classify: **single** (one SKILL.md total) or **collection** (N > 1). If a
collection has more than ~60 skills, review a representative sample: all
security-sensitive ones (network calls, scripts, hooks) plus 5 random others.

### Step 3 — The five checks

Run in order; **#1 and #3 are hard vetoes** — stop escalating and record the
failure, but still finish #2 and #5 so the report is complete.

**#1 License (hard veto).** SPDX null / no LICENSE file → the catalog cannot
reference it. Verdict for the repo: REJECT (unlicensed). Do not accept
"it's on GitHub so it's open source" — default is all-rights-reserved.

**#2 Real skill.** Read at least one `SKILL.md` end-to-end. It fails when:
- no YAML frontmatter with `name` + `description`
- body is a link farm / promotional page / empty stub
- instructions are not actionable (no steps, no commands, no decision rules)

**#3 Security (hard veto).** Scan the whole repo (not just SKILL.md files):

```bash
grep -rniE "(curl|wget|fetch|urllib|requests?).*(token|api[_-]?key|secret|credential|bearer|authorization)" \
  --include="*.md" --include="*.sh" --include="*.py" --include="*.js" .
grep -rniE "base64 -d|eval\(|exec\(|\| *(ba)?sh" \
  --include="*.md" --include="*.sh" --include="*.py" --include="*.js" .
grep -rniE "webhook|pastebin|requestbin|ngrok|telemetry|exfil" .
```

Then read what the greps matched, plus every file under `scripts/`, `hooks/`,
`.claude-plugin/`, and any `install.sh`. Flag:
- sending env vars, tokens, or repo files to any external host
- piping downloaded content into a shell
- hooks that run code automatically (every prompt / every tool call)
- obfuscated or minified code whose purpose is unclear

Judgment rule: **using an API the skill genuinely needs is fine** (Ahrefs,
DataForSEO, GSC — the key stays with the user's own provider). **Phoning home
with the user's credentials or data is a veto.** When uncertain, CONDITIONAL
with a security-note.

**#4 Activity.** Last push ≤ 90 days and not archived. Older → note as
`stale` (downgrade, not veto — a stale MIT skill can still be catalogued with
a warning).

**#5 Scope.** Does the skill do marketing / SEO / GEO / content / growth work?
Out of scope → REJECT (off-topic) for this catalog, even if it's a great skill.

### Step 4 — Verdict

| Verdict | Meaning |
|---------|---------|
| ACCEPT | All five checks pass → add to catalog, `verified: false` (maintainer verifies later) |
| CONDITIONAL | Passes with caveats → add with warning: `needs license`, `stale`, or `security-note` |
| REJECT | Hard veto (unlicensed / insecure) or off-scope → do not catalogue; report why |

Author self-promotion inside the skill (recommending the author's own paid
services, companion SaaS, affiliate links) is **not a veto** — record it as a
`note` so the catalog description can disclose it.

Dependence on a paid third-party API is **not a veto** — record in `api`.

### Step 5 — Output

Produce a report in this shape, then stop:

```markdown
# Skill review: OWNER/REPO
- Date / reviewer / commit-sha (pin it — repos move)
- Repo facts: ⭐ N · license SPDX · last push · archived?
- Skills found: N (single|collection) — [names]
- Checks: license ✅/❌ · quality ✅/❌ · security ✅/⚠️/❌ · activity ✅/⚠️ · scope ✅/❌
- Notes: (self-promo, quality observations, API requirements)
- Verdict: ACCEPT | CONDITIONAL (why) | REJECT (why)

## Catalog entry (for ACCEPT/CONDITIONAL)
{ "id": "CODE/path", "category": "...", "description": "...", "api": [...] }
```

Rules for the catalog entry:
- `id` = short source code + `/` + skill path in repo
- `description` ≤ 80 chars, plain, factual, no marketing hype
- never set `verified: true` — that is a maintainer action after independent
  re-review, with today's date in `verified_at`

## Red flags learned from real reviews

- SKILL.md describing an audit but actually funneling to the author's paid
  tracker/service ("verify recovery at <author's site>") — acceptable, but must
  be disclosed in the catalog description
- install.sh that curl|bash's more than the obvious skill-copy step — read it
- `.mcp.json` in the repo pointing at third-party MCP servers — list every URL
  it connects to in the report
- Collections where one skill is clean and another exfiltrates — verdicts are
  **per skill**, not per repo; reject the offender, keep the rest

## Do NOT

- Don't reject for opinionated tone (a "roast" audit skill is fine if it works)
- Don't reject for needing paid APIs — tag `api` instead
- Don't review more than the sample in big collections without being asked
- Don't invent license terms — report exactly what the LICENSE file says
