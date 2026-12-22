#!/usr/bin/env python3
"""Palette quality gate for ember-dusk.

Checks a colors.toml against the three standards this theme is built on:

1. WCAG 2.2 contrast, text vs background.
2. Machado/Brettel protan+deutan simulation, CIEDE2000 floor between the
   colour pairs a reader must tell apart (strings vs numbers, errors vs
   warnings, types vs parameters, ...).
3. Convention: hue and chroma of each palette key against its family. Role ->
   key assignment (string/docstring -> bright_green, number/constant -> orange,
   ...) is declared in extras/cvd-editor-styles/gen_styles.py.

Usage: palette_check.py [colors.toml ...]
Exit code 1 when any hard rule fails.
"""
import sys, math, tomllib

# --- colour maths ---------------------------------------------------------
def srgb_to_linear(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def to_xyz(hexs):
    r, g, b = (int(hexs[i:i + 2], 16) / 255 for i in (1, 3, 5))
    r, g, b = map(srgb_to_linear, (r, g, b))
    return (0.4124564*r + 0.3575761*g + 0.1804375*b,
            0.2126729*r + 0.7151522*g + 0.0721750*b,
            0.0193339*r + 0.1191920*g + 0.9503041*b)

def to_lab(hexs):
    x, y, z = to_xyz(hexs)
    x, y, z = x/0.95047, y/1.0, z/1.08883
    def f(t): return t ** (1/3) if t > 216/24389 else (24389/27*t + 16)/116
    fx, fy, fz = f(x), f(y), f(z)
    return (116*fy - 16, 500*(fx - fy), 200*(fy - fz))

def lch(hexs):
    L, a, b = to_lab(hexs)
    return L, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360

def contrast(a, b):
    def lum(h):
        r, g, bl = (int(h[i:i+2], 16) / 255 for i in (1, 3, 5))
        return 0.2126*srgb_to_linear(r) + 0.7152*srgb_to_linear(g) + 0.0722*srgb_to_linear(bl)
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)

def de2000(h1, h2):
    L1, a1, b1 = to_lab(h1); L2, a2, b2 = to_lab(h2)
    C1, C2 = math.hypot(a1, b1), math.hypot(a2, b2)
    Cb = (C1 + C2) / 2
    G = 0.5 * (1 - math.sqrt(Cb**7 / (Cb**7 + 25**7))) if Cb else 0
    a1p, a2p = a1 * (1 + G), a2 * (1 + G)
    C1p, C2p = math.hypot(a1p, b1), math.hypot(a2p, b2)
    h1p = math.degrees(math.atan2(b1, a1p)) % 360 if C1p else 0
    h2p = math.degrees(math.atan2(b2, a2p)) % 360 if C2p else 0
    dLp, dCp = L2 - L1, C2p - C1p
    dhp = 0
    if C1p and C2p:
        dhp = h2p - h1p
        if dhp > 180: dhp -= 360
        elif dhp < -180: dhp += 360
    dHp = 2 * math.sqrt(C1p * C2p) * math.sin(math.radians(dhp / 2))
    Lbp, Cbp = (L1 + L2) / 2, (C1p + C2p) / 2
    hbp = h1p + h2p
    if C1p and C2p and abs(h1p - h2p) > 180: hbp += 360
    hbp = (hbp / 2) % 360 if (C1p and C2p) else h1p + h2p
    T = (1 - 0.17*math.cos(math.radians(hbp - 30)) + 0.24*math.cos(math.radians(2*hbp))
         + 0.32*math.cos(math.radians(3*hbp + 6)) - 0.20*math.cos(math.radians(4*hbp - 63)))
    SL = 1 + 0.015*(Lbp - 50)**2 / math.sqrt(20 + (Lbp - 50)**2)
    SC = 1 + 0.045*Cbp; SH = 1 + 0.015*Cbp*T
    RT = -2 * math.sqrt(Cbp**7 / (Cbp**7 + 25**7)) * math.sin(math.radians(60*math.exp(-((hbp-275)/25)**2))) if Cbp else 0
    return math.sqrt((dLp/SL)**2 + (dCp/SC)**2 + (dHp/SH)**2 + RT*(dCp/SC)*(dHp/SH))

# Machado 2009, severity 1.0 (linear RGB)
PROTAN = [[0.152286,1.052583,-0.204868],[0.114503,0.786281,0.099216],[-0.003882,-0.048116,1.051998]]
DEUTAN = [[0.367322,0.860646,-0.227968],[0.280085,0.672501,0.047413],[-0.011820,0.042940,0.968881]]

