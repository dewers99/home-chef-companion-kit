#!/usr/bin/env python3
"""Standalone checker for the kit-side food-safety claims file.

Validates reference/food-safety-claims.json (vault format): every claim
supported/presently-true, scope-pinned with a checked date, evidence-linked;
every evidence item from a primary publisher with an https locator and a
review date. --render regenerates reference/food-safety-claims.md.
Exit 0 ok, 1 stale (review date passed), 2 malformed/refused.
No account, no network; the procedural floor stands without it.
"""
import argparse, datetime, json, sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
PRIMARY = ("FoodSafety.gov", "USDA", "National Center for Home Food Preservation", "CDC")

def load(path):
    try:
        return json.loads(Path(path).read_text())
    except Exception as e:
        print(f"REFUSED malformed claims file: {e}")
        sys.exit(2)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--claims", default=str(KIT / "reference/food-safety-claims.json"))
    ap.add_argument("--render", action="store_true", help="regenerate the .md view beside the claims file")
    ap.add_argument("--today", default=datetime.date.today().isoformat())
    args = ap.parse_args()

    data = load(args.claims)
    claims = data.get("claims") if isinstance(data, dict) else None
    evidence = data.get("evidence") if isinstance(data, dict) else None
    if not claims or not evidence:
        print("REFUSED claims file has no claims or no evidence")
        return 2
    by_id = {e.get("id"): e for e in evidence}
    for e in evidence:
        pub = str((e.get("provenance") or {}).get("publisher", ""))
        loc = str((e.get("custody") or {}).get("locator", ""))
        if not any(p in pub for p in PRIMARY) or not loc.startswith("https://"):
            print(f"REFUSED evidence {e.get('id')} is not primary-sourced ({pub!r})")
            return 2
    for c in claims:
        if c.get("status") != "supported" or c.get("temporal") != "presently-true":
            print(f"REFUSED claim {c.get('id')} not supported/presently-true")
            return 2
        if "checked " not in str(c.get("scope") or ""):
            print(f"REFUSED claim {c.get('id')} carries no checked-date scope pin")
            return 2
        missing = [i for i in c.get("evidence_ids", []) if i not in by_id]
        if missing or not c.get("evidence_ids"):
            print(f"REFUSED claim {c.get('id')} evidence unlinked: {missing or 'none cited'}")
            return 2
    stale = [e["id"] for e in evidence
             if str((e.get("pruning") or {}).get("review_date", "")) <= args.today]
    if stale:
        print(f"STALE evidence past review date: {','.join(stale)}")
        return 1
    if args.render:
        out = Path(args.claims).with_suffix(".md")
        lines = ["# Food-safety claims — Home Chef Companion Kit", "",
                 "Kit-side claims file in vault format. Every number traces to a",
                 "primary source; the JSON (`food-safety-claims.json`) is the",
                 "record, this page is its rendered view. Checked 2026-12-14.", "",
                 "## Claims", ""]
        for c in claims:
            lines += [f"### {c['id']} — {c['statement']}", "",
                      f"- Status: {c['status']} / {c['temporal']}",
                      f"- Scope: {c['scope']}",
                      f"- Evidence: {', '.join(c['evidence_ids'])}", ""]
        lines += ["## Evidence (primary sources)", ""]
        for e in evidence:
            p = e.get("provenance") or {}
            lines += [f"### {e['id']} — {e['title']}", "",
                      f"- Publisher: {p.get('publisher')}",
                      f"- Source: {(e.get('custody') or {}).get('locator')}",
                      f"- Review by: {(e.get('pruning') or {}).get('review_date')}", ""]
        out.write_text("\n".join(lines))
        print(f"rendered {out.name}")
    print(f"OK {len(claims)} claims, {len(evidence)} evidence, all primary-sourced")
    return 0

if __name__ == "__main__":
    sys.exit(main())
