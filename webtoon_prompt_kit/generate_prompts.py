#!/usr/bin/env python3
"""
generate_prompts.py
===================
Turn a simple fill-in shots file into a full, ready-to-paste prompt set.

You only ever fill 3 columns per row: subject, environment, mood.
The script auto-attaches: the chosen art style, the fixed DNA (grading / light /
grain / mood / 9:16), a rotating composition (so no two frames match), a paired
camera, and the "no text" tail.

USAGE
-----
    python generate_prompts.py shots.csv                 # webtoon (default)
    python generate_prompts.py shots.csv --style watercolor
    python generate_prompts.py shots.csv --style oil --out prompts.md

INPUT (CSV, header row required). Only subject/environment/mood are mandatory:
    quote,subject,environment,mood,composition,camera
- quote        : optional, for your reference only (the caption you'll add later)
- composition  : optional override; leave blank to auto-rotate 1..12
- camera       : optional override; leave blank to auto-pair

OUTPUT: a Markdown file (default prompts.md) with one numbered prompt per shot,
plus a plain-text block you can copy straight into the image tool.
"""
import argparse
import csv
import sys

from style_blocks import STYLE_PRESETS, FIXED_DNA, NEGATIVE_TAIL
from menus import composition_for, camera_for


def build_prompt(style_key, idx, row):
    style = STYLE_PRESETS[style_key]
    subject = (row.get("subject") or "").strip()
    environment = (row.get("environment") or "").strip()
    mood = (row.get("mood") or "").strip()
    comp = (row.get("composition") or "").strip() or composition_for(idx)
    cam = (row.get("camera") or "").strip() or camera_for(idx)

    return (
        f"{style}. {FIXED_DNA} "
        f"SUBJECT: {subject}. "
        f"ENVIRONMENT: {environment}. "
        f"MOOD/COLOR: {mood}. "
        f"COMPOSITION: {comp}. "
        f"CAMERA: {cam}. "
        f"{NEGATIVE_TAIL}"
    )


def main():
    ap = argparse.ArgumentParser(description="Generate a cohesive prompt set.")
    ap.add_argument("shots", help="CSV shots file (quote,subject,environment,mood,...)")
    ap.add_argument("--style", default="webtoon", choices=sorted(STYLE_PRESETS),
                    help="Art style preset (default: webtoon)")
    ap.add_argument("--out", default="prompts.md", help="Output markdown file")
    args = ap.parse_args()

    with open(args.shots, newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if any((v or "").strip() for v in r.values())]

    if not rows:
        sys.exit("No shot rows found in " + args.shots)

    lines = [f"# Prompt set — style: `{args.style}`  ({len(rows)} shots)\n"]
    for i, row in enumerate(rows, start=1):
        prompt = build_prompt(args.style, i, row)
        quote = (row.get("quote") or "").strip()
        lines.append(f"## image_{i:02d}" + (f' — caption: "{quote}"' if quote else ""))
        lines.append("```text")
        lines.append(prompt)
        lines.append("```\n")

    with open(args.out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"Wrote {len(rows)} prompts -> {args.out}  (style: {args.style})")


if __name__ == "__main__":
    main()
