#!/usr/bin/env python3
"""Derived recipe-box index for the Home Chef companion kit.

Standalone: Python 3 standard library only, no network, no account.
The kit works without this script. Where a tool can run code, this
builds a regenerable JSON index of the recipe cards — title, file,
and the diet / cuisine / occasion / equipment tags each card
already carries — so retrieval ("what's tagged weeknight + keto?")
is mechanical instead of remembered.

The cards stay the truth. The index is a derivation: disposable,
regenerable, never a second truth, and never edited by hand. Edit
a card, rebuild the index.

  build  Scan a recipe-box folder of Markdown cards, write index.
  check  Refuse if the index no longer matches the cards (stale).
  query  Print titles whose cards carry a tag (any kind).
"""
import argparse
import hashlib
import json
import os
import re
import tempfile

NOTE = ("Derived index: regenerable from the recipe cards, which stay "
        "the truth. Disposable, never a second truth, never hand-edited.")
TITLE = re.compile(r"^#\s+Recipe Card:\s*(.+?)\s*$", re.M)
TAG_LINE = re.compile(
    r"^-\s+\*\*(Diet-fit|Cuisine|Occasion|Equipment) tags:\*\*\s*(.+?)\s*$", re.M)
KINDS = {"Diet-fit": "diet", "Cuisine": "cuisine",
         "Occasion": "occasion", "Equipment": "equipment"}


def refuse(msg):
    raise SystemExit(f"refused: {msg}")


def parse_card(name, text):
    match = TITLE.search(text)
    if not match:
        return None
    tags = {kind: [] for kind in KINDS.values()}
    for label, raw in TAG_LINE.findall(text):
        raw = re.sub(r"\*\(.*?\)\*", "", raw)  # drop template asides
        values = [v.strip().lower() for v in re.split(r"[,·]", raw)]
        tags[KINDS[label]] = sorted({v for v in values if v and "…" not in v
                                     and "_" not in v})
    return {"title": match.group(1), "file": name, "tags": tags}


def build_index(box):
    if not os.path.isdir(box):
        refuse(f"recipe box is not a folder: {box}")
    recipes, sources = [], {}
    for name in sorted(os.listdir(box)):
        if not name.endswith(".md"):
            continue
        path = os.path.join(box, name)
        try:
            text = open(path, encoding="utf-8").read()
        except OSError as exc:
            refuse(f"cannot read card {path}: {exc.strerror}")
        card = parse_card(name, text)
        if card is None:
            continue
        sources[name] = hashlib.sha256(text.encode()).hexdigest()
        recipes.append(card)
    recipes.sort(key=lambda c: (c["title"].lower(), c["file"]))
    return {"derived": True, "note": NOTE, "sources": sources,
            "recipes": recipes}


def render(index):
    return json.dumps(index, indent=2, sort_keys=True) + "\n"


def write_atomic(path, text):
    folder = os.path.dirname(os.path.abspath(path))
    fd, tmp = tempfile.mkstemp(dir=folder, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(text)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def cmd_build(args):
    index = build_index(args.box)
    write_atomic(args.out, render(index))
    print(f"built {args.out}: {len(index['recipes'])} recipes "
          f"(derived; cards stay truth)")


def cmd_check(args):
    try:
        current = open(args.index, encoding="utf-8").read()
    except OSError as exc:
        refuse(f"cannot read index {args.index}: {exc.strerror}")
    if current != render(build_index(args.box)):
        refuse(f"index {args.index} is stale; rebuild it, never trust it")
    print(f"fresh: {args.index} matches the cards")


def cmd_query(args):
    try:
        index = json.load(open(args.index, encoding="utf-8"))
    except (OSError, ValueError) as exc:
        refuse(f"cannot read index {args.index}: {exc}")
    wanted = args.tag.lower()
    hits = [c for c in index.get("recipes", [])
            if any(wanted in values for values in c.get("tags", {}).values())]
    for card in hits:
        print(f"{card['title']} ({card['file']})")
    print(f"{len(hits)} recipe(s) tagged {wanted}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("build"); p.add_argument("--box", required=True)
    p.add_argument("--out", required=True)
    p = sub.add_parser("check"); p.add_argument("--box", required=True)
    p.add_argument("--index", required=True)
    p = sub.add_parser("query"); p.add_argument("--index", required=True)
    p.add_argument("--tag", required=True)
    args = parser.parse_args()
    {"build": cmd_build, "check": cmd_check, "query": cmd_query}[args.cmd](args)


if __name__ == "__main__":
    main()
