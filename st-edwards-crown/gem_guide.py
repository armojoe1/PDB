"""Draw preview/gem_guide.svg: where every stone goes, read straight from generate_crown.py.

Run it again after changing any stone or colour in the generator:  python3 gem_guide.py
"""
import os, sys, json, math, html
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import generate_crown as gc

FR, REC = {}, []
_bf, _af, _add = gc.band_frame, gc.arch_frame, gc.Pockets.add

def bf(s, y, d=0.0, lean=False):
    tf = _bf(s, y, d, lean); FR[np.asarray(tf).tobytes()] = ['band', float(s), float(y)]; return tf

def af(curve, s, t, d=0.0):
    tf = _af(curve, s, t, d); FR[np.asarray(tf).tobytes()] = ['arch', float(s), float(t), float(curve.L)]; return tf

def add(self, code, colour, tf, floor, where, rot=0.0):
    a = np.asarray(tf, dtype=float)
    REC.append(dict(part=self.part, code=code, colour=colour, where=where, rot=rot,
                    flat=FR.get(np.asarray(tf).tobytes()), tf=a.tolist()))
    return _add(self, code, colour, tf, floor, where, rot)

gc.band_frame, gc.arch_frame, gc.Pockets.add = bf, af, add

def polys(cs):
    return [np.asarray(p).round(3).tolist() for p in cs.to_polygons()]

coronet, pk_cor, plaques, n_beads = gc.build_coronet()
arch_s, pk_as, curve_s = gc.build_arch(False, plaques[4])
arch_l, pk_al, curve_l = gc.build_arch(True, plaques[8].transform(gc.rot_z(-90.0)))
gc.build_monde()
gc.build_top_cross_half()

g = gc.BAND_CROSS
t = gc.TOP_CROSS
c, (l, w) = t['c'], t['arm']
out = dict(
    L=float(gc.PLAN.L), band_h=gc.BAND_H, cross_cy=gc.CROSS_CY, plaque_h=gc.PLAQUE_H,
    arch_w=gc.ARCH_W, arch_len=dict(side=float(curve_s.L), long=float(curve_l.L)),
    monde_r=gc.MONDE_R, stones={k: dict(desc=v[0], shape=v[1], size=v[2]) for k, v in gc.STONES.items()},
    cross=polys(gc.cross_outline(g['c'], g['top'], g['side'], g['bottom'], base_ext=4.0)),
    fleur=polys(gc.fleur_outline()),
    top_cross=polys(gc.cross_outline(c, (l, w), (l, w), (l + 0.75, w))),
    top_cross_tip=c + l,
    parts=sorted({r['part'] for r in REC}),
    jewels=REC,
)
D = json.loads(json.dumps(out))      # plain lists and numbers from here on

L = D['L']; ST = L / 16.0
BAND_H, CROSS_CY = D['band_h'], D['cross_cy']
TOP = BAND_H + D['plaque_h']
W = 2000

COL = {'clear': '#ffffff', 'aqua': '#9bdcf0', 'ruby': '#c8102e', 'sapphire': '#1f4fd8', 'emerald': '#0f8a4a',
       'green': '#35c9a5', 'amethyst': '#7b2fa0', 'pink': '#f06aa8', 'topaz': '#f4c542'}
LET = {'clear': 'C', 'aqua': 'A', 'ruby': 'R', 'sapphire': 'S', 'emerald': 'E', 'green': 'G', 'amethyst': 'V',
       'pink': 'P', 'topaz': 'T'}
DARK = {'ruby', 'sapphire', 'emerald', 'amethyst'}
NAME = {'ruby': 'ruby (red)', 'sapphire': 'sapphire (blue)', 'aqua': 'aqua (pale blue)', 'emerald': 'emerald (deep green)',
        'green': 'green (or teal)', 'amethyst': 'amethyst (purple)', 'pink': 'pink', 'topaz': 'topaz (yellow or amber)',
        'clear': 'clear'}
GOLD, GOLD_D, GOLD_L, INK, GREY = '#f3e6b3', '#b08d2a', '#e2cd80', '#1d2330', '#5a6274'

o = []          # svg fragments


def T(x, y, s, size=20, anchor='middle', weight=400, fill=INK, extra=''):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" '
             f'fill="{fill}" {extra}>{html.escape(s)}</text>')


