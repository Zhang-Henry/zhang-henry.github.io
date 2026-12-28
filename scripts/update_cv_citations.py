#!/usr/bin/env python3
"""Refresh the citation macros in the CV from the homepage's Scholar data.

Usage: update_cv_citations.py path/to/gs_data.json

Totals are rounded UP to the next hundred; per-paper counts to the nearest
hundred. The first-author paper list is read from the homepage script, so the
CV and the homepage always count the same papers.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEX = ROOT / "CV" / "CV_Hanrong_Zhang.tex"
HOMEPAGE_JS = ROOT / "_includes" / "fetch_google_scholar_stats.html"
ASB = "qG5_O40AAAAJ:hqOjcs7Dif8C"
COEVO = "qG5_O40AAAAJ:JV2RwH3_ST0C"


def compute(data):
    """Return the display strings for the CV (and the slides) from gs_data.json."""
    pubs = data["publications"]
    ids = re.search(r"firstAuthorIds = \[(.*?)\]", HOMEPAGE_JS.read_text(encoding="utf-8"), re.S)
    ids = re.findall(r"'([^']+)'", ids.group(1)) if ids else []
    # A paper that is not on the Scholar profile counts as 0, as on the homepage.
    missing = [i for i in ids if i not in pubs]
    if missing:
        print(f"Not on the Scholar profile, counted as 0: {missing}")
    if not ids or len(missing) > 2 or ASB not in pubs or COEVO not in pubs:
        sys.exit("Scholar data looks incomplete, nothing changed.")

    total, hindex = int(data["citedby"]), int(data["hindex"])
    first = sum(pubs.get(i, {}).get("num_citations") or 0 for i in ids)
    asb, coevo = (pubs[i].get("num_citations") or 0 for i in (ASB, COEVO))
    if min(total, hindex, first, asb, coevo) <= 0:
        sys.exit("Scholar data has a zero count, nothing changed.")
    print(f"Scholar: total {total}, h {hindex}, first {first}, ASB {asb}, CoEvoSkills {coevo}")

    def up(n):
        return f"{-(-n // 100) * 100:,}"

    def nearest(n):
        return f"{(n + 50) // 100 * 100:,}" if n >= 100 else str(n)

    return {
        "citetotal": up(total),
        "citehindex": str(hindex),
        "citefirst": up(first),
        "citeasb": nearest(asb),
        "citecoevo": nearest(coevo),
    }


def main():
    values = compute(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    old = tex = TEX.read_text(encoding="utf-8")
    for name, value in values.items():
        tex, n = re.subn(r"(\\newcommand\{\\%s\}\{)[^}]*\}" % name, lambda m: m.group(1) + value + "}", tex)
        if n != 1:
            sys.exit(f"Expected one \\{name} macro in the CV, found {n}.")
    if tex != old:
        TEX.write_text(tex, encoding="utf-8")
    print("CV:", values, "(updated)" if tex != old else "(unchanged)")


if __name__ == "__main__":
    main()
