#!/usr/bin/env python3
"""Which palette colour may a syntax slot take without breaking the gate?

For one slot (say the parameter colour) this lists every colour in colors.toml
that clears that slot's contrast tier and keeps CIEDE2000 >= 9 from every
palette role it shares a line with, under protan and deutan.

    slot_options.py                 every slot, current margin + alternatives
    slot_options.py parameter       one slot, ranked
"""
import sys
from palette_check import (load, contrast, de2000, sim, PROTAN, DEUTAN,
                           TEXT, QUIET, BOLD, CVD_FLOOR)

# Slot name in prose -> (palette role it renders now, contrast tier).
CURRENT = {
    "comment": ("muted", QUIET),
    "keyword": ("bright_magenta", BOLD),
    "string": ("bright_green", TEXT),
    "docstring": ("green", TEXT),
    "number": ("orange", TEXT),
    "builtin type": ("brown", QUIET),
    "parameter": ("bright_cyan", TEXT),
    "function": ("blue", TEXT),
    "constant": ("orange", TEXT),
    "type": ("yellow", TEXT),
    "error": ("bright_red", TEXT),
    "member": ("cyan", TEXT),
    "operator": ("light_foreground", TEXT),
    "danger red": ("red", TEXT),
}
SURFACE = {"background", "darker_background", "dark_background",
           "lighter_background", "dark_foreground", "selection",
           "selection_background", "cursor", "accent", "foreground",
           "bright_foreground", "light_foreground", "fg", "bright_white"}

def margins(c, cand, avoid):
    out = []
    for other in sorted(avoid):
        if other not in c:
            continue
        p = de2000(sim(c[cand], PROTAN), sim(c[other], PROTAN))
        d = de2000(sim(c[cand], DEUTAN), sim(c[other], DEUTAN))
        out.append((min(p, d), other))
    return sorted(out)

def main(paths, want):
    c = load(paths[0])
    bg = c["background"]
    slots = [want] if want else list(CURRENT)
    for slot in slots:
        cur, need = CURRENT[slot]
        seen = set()
        rows = []
        for cand, col in c.items():
            if cand in SURFACE or not col.startswith("#") or len(col) != 7:
                continue
            if col in seen:
                continue
            seen.add(col)
            if contrast(col, bg) < need:
                continue
            avoid = {v[0] for v in CURRENT.values() if v[0] != cur} | {"foreground"}
            m = margins(c, cand, avoid)
            if not m:
                continue
            worst = m[0]
            if worst[0] < CVD_FLOOR:
                continue
            rows.append((worst[0], cand, worst[1], contrast(col, bg)))
        rows.sort(reverse=True)
        own = margins(c, cur, avoid)
        print(f"== {slot}: now {cur} #{c[cur][1:]} ({contrast(c[cur], bg):.2f}:1) "
              f"min ΔE {own[0][0]:.1f} vs {own[0][1]}")
        for w, cand, other, k in rows:
            tag = "  <- now" if cand == cur else ""
            print(f"   {cand:14s} #{c[cand][1:]}  {k:5.2f}:1  min ΔE {w:5.1f} vs {other}{tag}")

if __name__ == "__main__":
    args = sys.argv[1:] or ["colors.toml"]
    want = None
    if args and not args[0].endswith(".toml"):
        want, args = args[0], ["colors.toml"]
    main(args, want)