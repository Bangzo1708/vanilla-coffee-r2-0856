"""Luxury Vanilla Coffee Room Scent Recipe entry.

Writes a short, reproducible room-scent recipe to /output/entry.txt
when that directory exists, otherwise to ./entry.txt.
Stdlib only and deterministic: the same text is written every run.
"""

import os
import sys

ENTRY = """Noir Vanilla Café — Toasted Cardamom Simmer
Ingredients: 600 ml water; 15 g coffee beans, lightly cracked; 1 vanilla pod (3 g), split and scraped; 2 tsp dark brown sugar; 1 tsp cocoa; 3 cracked cardamom pods; 2 orange-peel strips (3 g, no pith); 0.3 g grated nutmeg; pinch of salt.
1. Toast beans and cardamom dry, medium heat, 2 minutes, shaking until fragrant; do not smoke.
2. Add everything, pod and seeds included, to a small pot; just boil, then simmer uncovered on lowest heat 25 minutes.
3. Keep warm up to 3 hours, adding 100 ml hot water hourly. Refrigerate 2 days max; re-simmer once, then discard.
Aroma: silky vanilla over toasted coffee, lifted by orange and cardamom, deepened by cocoa — balanced, warm, never bitter or cloying. Room scent only; not for skin."""


def output_path():
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    return os.path.join(".", "entry.txt")


def main():
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 800:
        print(f"entry length {len(text)} outside 1-800", file=sys.stderr)
        return 1
    # Room-scent safety guardrails from the brief.
    lowered = text.lower()
    for banned in ("essential oil", "rubbing alcohol", "apply to skin daily"):
        if banned in lowered:
            print(f"banned content present: {banned}", file=sys.stderr)
            return 1
    if "not for skin" not in lowered:
        print("missing room-scent-only note", file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(f"wrote {path}: {len(text)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