def shape(kind, x, y, pw, ph, attrs):
    """A stone shape centred at (x, y), pw wide and ph high, in px."""
    if kind == 'round':
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{pw / 2:.1f}" {attrs}/>'
    if kind == 'oval':
        return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{pw / 2:.1f}" ry="{ph / 2:.1f}" {attrs}/>'
    return f'<rect x="{x - pw / 2:.1f}" y="{y - ph / 2:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="1.5" {attrs}/>'


def stone(code, colour, x, y, sc, upright=True, mounts=None, stones=None, letter=True):
    """upright: the stone's own width runs across the page.  Mount and stone go to separate layers."""
    st = D['stones'][code]
    w, h = st['size']
    pw, ph = (w, h) if upright else (h, w)
    m = 1.25 * sc
    (mounts if mounts is not None else o).append(
        shape(st['shape'], x, y, pw * sc + 2 * m, ph * sc + 2 * m, f'fill="{GOLD_L}" stroke="{GOLD_D}" stroke-width="1"'))
    tgt = stones if stones is not None else o
    stroke = '#7f8aa0' if colour in ('clear', 'aqua', 'topaz') else '#00000055'
    tgt.append(shape(st['shape'], x, y, pw * sc, ph * sc, f'fill="{COL[colour]}" stroke="{stroke}" stroke-width="1.3"'))
    big = min(w, h) >= 5.0
    if letter and big and (colour != 'clear' or min(w, h) >= 9.0):
        fs = max(13, min(24, 0.62 * min(pw, ph) * sc))
        tgt.append(f'<text x="{x:.1f}" y="{y + fs * 0.36:.1f}" font-size="{fs:.0f}" text-anchor="middle" font-weight="700" '
                   f'fill="{"#fff" if colour in DARK else INK}">{LET[colour]}</text>')


def poly(pts, fn, attrs):
    d = ' '.join(f'{"M" if i == 0 else "L"}{fn(p)[0]:.1f},{fn(p)[1]:.1f}' for i, p in enumerate(pts)) + ' Z'
    return f'<path d="{d}" {attrs}/>'


def col_of(j, copy=0):
    c = j['colour']
    return c if isinstance(c, str) else c[copy]


# ------------------------------------------------------------------ header and keys
T(70, 78, "St Edward's Crown: where the gems go", 46, 'start', 700)
T(72, 122, 'Everything is drawn as you see it from outside. Each pocket only fits its own size of stone; the letter gives the colour.',
  23, 'start', 400, GREY)

y = 172
o.append(f'<rect x="60" y="{y}" width="{W - 120}" height="318" rx="14" fill="#fff" stroke="#d9d5c8" stroke-width="1.5"/>')
T(86, y + 42, 'Colours', 24, 'start', 700)
cnt = Counter()
tot = Counter()
copies = {'coronet': 1, 'monde': 1, 'arch_side': 2, 'arch_front_back': 2, 'top_cross_half': 2}
for j in D['jewels']:
    for c in range(copies[j['part']]):
        tot[j['code']] += 1
        cnt[col_of(j, c)] += 1
