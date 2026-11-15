#!/usr/bin/env python3
"""Refresh star counts and license info for every source repo in skills.json.

Uses the public GitHub API (60 req/hr unauthenticated — 16 sources is fine).
Set GITHUB_TOKEN to raise the limit.

Run: python3 scripts/update_catalog.py
Only rewrites skills.json when something actually changed.
"""
from __future__ import annotations

import json
import os
import time
import urllib.request
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "skills.json"
API = "https://api.github.com/repos/"


def fetch(repo: str) -> dict | None:
    req = urllib.request.Request(
        API + repo,
        headers={"Accept": "application/vnd.github+json", "User-Agent": "grofaly-catalog"},
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read())
    except Exception as e:  # noqa: BLE001 — report and continue
        print(f"  ! {repo}: {e}")
        return None


def main() -> int:
    data = json.loads(CATALOG.read_text())
    today = date.today().isoformat()
    changed = []

    for code, src in data["sources"].items():
        info = fetch(src["repo"])
        time.sleep(0.3)
        if not info:
            continue
        new_stars = info.get("stargazers_count")
        lic = info.get("license")
        new_license = lic["spdx_id"] if lic and lic.get("spdx_id") not in ("NOASSERTION", "Other") else None
        if new_stars != src.get("stars"):
            changed.append(f"{code} stars: {src.get('stars')} -> {new_stars}")
            src["stars"] = new_stars
        if new_license != src.get("license"):
            changed.append(f"{code} license: {src.get('license')} -> {new_license}")
            src["license"] = new_license

    if not changed:
        print("No changes.")
        return 0

    # Flag stale snapshots: any source whose stars changed invalidates the snapshot date.
    data["meta"]["stars_snapshot"] = today
    stale_cutoff = (date.today() - timedelta(days=90)).isoformat()
    if data["meta"].get("updated", "0000") < stale_cutoff:
        changed.append(f"meta.updated is older than {stale_cutoff} — consider a full re-enumeration")

    CATALOG.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print(f"skills.json updated ({len(changed)} changes); stars_snapshot -> {today}:")
    for c in changed:
        print(f"  - {c}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
