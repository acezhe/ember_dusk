#!/usr/bin/env python3
"""CVD distinguishability check for ember-dusk palette.
Theory: Machado, Oliveira & Fernandes 2009 (linear-RGB simulation matrices);
CIEDE2000 for perceptual distance. Anomaly severity approximated by blending
the severity-1.0 matrix with identity (alpha = fraction of dichromat deficit).
"""
import math, re, sys, os

#用法: python3 tools/cvd_check.py [colors.toml路径]，缺省为仓库根的 colors.toml
TOML = sys.argv[1] if len(sys.argv) > 1 else 'colors.toml'

def s2l(c):
    c /= 255.0
    return c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4

def l2s(c):
    return (12.92*c if c <= 0.0031308 else 1.055*c**(1/2.4)-0.055) * 255

def hex2rgb(h): return tuple(int(h[i:i+2],16) for i in (0,2,4))
def rgb2hex(t): return '#%02x%02x%02x' % tuple(max(0,min(255,round(v))) for v in t)

def mul(M, v): return tuple(sum(M[i][j]*v[j] for j in range(3)) for i in range(3))

def lab(rgb):
    l = [s2l(c) for c in rgb]
    X = 0.4124564*l[0]+0.3575761*l[1]+0.1804375*l[2]
    Y = 0.2126729*l[0]+0.7151522*l[1]+0.0721750*l[2]
    Z = 0.0193339*l[0]+0.1191920*l[1]+0.9503041*l[2]
    Xn, Yn, Zn = 0.95047, 1.0, 1.08883
    def f(t): return t**(1/3) if t > 216/24389 else (841/108)*t + 4/29
    fx, fy, fz = f(X/Xn), f(Y/Yn), f(Z/Zn)
    return 116*fy-16, 500*(fx-fy), 200*(fy-fz)

def de2000(c1, c2):
    (L1,a1,b1),(L2,a2,b2) = c1,c2
    C1 = math.hypot(a1,b1); C2 = math.hypot(a2,b2)
    Cb = (C1+C2)/2
    G = 0.5*(1-(Cb**7/(Cb**7+25**7)))
    a1p, a2p = (1+G)*a1, (1+G)*a2
    C1p, C2p = math.hypot(a1p,b1), math.hypot(a2p,b2)
    def hp(a,b): return math.degrees(math.atan2(b,a)) % 360 if (a or b) else 0.0
    h1p, h2p = hp(a1p,b1), hp(a2p,b2)
    dLp = L2-L1; dCp = C2p-C1p
    if C1p*C2p == 0: dhp = 0.0
    else:
        dhp = h2p-h1p
        if dhp > 180: dhp -= 360
        elif dhp < -180: dhp += 360
    dHp = 2*math.sqrt(C1p*C2p)*math.sin(math.radians(dhp)/2)
    Lbp = (L1+L2)/2; Cbp = (C1p+C2p)/2
    if C1p*C2p == 0: hbp = h1p+h2p
    elif abs(h1p-h2p) <= 180: hbp = (h1p+h2p)/2
    elif h1p+h2p < 360: hbp = (h1p+h2p+360)/2
    else: hbp = (h1p+h2p-360)/2
    T = (1-0.17*math.cos(math.radians(hbp-30))+0.24*math.cos(math.radians(2*hbp))
         +0.32*math.cos(math.radians(3*hbp+6))-0.20*math.cos(math.radians(4*hbp-63)))
    dT = 30*math.exp(-((hbp-275)/25)**2)
    RC = 2*(Cbp**7/(Cbp**7+25**7))**0.5
    SL = 1+(0.015*(Lbp-50)**2)/math.sqrt(20+(Lbp-50)**2)
    SC = 1+0.045*Cbp; SH = 1+0.015*Cbp*T
    RT = -math.sin(math.radians(2*dT))*RC
    return math.sqrt((dLp/SL)**2+(dCp/SC)**2+(dHp/SH)**2+RT*(dCp/SC)*(dHp/SH))

MACHADO = {
 'deutan': [[0.367322,0.860646,-0.227968],[0.280080,0.672501,0.047420],[-0.011820,0.042940,0.968880]],
 'protan': [[0.152286,1.052583,-0.204868],[0.114503,0.786281,0.099216],[-0.003882,-0.048116,1.051998]],
 'tritan': [[1.255528,-0.076739,-0.178789],[-0.078411,0.930809,0.147602],[0.004733,0.691367,0.303900]],
}
IDENT = [[1,0,0],[0,1,0],[0,0,1]]

