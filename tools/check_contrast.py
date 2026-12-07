#!/usr/bin/env python3
"""WCAG 2.1 contrast checker for an Omarchy colors.toml.

Rules enforced (per omarchy-make-theme skill):
  - foreground on background >= 7:1
  - every accent/color on background >= 3:1
  - sanity: foreground on lighter_background >= 7:1
"""
import sys, re, tomllib

def lum(h):
    h = h.lstrip('#')
    r, g, b = (int(h[i:i+2], 16)/255 for i in (0, 2, 4))
    f = lambda c: c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r) + 0.7152*f(g) + 0.0722*f(b)

def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi+0.05)/(lo+0.05)

with open(sys.argv[1], 'rb') as f:
    c = tomllib.load(f)

bg = c['background']
accent_keys = ['accent','red','yellow','green','cyan','blue','magenta','orange','brown']
bright_keys = [k for k in c if k.startswith('bright_')]

fails = []
def check(name, fg, b, minimum):
    r = ratio(fg, b)
    ok = r >= minimum
    if not ok:
        fails.append((name, fg, b, r, minimum))
    print(f"{'PASS' if ok else 'FAIL'}  {name:22s} {fg} on {b}  {r:5.2f}:1  (need {minimum}:1)")

check('foreground/background', c['foreground'], bg, 7)
check('bright_foreground/background', c['bright_foreground'], bg, 7)
check('foreground/lighter_background', c['foreground'], c['lighter_background'], 7)
for k in accent_keys + bright_keys:
    if k in c:
        check(k+'/background', c[k], bg, 3)

print()
print(f"mode={c['mode']}  fails={len(fails)}")
sys.exit(1 if fails else 0)
