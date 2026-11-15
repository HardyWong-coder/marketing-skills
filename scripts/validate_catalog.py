#!/usr/bin/env python3
"""Validate skills.json: structure, references, and entry format.

Run: python3 scripts/validate_catalog.py
Exits non-zero on any error. Used locally and by CI (.github/workflows/validate.yml).
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "skills.json"
ID_RE = re.compile(r"^[A-Z0-9]+/[\w./-]+$")
MAX_DESC = 160

errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def main() -> int:
    try:
        data = json.loads(CATALOG.read_text())
    except json.JSONDecodeError as e:
        print(f"FATAL: skills.json is not valid JSON: {e}")
        return 1

    sources = data.get("sources", {})
    categories = data.get("categories", {})
    skills = data.get("skills", [])
    counts = data.get("meta", {}).get("counts", {})

    if len(skills) != counts.get("skills"):
        err(f"meta.counts.skills={counts.get('skills')} but actual entries={len(skills)}")
    if len(sources) != counts.get("sources"):
        err(f"meta.counts.sources={counts.get('sources')} but actual={len(sources)}")
    if len(categories) != counts.get("categories"):
        err(f"meta.counts.categories={counts.get('categories')} but actual={len(categories)}")

    seen: set[str] = set()
    for s in skills:
        sid = s.get("id", "")
        if not ID_RE.match(sid):
            err(f"{sid or '<missing id>'}: bad id format (expected SOURCE/path)")
        if sid in seen:
            err(f"{sid}: duplicate id")
        seen.add(sid)
        if s.get("category") not in categories:
            err(f"{sid}: unknown category '{s.get('category')}'")
        if sid.split("/")[0] not in sources:
            err(f"{sid}: unknown source '{sid.split('/')[0]}'")
        desc = s.get("description", "")
        if not desc:
            err(f"{sid}: missing description")
        elif len(desc) > MAX_DESC:
            err(f"{sid}: description too long ({len(desc)} > {MAX_DESC})")
        api = s.get("api")
        if api is not None and (not isinstance(api, list) or not all(isinstance(x, str) for x in api)):
            err(f"{sid}: 'api' must be a list of strings")
        if s.get("verified") and not s.get("verified_at"):
            err(f"{sid}: verified=true requires verified_at")

    if errors:
        print(f"FAILED: {len(errors)} problem(s):")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"OK: {len(skills)} skills, {len(sources)} sources, {len(categories)} categories — all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