def sim_matrix(kind, alpha):
    M, I = MACHADO[kind], IDENT
    return [[alpha*M[i][j]+(1-alpha)*I[i][j] for j in range(3)] for i in range(3)]

# ---- load palette ----
pal = {}
for m in re.finditer(r'(\w+)\s*=\s*"#([0-9a-fA-F]{6})"', open(TOML).read()):
    pal[m.group(1)] = m.group(2)

SYNTAX = ['foreground','bright_foreground','muted','red','yellow','green','cyan','blue',
          'magenta','orange','brown','bright_red','bright_yellow','bright_green',
          'bright_cyan','bright_blue','bright_magenta']
SIMS = [('protan',1.0),('protan',0.85)]

sims = {}
for kind, a in SIMS:
    M = sim_matrix(kind, a)
    for name, hx in pal.items():
        lin = [s2l(c) for c in hex2rgb(hx)]
        sr = tuple(min(255.0, max(0.0, l2s(c))) for c in mul(M, lin))
        sims[(kind,a,name)] = lab(sr)

normal = {n: lab(hex2rgb(h)) for n, h in pal.items()}

# ---- pairwise report ----
print('=== 配色两两可分辨度（CIEDE2000，越低越难分；ΔL*=明度差）===')
rows = []
names = list(pal)
for i in range(len(names)):
    for j in range(i+1, len(names)):
        a, b = names[i], names[j]
        if a not in SYNTAX or b not in SYNTAX: continue
        worst = min(de2000(sims[(k,al,a)], sims[(k,al,b)]) for k, al in SIMS)
        dL = abs(sims[(SIMS[0][0],SIMS[0][1],a)][0]-sims[(SIMS[0][0],SIMS[0][1],b)][0])
        rows.append((worst, dL, a, b))
rows.sort()
print(f'{"pair":44s} minΔE  ΔL*  判定')
for worst, dL, a, b in rows:
    if worst < 20:
        tag = '✗ 难分辨' if worst < 12 else ('△ 临界' if worst < 16 else '○ 可分')
        print(f'{a+" vs "+b:44s} {worst:5.1f} {dL:5.1f}  {tag}')

print()
def sim_hex(kind, a, name):
    M = sim_matrix(kind, a)
    lin = [s2l(c) for c in hex2rgb(pal[name])]
    return rgb2hex(tuple(min(255.0, max(0.0, l2s(c))) for c in mul(M, lin)))

print('=== 模拟后的色值（protan 1.0，对照 0.85）===')
for n in SYNTAX:
    L,A,B = sims[('protan',1.0,n)]
    print(f'{n:18s} {pal[n]} -> ΔE(normal vs sim)={de2000(normal[n], sims[("protan",1.0,n)]):5.1f}  L*={L:.0f}  p1.0={sim_hex("protan",1.0,n)}  p0.85={sim_hex("protan",0.85,n)}')

# ---- dump simulated hex values for swatch montage ----
def sim_hex(kind, a, name):
    M = sim_matrix(kind, a)
    lin = [s2l(c) for c in hex2rgb(pal[name])]
    return rgb2hex(tuple(min(255.0, max(0.0, l2s(c))) for c in mul(M, lin)))

with open('swatch_data.txt','w') as f:
    for n in SYNTAX:
        f.write(f'{n} {pal[n]} {sim_hex("protan",1.0,n)} {sim_hex("protan",0.85,n)}\n')

# ---- per-pixel image simulation（可选）: magick render.png -depth 8 rgb:- > render.raw
raw_path = 'render.raw'
if not os.path.exists(raw_path):
    print('(跳过整图模拟: 当前目录无 render.raw)')
    sys.exit(0)
raw = open(raw_path,'rb').read()
M = sim_matrix('protan', 1.0)
out = bytearray(len(raw))
for k in range(0, len(raw), 3):
    lr, lg, lb = s2l(raw[k]), s2l(raw[k+1]), s2l(raw[k+2])
    nr, ng, nb = mul(M, (lr, lg, lb))
    out[k]   = max(0, min(255, round(l2s(nr))))
    out[k+1] = max(0, min(255, round(l2s(ng))))
    out[k+2] = max(0, min(255, round(l2s(nb))))
open('render_sim.raw','wb').write(bytes(out))
print('image sim done:', len(raw)//3, 'px')