order = ['ruby', 'sapphire', 'aqua', 'emerald', 'green', 'amethyst', 'pink', 'topaz', 'clear']
for i, c in enumerate(order):
    cx = 230 + (i % 5) * 348
    cy = y + 34 + (i // 5) * 46
    o.append(f'<rect x="{cx}" y="{cy - 17}" width="34" height="34" rx="3" fill="{COL[c]}" stroke="#7f8aa0" stroke-width="1.3"/>')
    o.append(f'<text x="{cx + 17}" y="{cy + 8}" font-size="21" text-anchor="middle" font-weight="700" fill="{"#fff" if c in DARK else INK}">{LET[c]}</text>')
    n = cnt[c]
    label = NAME[c] + (f', {n}' if c != 'clear' else f', {n} (260 of them are the small rhinestones)')
    T(cx + 46, cy + 7, label, 19, 'start')
o.append(f'<line x1="86" y1="{y + 112}" x2="{W - 86}" y2="{y + 112}" stroke="#e6e2d6" stroke-width="1.5"/>')
T(86, y + 160, 'Stones', 24, 'start', 700)
T(86, y + 186, 'drawn to scale', 16.5, 'start', 400, GREY)
key = [('R4', '4 mm clear rhinestone'), ('R6', '6.35 mm clear rhinestone'), ('R5', '5.1 mm round'), ('R8', '7.9 mm round'),
       ('R10', '9.9 mm round'), ('SQ8', '7.9 mm square'), ('SQ12', '11.9 mm square'), ('RC10x14', '10.2 x 14 mm rectangle'),
       ('OV10x14', '9.7 x 13.7 mm oval')]
for i, (code, label) in enumerate(key):
    st = D['stones'][code]
    w, h = st['size']
    sc = 3.6
    cx = 230 + (i % 5) * 348
    cy = y + 152 + (i // 5) * 68
    colour = 'clear' if code in ('R4', 'R6', 'R10') else 'aqua'
    o.append(shape(st['shape'], cx + 17, cy, w * sc, h * sc, f'fill="{COL[colour]}" stroke="#7f8aa0" stroke-width="1.3"'))
    T(cx + 52, cy - 3, label, 19, 'start')
    T(cx + 52, cy + 21, f'x {tot[code]}', 18, 'start', 700)
T(W - 86, y + 296, 'Round pockets with no letter take clear rhinestones: 4 mm in the smaller ones, 6.35 mm in the larger. 350 stones in all.',
  18.5, 'end', 400, GREY)

# ------------------------------------------------------------------ unrolled coronet
S = 4.3
X0 = (W - 11 * ST * S) / 2
SIDE = {0: 'FRONT CROSS', 4: "WEARER'S LEFT CROSS", 8: 'BACK CROSS', 12: "WEARER'S RIGHT CROSS"}
cor = [j for j in D['jewels'] if j['part'] == 'coronet']
for j in cor:
    s = j['flat'][1]
    k = s / ST
    if j['where'].startswith('band cluster'):
        j['own'] = round(k) % 16
    elif j['where'].startswith('cross'):
        j['own'] = (4 * round(k / 4)) % 16
    else:
        j['own'] = (4 * round((k - 2) / 4) + 2) % 16


def strip(ytop, kc, title, left, right):
    T(70, ytop, title, 27, 'start', 700)
    ybase = ytop + 70 + TOP * S                      # bottom of the band
    smin = (kc - 5.5) * ST

    def rel(k):                                      # station k -> offset from the strip's middle, in stations
        return (k - kc + 8) % 16 - 8

    def X(s_rel):                                    # mm from the strip's middle -> px
        return X0 + (s_rel + 5.5 * ST) * S

    def Y(y_mm):
        return ybase - y_mm * S
    cid = f'clip{kc}'
    o.append(f'<clipPath id="{cid}"><rect x="{X0}" y="{ytop + 20}" width="{11 * ST * S:.1f}" height="{TOP * S + 60:.1f}"/></clipPath>')
    o.append(f'<g clip-path="url(#{cid})">')
    # plaques
    for k in range(16):
        if k % 2 or abs(rel(k)) > 5:
            continue
        if k % 4 == 0:
            for p in D['cross']:
                o.append(poly(p, lambda q: (X(rel(k) * ST + q[0]), Y(CROSS_CY + q[1])), f'fill="{GOLD}" stroke="{GOLD_D}" stroke-width="2"'))
        else:
            for p in D['fleur']:
                o.append(poly(p, lambda q: (X(rel(k) * ST + q[0]), Y(BAND_H + q[1])), f'fill="{GOLD}" stroke="{GOLD_D}" stroke-width="2"'))
    # band with its two bead rows
    o.append(f'<rect x="{X0 - 5}" y="{Y(BAND_H):.1f}" width="{11 * ST * S + 10:.1f}" height="{BAND_H * S:.1f}" fill="{GOLD}" stroke="{GOLD_D}" stroke-width="2"/>')
    for yb in (3.9, BAND_H - 3.9):
        o.append(f'<line x1="{X0}" y1="{Y(yb):.1f}" x2="{X0 + 11 * ST * S:.1f}" y2="{Y(yb):.1f}" stroke="{GOLD_L}" stroke-width="{5.0 * S:.1f}" '
                 f'stroke-linecap="round" stroke-dasharray="0 {7.0 * S:.2f}"/>')
    mounts, stones = [], []
    for j in cor:
        r = rel(j['own'])
        if abs(r) > 5:
            continue
        s_rel = r * ST + (j['flat'][1] - j['own'] * ST + L / 2) % L - L / 2
        stone(j['code'], col_of(j), X(s_rel), Y(j['flat'][2]), S, True, mounts, stones)
    o.extend(mounts); o.extend(stones)
    o.append('</g>')
    # labels
    for k in range(16):
        r = rel(k)
        if abs(r) > 5:
            continue
        xk = X(r * ST)
        o.append(f'<circle cx="{xk:.1f}" cy="{ybase + 26:.1f}" r="15" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
        T(xk, ybase + 32, str(k + 1), 17, 'middle', 700)
        if k % 4 == 0:
            T(xk, ytop + 52, SIDE[k], 19, 'middle', 700)
        elif k % 2 == 0:
            T(xk, ytop + 52, 'fleur-de-lis', 18, 'middle', 400, GREY)
    T(X0, ybase + 74, '\u2190 ' + left, 18.5, 'start', 400, GREY)
    T(X0 + 11 * ST * S, ybase + 74, right + ' \u2192', 18.5, 'end', 400, GREY)
    T(W / 2, ybase + 74, 'numbers = the 16 band clusters, counted from the front toward the wearer\u2019s left', 18.5, 'middle', 400, GREY)
    return ybase + 100


y = 556
y = strip(y, 0, '1  Front half of the band, crosses and fleurs-de-lis (unrolled)', "round to the wearer's right side", "round to the wearer's left side")
y = strip(y + 40, 8, '2  Back half (the two side crosses appear in both strips)', "round to the wearer's left side", "round to the wearer's right side")

# ------------------------------------------------------------------ arches, orb, top cross
y += 40
T(70, y, '3  Arches, orb and top cross', 27, 'start', 700)
ytop = y + 30
SA = 3.5
arches = [('Front', 'long', 'arch_front_back', 1), ("Wearer's left", 'short', 'arch_side', 0),
          ('Back', 'long', 'arch_front_back', 0), ("Wearer's right", 'short', 'arch_side', 1)]
ybot = ytop + 60 + D['arch_len']['long'] * SA
for i, (name, kind, part, copy) in enumerate(arches):
    cx = 180 + i * 222
    ln = D['arch_len']['long' if kind == 'long' else 'side']
    hw = D['arch_w'] / 2
    o.append(f'<rect x="{cx - hw * SA:.1f}" y="{ybot - ln * SA:.1f}" width="{2 * hw * SA:.1f}" height="{ln * SA:.1f}" rx="5" fill="{GOLD}" stroke="{GOLD_D}" stroke-width="2"/>')
    for t in (-(hw - 3.4), hw - 3.4):
        o.append(f'<line x1="{cx + t * SA:.1f}" y1="{ybot - 5 * SA:.1f}" x2="{cx + t * SA:.1f}" y2="{ybot - (ln - 4) * SA:.1f}" stroke="{GOLD_L}" '
                 f'stroke-width="{5.0 * SA:.1f}" stroke-linecap="round" stroke-dasharray="0 {6.9 * SA:.2f}"/>')
    mounts, stones = [], []
    for j in D['jewels']:
        if j['part'] != part:
            continue
        _, s, t, _ = j['flat']
        # the oval is turned so its long way runs along the arch
        up = not (j['rot'] == 90.0)
        stone(j['code'], col_of(j, copy), cx - t * SA, ybot - s * SA, SA, not up if j['code'] == 'OV10x14' else True, mounts, stones)
    o.extend(mounts); o.extend(stones)
    T(cx, ybot - ln * SA - 36, name, 19, 'middle', 700)
    T(cx, ybot - ln * SA - 13, f'{kind} arch, hub end here', 16.5, 'middle', 400, GREY)
    T(cx, ybot + 24, 'foot, on the cross', 16.5, 'middle', 400, GREY)
    o.append(f'<text x="{cx - hw * SA - 12:.1f}" y="{ybot - ln * SA / 2:.1f}" font-size="16" fill="{GREY}" text-anchor="middle" transform="rotate(-90 {cx - hw * SA - 12:.1f} {ybot - ln * SA / 2:.1f})">up the arch \u2192</text>')

# orb, seen from above
SM = 6.0
cx, cy = 1115, ytop + 290
R = D['monde_r']
T(cx, ytop + 30, 'Orb, seen from above', 19, 'middle', 700)
o.append(f'<circle cx="{cx}" cy="{cy}" r="{R * SM:.1f}" fill="{GOLD}" stroke="{GOLD_D}" stroke-width="2"/>')
o.append(f'<circle cx="{cx}" cy="{cy}" r="{7.6 * SM:.1f}" fill="{GOLD_L}" stroke="{GOLD_D}" stroke-width="1.5"/>')
o.append(f'<rect x="{cx - 6.2 * SM:.1f}" y="{cy - 3.45 * SM:.1f}" width="{12.4 * SM:.1f}" height="{6.9 * SM:.1f}" fill="#fff" stroke="{GOLD_D}" stroke-width="1.2"/>')
for j in D['jewels']:
    if j['part'] != 'monde':
        continue
    px, py = j['tf'][0][3], j['tf'][1][3]
    a = math.atan2(py, px)
    stone(j['code'], col_of(j), cx + R * SM * math.cos(a), cy - R * SM * math.sin(a), SM)
T(cx, cy + R * SM + 44, 'front', 17.5, 'middle', 400, GREY)
T(cx, cy - R * SM - 28, 'back', 17.5, 'middle', 400, GREY)
T(cx + R * SM + 34, cy - 4, "wearer's", 17.5, 'start', 400, GREY)
T(cx + R * SM + 34, cy + 18, 'left', 17.5, 'start', 400, GREY)
T(cx - R * SM - 34, cy - 4, "wearer's", 17.5, 'end', 400, GREY)
T(cx - R * SM - 34, cy + 18, 'right', 17.5, 'end', 400, GREY)
T(cx, cy + R * SM + 84, 'The slot in the top takes the tab', 16.5, 'middle', 400, GREY)
T(cx, cy + R * SM + 106, 'of the top cross.', 16.5, 'middle', 400, GREY)

# top cross, both faces
ST_ = 4.5
tip = D['top_cross_tip']
for i, (name, sub, lft, rgt) in enumerate([('Top cross, front face', 'seen from the front', "wearer's right", "wearer's left"),
                                            ('Top cross, back face', 'seen from behind', "wearer's left", "wearer's right")]):
    cx = 1505 + i * 318
    cy = ytop + 290

    def F(q, cx=cx, cy=cy):
        return (cx + q[0] * ST_, cy - q[1] * ST_)
    g = f'fill="{GOLD}" stroke="{GOLD_D}" stroke-width="2"'
    o.append(f'<rect x="{cx - 6 * ST_:.1f}" y="{cy + (tip + 0.75 - 1) * ST_:.1f}" width="{12 * ST_:.1f}" height="{11.5 * ST_:.1f}" {g}/>')
    o.append(f'<circle cx="{cx}" cy="{cy - (tip + 8.5) * ST_:.1f}" r="{6.5 * ST_:.1f}" {g}/>')
    for sg in (1, -1):
        for colr, wd in ((GOLD_D, 3.8 * ST_ + 4), (GOLD, 3.8 * ST_)):
            o.append(f'<polyline points="{cx + sg * 20.0 * ST_:.1f},{cy - 5.5 * ST_:.1f} {cx + sg * 26.2 * ST_:.1f},{cy - 3.5 * ST_:.1f} {cx + sg * 27.4 * ST_:.1f},{cy + 5 * ST_:.1f}" fill="none" stroke="{colr}" stroke-width="{wd:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
        o.append(f'<circle cx="{cx + sg * 27.6 * ST_:.1f}" cy="{cy + 8.0 * ST_:.1f}" r="{5.2 * ST_:.1f}" {g}/>')
    for p in D['top_cross']:
        o.append(poly(p, F, g))
    mounts, stones = [], []
    for j in D['jewels']:
        if j['part'] != 'top_cross_half':
            continue
        px, py = F((j['tf'][0][3], j['tf'][1][3]))
        stone(j['code'], col_of(j, i), px, py, ST_, True, mounts, stones)
    o.extend(mounts); o.extend(stones)
    T(cx, ytop + 30, name, 19, 'middle', 700)
    T(cx, ytop + 53, sub, 16.5, 'middle', 400, GREY)
    yl = cy + (tip + 13) * ST_ + 30
    T(cx - 150, yl, '\u2190 ' + lft, 16.5, 'start', 400, GREY)
    T(cx + 150, yl, rgt + ' \u2192', 16.5, 'end', 400, GREY)
    T(cx, yl + 28, 'tab into the orb', 16.5, 'middle', 400, GREY)

H = int(ybot + 120)
o.append(f'<line x1="60" y1="{H - 62}" x2="{W - 60}" y2="{H - 62}" stroke="#d9d5c8" stroke-width="1.5"/>')
T(70, H - 28, 'Glue the stones in last, after painting: a small dot of gel superglue in the pocket, then drop the stone in. '
  'The colours follow the BBC\u2019s 3D model of the crown as far as the stones you bought allow.', 18.5, 'start', 400, GREY)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
       f'font-family="Helvetica Neue, Arial, sans-serif"><rect width="{W}" height="{H}" fill="#fbfaf6"/>' + '\n'.join(o) + '</svg>')
dst = os.path.join(HERE, 'preview', 'gem_guide.svg')
open(dst, 'w').write(svg)
print('wrote', dst, W, 'x', H)