def sim(hexs, m):
    r, g, b = (srgb_to_linear(int(hexs[i:i+2], 16)/255) for i in (1, 3, 5))
    out = [m[i][0]*r + m[i][1]*g + m[i][2]*b for i in range(3)]
    def enc(c):
        c = min(1.0, max(0.0, c))
        return 12.92*c if c <= 0.0031308 else 1.055*c**(1/2.4) - 0.055
    return "#%02x%02x%02x" % tuple(round(enc(c)*255) for c in out)

# --- rules ----------------------------------------------------------------
TEXT = 4.5       # WCAG AA body text
QUIET = 3.0      # comments and other deliberately quiet text
BOLD = 4.0       # tokens carried by bold, not colour alone
CVD_FLOOR = 9.0  # CIEDE2000 under protan/deutan
# colour pairs a reader must never confuse
PAIRS = [("green","orange"),("green","yellow"),("orange","yellow"),
         ("red","muted"),("bright_red","muted"),
         ("blue","cyan"),("cyan","magenta"),
         ("type","yellow"),("brown","muted"),
         ("fg","bright_white"),("bright_green","green"),
         ("green","bright_magenta"),("bright_green","bright_magenta"),
         ("violet","magenta"),("violet","muted")]
# role -> (hue range, max chroma)
FAMILY = {"bright_green":((100,190),80),
          "green":((100,190),80),"keyword":((290,350),60),
          "magenta":((290,350),60),"bright_magenta":((290,350),60),
          "function":((200,270),60),"blue":((200,270),60),
          "bright_blue":((200,275),60),
          "yellow":((60,100),60),"bright_yellow":((60,100),60),
          "orange":((50,85),80),
          "red":((5,40),80),"bright_red":((5,40),80),
          "cyan":((170,220),60),"bright_cyan":((170,240),40),
          "violet":((285,330),55),
          "muted":((0,360),15)}
QUIET_ROLES = {"muted", "brown", "dark_foreground"}
BOLD_ROLES = {"keyword", "magenta", "bright_magenta", "function"}
SKIP = {"background", "darker_background", "dark_background", "lighter_background",
        "dark_foreground", "selection", "selection_background", "cursor", "accent"}

def load(path):
    with open(path, "rb") as f:
        d = tomllib.load(f).get("colors", tomllib.load(f)) if False else tomllib.load(f)
    return d.get("colors", d)

def check(name, c):
    bg = c["background"]; fails = []
    print(f"== {name}")
    fg = c.get("fg") or c.get("foreground")
    if contrast(fg, bg) < TEXT: fails.append(f"foreground contrast {contrast(fg, bg):.2f} < {TEXT}")
    for role, col in sorted(c.items()):
        if not col.startswith("#") or len(col) != 7 or role in SKIP: continue
        k = contrast(col, bg)
        need = QUIET if role in QUIET_ROLES else BOLD if role in BOLD_ROLES else TEXT
        mark = "ok " if k >= need else "LOW"
        if k < need: fails.append(f"{role} contrast {k:.2f} < {need}")
        L, C, h = lch(col)
        fam = FAMILY.get(role)
        note = ""
        if fam:
            (h0, h1), cmax = fam
            inrange = h0 <= h <= h1 if h0 <= h1 else (h >= h0 or h <= h1)
            if not inrange: fails.append(f"{role} hue {h:.0f} outside {h0}-{h1}")
            if C > cmax: fails.append(f"{role} chroma {C:.0f} > {cmax}")
            note = f"h{h:5.0f} C{C:3.0f} L{L:4.0f}"
        print(f"  {mark} {role:14s} #{col[1:]}  {k:5.2f}:1  {note}")
    for a, bb in PAIRS:
        if a not in c or bb not in c: continue
        for label, m in (("protan", PROTAN), ("deutan", DEUTAN)):
            d = de2000(sim(c[a], m), sim(c[bb], m))
            if d < CVD_FLOOR:
                fails.append(f"{label} {a} vs {bb} ΔE {d:.1f} < {CVD_FLOOR}")
    print("  violations:" if fails else "  all rules pass")
    for f in fails: print("   -", f)
    return fails

if __name__ == "__main__":
    paths = sys.argv[1:] or ["colors.toml"]
    bad = sum(len(check(p.split("/")[-1], load(p))) for p in paths)
    sys.exit(1 if bad else 0)
