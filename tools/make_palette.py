#!/usr/bin/env python3
"""Render colors.toml into palette.svg for the README: every color as a real
swatch + on-background sample text, next to the same text under the
Machado protan 1.0 simulation (the worst-case CVD view this palette is
calibrated against). Pure stdlib; GitHub renders the SVG natively.

Regenerate after retuning colors.toml:  python3 tools/make_palette.py
"""
import math
import re
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TOML = os.path.join(ROOT, "colors.toml")
OUT = os.path.join(ROOT, "palette.svg")

MACHADO_PROTAN_10 = [
    [0.152286, 1.052583, -0.204868],
    [0.114503, 0.786281, 0.099216],
    [-0.003882, -0.048116, 1.051998],
]


def hex2rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def s2l(c):
    c /= 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def l2s(c):
    c = 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055
    return max(0.0, min(1.0, c)) * 255.0


def protan(hx):
    lin = [s2l(c) for c in hex2rgb(hx)]
    out = [sum(MACHADO_PROTAN_10[i][j] * lin[j] for j in range(3)) for i in range(3)]
    return "%02x%02x%02x" % tuple(round(l2s(c)) for c in out)


GROUPS = [
    ("UI", ["background", "dark_background", "darker_background", "lighter_background",
            "foreground", "dark_foreground", "light_foreground", "bright_foreground",
            "accent", "selection", "muted"]),
    ("Syntax · ANSI 0-7", ["red", "yellow", "green", "cyan", "blue", "magenta",
                           "orange", "brown"]),
    ("Syntax · ANSI 8-15", ["bright_red", "bright_yellow", "bright_green",
                            "bright_cyan", "bright_blue", "bright_magenta"]),
]

pal = {m.group(1): m.group(2) for m in
       re.finditer(r'(\w+)\s*=\s*"#([0-9a-fA-F]{6})"', open(TOML).read())}

ROW, X_SW, X_NAME, X_HEX = 27, 16, 46, 226
W, HHEAD, COLW = 820, 74, 220
X_A, X_B = 340, 580

# These are surfaces, not text colors: demo them as filled blocks carrying
# foreground text, which is how they actually appear on screen.
SURFACES = {"background", "dark_background", "darker_background",
            "lighter_background", "selection"}
n_rows = sum(len(g[1]) + 1 for g in GROUPS)
H = HHEAD + n_rows * ROW + 16

BG = pal["background"]
BG_SIM = protan(BG)
FG = pal["foreground"]
FG_SIM = protan(FG)
SAMPLE = "Ag 01 代码 code"
esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;")

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
       f'viewBox="0 0 {W} {H}" font-family="ui-sans-serif, system-ui, sans-serif">'
       f'<rect width="{W}" height="{H}" fill="#{BG}"/>']
svg.append(f'<text x="16" y="26" fill="#{pal["foreground"]}" font-size="15" '
           f'font-weight="600">Ember Dusk — palette preview</text>')
svg.append(f'<text x="16" y="45" fill="#{pal["muted"]}" font-size="11.5">'
           f'Each row: swatch, name, hex, then the color in real use — text color '
           f'as sample text, surface color as a block — normal vs Machado protan 1.0. '
           f'Regen: tools/make_palette.py</text>')
svg.append(f'<text x="{X_A}" y="66" fill="#{pal["muted"]}" font-size="11">normal vision</text>')
svg.append(f'<text x="{X_B}" y="66" fill="#{pal["muted"]}" font-size="11">protan 1.0 (worst case)</text>')

y = HHEAD
for gname, names in GROUPS:
    svg.append(f'<text x="{X_SW}" y="{y + 18}" fill="#{pal["accent"]}" font-size="12" '
               f'font-weight="700">{esc(gname)}</text>')
    y += ROW
    for name in names:
        hx = pal[name]
        sim = protan(hx)
        svg.append(f'<rect x="{X_SW}" y="{y + 5}" width="18" height="15" rx="3" fill="#{hx}" '
                   f'stroke="#{pal["lighter_background"]}" stroke-width="1"/>')
        svg.append(f'<text x="{X_NAME}" y="{y + 17}" fill="#{pal["foreground"]}" '
                   f'font-size="12" font-family="ui-monospace, monospace">{esc(name)}</text>')
        svg.append(f'<text x="{X_HEX}" y="{y + 17}" fill="#{pal["muted"]}" '
                   f'font-size="11.5" font-family="ui-monospace, monospace">#{hx}</text>')
        if name in SURFACES:
            # block demo: this surface color underneath foreground text
            svg.append(f'<rect x="{X_A - 6}" y="{y + 2}" width="{COLW}" height="{ROW - 6}" fill="#{hx}"/>')
            svg.append(f'<text x="{X_A}" y="{y + 18}" fill="#{FG}" font-size="14">{esc(SAMPLE)}</text>')
            svg.append(f'<rect x="{X_B - 6}" y="{y + 2}" width="{COLW}" height="{ROW - 6}" fill="#{sim}"/>')
            svg.append(f'<text x="{X_B}" y="{y + 18}" fill="#{FG_SIM}" font-size="14">{esc(SAMPLE)}</text>')
        else:
            svg.append(f'<rect x="{X_A - 6}" y="{y + 2}" width="{COLW}" height="{ROW - 6}" fill="#{BG}"/>')
            svg.append(f'<text x="{X_A}" y="{y + 18}" fill="#{hx}" font-size="14">{esc(SAMPLE)}</text>')
            svg.append(f'<rect x="{X_B - 6}" y="{y + 2}" width="{COLW}" height="{ROW - 6}" fill="#{BG_SIM}"/>')
            svg.append(f'<text x="{X_B}" y="{y + 18}" fill="#{sim}" font-size="14">{esc(SAMPLE)}</text>')
        y += ROW

svg.append("</svg>")
open(OUT, "w").write("\n".join(svg))
print(f"wrote {OUT} ({W}x{H}, {len(pal)} colors)")
