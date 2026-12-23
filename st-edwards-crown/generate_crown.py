#!/usr/bin/env python3
"""
St Edward's Crown - full-size (1:1) printable replica kit generator.

Builds every printable part as a watertight mesh, oriented for printing on a
256 x 256 x 256 mm printer (Bambu Lab P1S), plus an assembled preview.

    pip install manifold3d trimesh numpy
    python generate_crown.py            # writes ./stl, ./preview, jewel_schedule.md

All dimensions are millimetres.  Z = 0 is the bottom rim of the gold band.
The front of the crown faces -Y; +X is on your right when you look at the front.
"""
import json
import math
import os
import struct
import sys

import numpy as np
from manifold3d import CrossSection, JoinType, Manifold, Mesh, OpType

HERE = os.path.dirname(os.path.abspath(__file__))

# --------------------------------------------------------------------------
# Master dimensions (see README "How the size was worked out")
# --------------------------------------------------------------------------
AX, AY, NEXP = 78.0, 103.0, 2.8     # band outer wall: superellipse semi-axes / exponent
WALL = 4.0                          # band wall thickness
BAND_H = 40.0                       # band height
BEAD_D = 5.8                        # gold beads on the band
BEAD_PITCH = 7.0
LEAN_DEG = 4.0                      # crosses and fleurs-de-lis lean outwards
LEAN = math.tan(math.radians(LEAN_DEG))
PLQ_BACK, PLQ_FRONT = -3.8, -0.2    # plaque faces, relative to band outer wall
PLQ_T = PLQ_FRONT - PLQ_BACK
PLAQUE_H = 65.5                     # crosses / fleurs height above the band
CROSS_CY = BAND_H + 32.5            # centre of the crosses pattee
ARCH_W = 40.0                       # arch strip width
ARCH_T = 4.0                        # arch strip thickness
ARCH_BEAD_D = 6.0
HUB_R = 20.5                        # arches stop this far from the centre line
HUB_Z = 161.0                       # top face of the arch junction
MONDE_R = 20.5
MONDE_CZ = 190.0
TOPCROSS_CZ = 236.0
CLR = 0.2                           # general fit clearance per side
POCKET_EXTRA = 0.0                  # extra room per side on every jewel pocket (raise if stones are tight)
PIN_D = 7.9                         # dowel joining monde and hub
PEG_D = 4.0                         # hub pegs that lock the four arches
PEG_XY = (14.5, 6.0)                # peg position for the arch that runs along +X

QUAL = 48                           # circular segments for medium features

# --------------------------------------------------------------------------
# Small geometry helpers
# --------------------------------------------------------------------------

def poly(pts):
    """CrossSection from one polygon, any winding."""
    p = np.asarray(pts, dtype=np.float64)
    x, y = p[:, 0], p[:, 1]
    if np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y) < 0:
        p = p[::-1]
    return CrossSection([p])


def circle(r, n=QUAL):
    return CrossSection.circle(r, n)


def ellipse(a, b, n=64):
    return CrossSection.circle(1.0, n).scale((a, b))


def rect(w, h):
    return CrossSection.square((w, h), True)


def rrect(w, h, r, n=24):
    r = min(r, w / 2 - 1e-3, h / 2 - 1e-3)
    return CrossSection.square((w - 2 * r, h - 2 * r), True).offset(r, JoinType.Round, 2.0, n)


def cs_union(items):
    return CrossSection.batch_boolean(list(items), OpType.Add)


def union(items):
    items = [i for i in items if i is not None and not i.is_empty()]
    if not items:
        return Manifold()
    if len(items) == 1:
        return items[0]
    return Manifold.batch_boolean(items, OpType.Add)


def extrude(cs, z0, z1, scale_top=(1.0, 1.0)):
    return Manifold.extrude(cs, z1 - z0, 0, 0.0, scale_top).translate((0, 0, z0))


def bez2(p0, p1, p2, n=24):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2 = map(np.asarray, (p0, p1, p2))
    return (1 - t) ** 2 * p0 + 2 * t * (1 - t) * p1 + t ** 2 * p2


def bez3(p0, p1, p2, p3, n=40):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2, p3 = map(np.asarray, (p0, p1, p2, p3))
    return ((1 - t) ** 3 * p0 + 3 * t * (1 - t) ** 2 * p1
            + 3 * t ** 2 * (1 - t) * p2 + t ** 3 * p3)


def catmull_rom(ctrl, n_per=32, alpha=0.5):
    """Centripetal Catmull-Rom through ctrl[1:-1]; ctrl[0], ctrl[-1] set end tangents."""
    P = np.asarray(ctrl, dtype=np.float64)
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        t0 = 0.0
        t1 = t0 + np.linalg.norm(p1 - p0) ** alpha
        t2 = t1 + np.linalg.norm(p2 - p1) ** alpha
        t3 = t2 + np.linalg.norm(p3 - p2) ** alpha
        t = np.linspace(t1, t2, n_per, endpoint=False)[:, None]
        a1 = (t1 - t) / (t1 - t0) * p0 + (t - t0) / (t1 - t0) * p1
        a2 = (t2 - t) / (t2 - t1) * p1 + (t - t1) / (t2 - t1) * p2
        a3 = (t3 - t) / (t3 - t2) * p2 + (t - t2) / (t3 - t2) * p3
        b1 = (t2 - t) / (t2 - t0) * a1 + (t - t0) / (t2 - t0) * a2
        b2 = (t3 - t) / (t3 - t1) * a2 + (t - t1) / (t3 - t1) * a3
        out.append((t2 - t) / (t2 - t1) * b1 + (t - t1) / (t2 - t1) * b2)
    out.append(P[-2][None, :])
    return np.vstack(out)


class Curve:
    """Arc-length parametrised planar curve.  normal() is the right-hand normal."""

    def __init__(self, pts, closed, m=4096):
        pts = np.asarray(pts, dtype=np.float64)
        if closed:
            pts = np.vstack([pts, pts[:1]])
        seg = np.hypot(*np.diff(pts, axis=0).T)
        cum = np.r_[0.0, np.cumsum(seg)]
        self.L = float(cum[-1])
        self.closed = closed
        if closed:
            s = np.linspace(0, self.L, m, endpoint=False)
        else:
            s = np.linspace(0, self.L, m)
        P = np.column_stack([np.interp(s, cum, pts[:, 0]), np.interp(s, cum, pts[:, 1])])
        if closed:
            T = np.roll(P, -1, axis=0) - np.roll(P, 1, axis=0)
        else:
            T = np.gradient(P, axis=0)
        T /= np.linalg.norm(T, axis=1)[:, None]
        if closed:
            self.s = np.r_[s, self.L]
            self.P = np.vstack([P, P[:1]])
            self.T = np.vstack([T, T[:1]])
        else:
            self.s, self.P, self.T = s, P, T

    def at(self, s):
        s = np.asarray(s, dtype=np.float64)
        if self.closed:
            s = np.mod(s, self.L)
            ext = np.zeros_like(s)
        else:
            ext = np.where(s < 0, s, np.where(s > self.L, s - self.L, 0.0))
            s = np.clip(s, 0, self.L)
        px = np.interp(s, self.s, self.P[:, 0])
        py = np.interp(s, self.s, self.P[:, 1])
        tx = np.interp(s, self.s, self.T[:, 0])
        ty = np.interp(s, self.s, self.T[:, 1])
        n = np.hypot(tx, ty)
        tx, ty = tx / n, ty / n
        px, py = px + ext * tx, py + ext * ty      # straight extrapolation (open curves)
        return np.stack([px, py], -1), np.stack([tx, ty], -1), np.stack([ty, -tx], -1)


def mesh_from_grid(V, closed_u):
    """Manifold from a (nu, nv, 3) grid, closed in v; closed or capped in u."""
    nu, nv, _ = V.shape
    verts = V.reshape(-1, 3)
    idx = np.arange(nu * nv).reshape(nu, nv)
    tris = []
    iu = range(nu) if closed_u else range(nu - 1)
    for i in iu:
        i2 = (i + 1) % nu
        a = idx[i]
        b = idx[i2]
        a2 = np.roll(a, -1)
        b2 = np.roll(b, -1)
        tris.append(np.column_stack([a, b, b2]))
        tris.append(np.column_stack([a, b2, a2]))
    tris = np.vstack(tris)
    if not closed_u:
        c0 = len(verts)
        verts = np.vstack([verts, V[0].mean(0), V[-1].mean(0)])
        a = idx[0]
        tris = np.vstack([tris, np.column_stack([np.full(nv, c0), a, np.roll(a, -1)])])
        b = idx[-1]
        tris = np.vstack([tris, np.column_stack([np.full(nv, c0 + 1), np.roll(b, -1), b])])
    man = Manifold(Mesh(verts.astype(np.float32), tris.astype(np.uint32)))
    if man.volume() < 0:
        man = Manifold(Mesh(verts.astype(np.float32), tris[:, ::-1].astype(np.uint32).copy()))
    return man


def sweep_closed(curve, profile, n=720):
    """Sweep a (d, z) profile polygon round a closed plan curve (d = outward offset)."""
    prof = np.asarray(profile, dtype=np.float64)
    s = np.linspace(0, curve.L, n, endpoint=False)
    P, _, N = curve.at(s)
    V = np.zeros((n, len(prof), 3))
    V[:, :, 0] = P[:, 0:1] + N[:, 0:1] * prof[None, :, 0]
    V[:, :, 1] = P[:, 1:2] + N[:, 1:2] * prof[None, :, 0]
    V[:, :, 2] = prof[None, :, 1]
    return mesh_from_grid(V, True)


def tf_from_axes(o, ex, ey, ez):
    return np.column_stack([ex, ey, ez, o])


def rot_z(deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return np.array([[c, -s, 0, 0], [s, c, 0, 0], [0, 0, 1, 0]], dtype=np.float64)


def compose(a, b):
    """3x4 transform applying b first, then a."""
    A = np.vstack([a, [0, 0, 0, 1]])
    B = np.vstack([b, [0, 0, 0, 1]])
    return (A @ B)[:3]


# --------------------------------------------------------------------------
# Jewel pockets
# --------------------------------------------------------------------------
# The pockets are sized for the stones the kit is built round (see README, "Jewels"), so
# each one drops in and is glued:
#  - flat-back acrylic gems for the large stones, pocket = listed size + 0.2 to 0.25 mm per
#    side (the listings give inches, so 0.31 in may be 7.9 or 8.0 mm; both fit);
#  - flat-back glass rhinestones, 4 mm and 6.35 mm, for the small rounds, pocket = stone
#    + 0.25 to 0.3 mm per side;
#  - coloured 5.1 mm rounds from the smaller gem set for the eight small stones that are
#    coloured on the real crown (monde belt and top cross), pocket = stone + 0.2 mm per side.
STONES = {
    # code: (description, shape, stone (w, h), pocket (w, h))
    "R4": ("flat-back clear rhinestone 4 mm", "round", (4.0, 4.0), (4.5, 4.5)),
    "R5": ("flat-back round gem 5.1 mm (0.2 in)", "round", (5.1, 5.1), (5.5, 5.5)),
    "R6": ("flat-back clear rhinestone 6.35 mm", "round", (6.35, 6.35), (7.0, 7.0)),
    "R8": ("flat-back round gem 7.9 mm (0.31 in)", "round", (7.9, 7.9), (8.4, 8.4)),
    "R10": ("flat-back round gem 9.9 mm (0.39 in)", "round", (9.9, 9.9), (10.4, 10.4)),
    "SQ8": ("flat-back square gem 7.9 mm (0.31 in)", "rect", (7.9, 7.9), (8.4, 8.4)),
    "SQ12": ("flat-back square gem 11.9 mm (0.47 in)", "rect", (11.9, 11.9), (12.4, 12.4)),
    "RC10x14": ("flat-back rectangle gem 10.2 x 14.0 mm (0.4 x 0.55 in)", "rect",
                (10.2, 14.0), (10.6, 14.4)),
    "OV10x14": ("flat-back oval gem 9.7 x 13.7 mm (0.38 x 0.54 in)", "oval",
                (9.7, 13.7), (10.2, 14.2)),
}


def stone_outline(code, pocket=False):
    """Outline of a stone, or of its pocket."""
    _, shape, stone, slot = STONES[code]
    w, h = slot if pocket else stone
    if pocket:
        w, h = w + 2 * POCKET_EXTRA, h + 2 * POCKET_EXTRA
    if shape == "round":
        return circle(w / 2, 32 if w < 6.0 else 48)
    if shape == "oval":
        return ellipse(w / 2, h / 2)
    return rect(w, h)


COLOURS = {
    "clear": (0.93, 0.96, 1.0), "aqua": (0.62, 0.86, 0.93), "ruby": (0.75, 0.05, 0.12),
    "sapphire": (0.10, 0.25, 0.80), "emerald": (0.02, 0.45, 0.25), "amethyst": (0.48, 0.18, 0.62),
    "pink": (0.88, 0.30, 0.52), "green": (0.05, 0.33, 0.20), "topaz": (0.95, 0.80, 0.45),
}
# The colours follow the BBC's 3D model of the crown (see README, Sources); the front of the
# band also follows the reference photograph.  Its light blue stones are taken as sapphire.

JEWELS = []     # dicts: part, code, colour, where, world transform (assembled)


class Pockets:
    """Collects jewel pockets for one part: flat-bottomed cutters + preview gems."""

    def __init__(self, part):
        self.part = part
        self.cutters = []
        self.gems = []      # (colour, manifold) in the part's build coordinates
        self.slots = []     # (code, where, pocket outline, frame, floor)

    def add(self, code, colour, tf, floor, where, rot=0.0):
        """tf: 3x4 local frame (x right, y up, z outward) on the surface.
        floor: pocket floor height above the frame origin.
        colour: a name, or one name per copy of a part that is printed twice."""
        outline = stone_outline(code, pocket=True)
        if rot:
            outline = outline.rotate(rot)
        cut = extrude(outline, floor, floor + 8.0).transform(tf)
        self.cutters.append(cut)
        self.slots.append((code, where, outline, tf, floor))
        w, h = STONES[code][2]
        gem_h = max(1.4, 0.42 * min(w, h))
        stone = stone_outline(code)
        if rot:
            stone = stone.rotate(rot)
        gem = union([extrude(stone, floor, floor + 0.35 * gem_h),
                     extrude(stone, floor + 0.35 * gem_h, floor + gem_h, (0.55, 0.55))])
        self.gems.append((colour, gem.transform(tf)))
        JEWELS.append(dict(part=self.part, code=code, colour=colour, where=where))

    def cut(self, man):
        if not self.cutters:
            return man
        return man - union(self.cutters)

    def thin_walls(self, man, wall=0.4):
        """Pockets with less than `wall` of plastic round them, just above the pocket floor."""
        bad = []
        for code, where, outline, tf, floor in self.slots:
            ring = outline.offset(wall, JoinType.Round) - outline
            ring = extrude(ring, floor + 0.05, floor + 0.35).transform(tf)
            missing = 1.0 - (ring ^ man).volume() / ring.volume()
            if missing > 0.02:
                bad.append((code, where, round(100 * missing)))
        return bad


def boss(top_outline, h, base_z=-0.3):
    """Raised jewel mount with ~45 degree flanks; top_outline is the flat top."""
    x0, y0, x1, y1 = top_outline.bounds()
    w, hh = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    total = h - base_z
    sx, sy = w / (w + 2 * total), hh / (hh + 2 * total)
    base = top_outline.translate((-cx, -cy)).scale((1 / sx, 1 / sy))
    return extrude(base, base_z, h, (sx, sy)).translate((cx, cy, 0))


# --------------------------------------------------------------------------
# Plan curve of the band and surface frames
# --------------------------------------------------------------------------

def make_plan_curve():
    t = np.linspace(0, 2 * np.pi, 40000, endpoint=False) + 1.5 * np.pi   # start at the front
    c, s = np.cos(t), np.sin(t)
    x = AX * np.sign(c) * np.abs(c) ** (2 / NEXP)
    y = AY * np.sign(s) * np.abs(s) ** (2 / NEXP)
    return Curve(np.column_stack([x, y]), True, 8192)


PLAN = make_plan_curve()


def k_s(k):
    """Arc-length position of the k-th of 16 stations (0 = front, 4 = right, 8 = back)."""
    return PLAN.L * k / 16.0


def band_frame(s, y, d=0.0, lean=False):
    """Frame on the band / plaque surface at arc length s and height y."""
    P, T, N = PLAN.at(s)
    T3 = np.array([T[0], T[1], 0.0])
    N3 = np.array([N[0], N[1], 0.0])
    Z3 = np.array([0.0, 0.0, 1.0])
    if lean:
        d = d + (y - BAND_H) * LEAN
        up = Z3 + LEAN * N3
        up /= np.linalg.norm(up)
    else:
        up = Z3
    out = np.cross(T3, up)
    o = np.array([P[0] + N[0] * d, P[1] + N[1] * d, y])
    return tf_from_axes(o, T3, up, out)


def warp_to_band(man, s0, lean):
    """Flat design space (x along wall, y = world z, z outward) -> round the band."""
    def f(v):
        v = np.asarray(v)
        d = v[:, 2] + ((v[:, 1] - BAND_H) * LEAN if lean else 0.0)
        P, _, N = PLAN.at(v[:, 0] + s0)
        return np.column_stack([P[:, 0] + N[:, 0] * d, P[:, 1] + N[:, 1] * d, v[:, 1]])
    return man.refine_to_length(1.6).warp_batch(f)


# --------------------------------------------------------------------------
# Band clusters
# --------------------------------------------------------------------------
# centre stones of the 16 band clusters, starting at the front and going round to the
# viewer's right, towards the wearer's left side (5th), the back (9th) and the wearer's
# right side (13th)
BAND_COLOURS = ["emerald", "aqua", "green", "pink", "emerald", "aqua", "topaz", "green",
                "emerald", "topaz", "aqua", "clear", "ruby", "pink", "green", "amethyst"]


# Half-size of the window the eight small stones are laid out round, and of the mount's
# middle.  It is the centre stone the kit was first drawn for (14 mm square, 10 x 14 mm
# rectangle), so the small stones and the mount stay as they were with a smaller centre stone.
CLUSTER_WINDOW = {"SQ12": (7.2, 7.2), "RC10x14": (5.2, 7.2)}


def cluster_layout(code):
    hx, hy = CLUSTER_WINDOW[code]
    g = 2.2 + 0.8                                   # small stone centre to window edge
    small = [(hx + g, 0), (-hx - g, 0), (0, hy + g), (0, -hy - g)]
    q = g / math.sqrt(2) + 0.15
    small += [(sx * (hx + q), sy * (hy + q)) for sx in (1, -1) for sy in (1, -1)]
    return small


def band_cluster_boss(code):
    hx, hy = CLUSTER_WINDOW[code]
    lobes = [rrect(2 * hx + 1.8, 2 * hy + 1.8, 1.2)]
    lobes += [circle(3.0, 28).translate(p) for p in cluster_layout(code)]
    top = cs_union(lobes).offset(0.35, JoinType.Round).offset(-0.35, JoinType.Round)
    # the lobes are added one by one as well, so the flanks in the notches between them
    # slope outwards and every small pocket keeps a full wall down to its floor
    return union([boss(top, 1.5)] + [boss(lobe, 1.5) for lobe in lobes])


# --------------------------------------------------------------------------
# Cross pattee outline
# --------------------------------------------------------------------------

def cross_outline(c, top, side, bottom, base_ext=0.0):
    """c: half centre square.  top/bottom = (length, half end width); side = (length, half end height)."""
    lt, wt = top
    ls, hs = side
    lb, wb = bottom

    def vert_ctrl(l, w):
        return np.array([c + 0.40 * (w - c), c + 0.55 * l])

    def horiz_ctrl(l, h):
        return np.array([c + 0.58 * l, c + 0.25 * (h - c)])

    pts = []
    # right arm outer edge
    pts += [(c + ls, -hs), (c + ls, hs)]
    pts += list(bez2((c + ls, hs), horiz_ctrl(ls, hs), (c, c)))[1:]
    pts += list(bez2((c, c), vert_ctrl(lt, wt), (wt, c + lt)))[1:]
    pts += [(-wt, c + lt)]
    m = vert_ctrl(lt, wt) * (-1, 1)
    pts += list(bez2((-wt, c + lt), m, (-c, c)))[1:]
    m = horiz_ctrl(ls, hs) * (-1, 1)
    pts += list(bez2((-c, c), m, (-c - ls, hs)))[1:]
    pts += [(-c - ls, -hs)]
    m = horiz_ctrl(ls, hs) * (-1, -1)
    pts += list(bez2((-c - ls, -hs), m, (-c, -c)))[1:]
    m = vert_ctrl(lb, wb) * (-1, -1)
    pts += list(bez2((-c, -c), m, (-wb, -c - lb)))[1:]
    if base_ext:
        pts += [(-wb, -c - lb - base_ext), (wb, -c - lb - base_ext)]
    pts += [(wb, -c - lb)]
    m = vert_ctrl(lb, wb) * (1, -1)
    pts += list(bez2((wb, -c - lb), m, (c, -c)))[1:]
    m = horiz_ctrl(ls, hs) * (1, -1)
    pts += list(bez2((c, -c), m, (c + ls, -hs)))[1:-1]
    return poly(pts)



def notched_plaque(outline, z_back, z_front, web=0.6, step=0.3):
    """Plate whose silhouette is `outline` on the front face.  The two LOWER gaps between the
    arms are closed at the back by a thin web and the edges above them slope at 45 degrees, so
    the side arms print upright without support.  The webs can be cut out afterwards."""
    x0, y0, x1, y1 = outline.bounds()
    lower = (outline.hull() - outline) ^ rect(x1 - x0 + 2, 200).translate((0, -100 - 6.0))
    lower = lower.offset(0.05, JoinType.Round)
    layers = [extrude(outline + lower, z_back, z_back + web)]
    z = z_back + web
    while z < z_front - 1e-6:
        z1 = min(z + step, z_front)
        grow = z_front - z1
        cs = outline if grow < 1e-6 else outline + (outline.offset(grow, JoinType.Round, 2.0, 16) ^ lower)
        layers.append(extrude(cs, z - 0.02, z1))
        z = z1
    return union(layers)


BAND_CROSS = dict(c=12.5, top=(20.5, 32.3), side=(25.0, 20.75), bottom=(20.0, 32.3))


# Stones of the four crosses pattee on the band, by station (0 = front, 4 = on your right as
# you face the front, i.e. the wearer's left, 8 = back, 12 = the wearer's right).  Each
# entry is (centre, top arm, left arm, right arm, bottom arm), the cross seen from outside;
# an arm's colour is its middle stone, between two aqua ones.  Read off the BBC's 3D model
# of the crown (see README, Sources); its light blue stones are taken as sapphire.
CROSS_COLOURS = {
    0: ("aqua", "ruby", "ruby", "ruby", "sapphire"),
    4: ("green", "green", "amethyst", "green", "amethyst"),
    8: ("aqua", "sapphire", "green", "green", "ruby"),
    12: ("amethyst", "ruby", "sapphire", "green", "sapphire"),
}


def band_cross_flat(pk, s0, colours):
    """Cross pattee in flat design space, centred at x = 0, y = CROSS_CY."""
    g = BAND_CROSS
    c = g["c"]
    outline = cross_outline(c, g["top"], g["side"], g["bottom"], base_ext=4.0)
    body = [notched_plaque(outline, PLQ_BACK, PLQ_FRONT)]
    f = PLQ_FRONT
    mounts = []
    # centre stone
    mounts.append((boss(rrect(16.4 + 2.4, 16.4 + 2.4, 1.2), 1.6), (0, 0)))
    row = cs_union([rrect(8.4 + 1.6, 8.4 + 1.6, 0.9).translate((i * 9.0, 0)) for i in (-1, 0, 1)])
    ty = c + 10.7
    sx = c + 13.0
    mounts.append((boss(row, 1.5), (0, ty)))
    mounts.append((boss(row, 1.5), (0, -ty)))
    mounts.append((boss(row.rotate(90), 1.5), (sx, 0)))
    mounts.append((boss(row.rotate(90), 1.5), (-sx, 0)))
    clip = extrude(outline.offset(-0.6, JoinType.Round), -10, 10)
    for b, (x, y) in mounts:
        body.append((b.translate((x, y, f))) ^ clip)
    flat = union(body).translate((0, CROSS_CY, 0))

    def fr(x, y):
        return band_frame(s0 + x, CROSS_CY + y, PLQ_FRONT, lean=True)

    centre, top, left, right, bottom = colours
    pk.add("SQ12", centre, fr(0, 0), 0.1, "cross pattee centre")
    # +x in the flat design runs to the right as the cross is seen from outside
    for i in (-1, 0, 1):
        pk.add("SQ8", top if i == 0 else "aqua", fr(i * 9.0, ty), 0.3, "cross pattee arm")
        pk.add("SQ8", right if i == 0 else "aqua", fr(sx, i * 9.0), 0.3, "cross pattee arm")
        pk.add("SQ8", left if i == 0 else "aqua", fr(-sx, i * 9.0), 0.3, "cross pattee arm")
    for i in (-1, 0, 1):
        pk.add("SQ8", bottom if i == 0 else "aqua", fr(i * 9.0, -ty), 0.3, "cross pattee arm")
    return flat


# --------------------------------------------------------------------------
# Fleur-de-lis
# --------------------------------------------------------------------------
HORN = [np.array(p, dtype=float) for p in ((6.0, 15.5), (16.0, 25.0), (27.5, 36.0), (30.0, 51.0))]
HORN_TIP = HORN[3] + (0.5, 1.5)
LEAF = [np.array(p, dtype=float) for p in ((11.0, 4.0), (16.0, 9.5), (21.0, 16.5))]


def horn_point(u):
    p0, p1, p2, p3 = HORN
    return ((1 - u) ** 3 * p0 + 3 * u * (1 - u) ** 2 * p1 + 3 * u ** 2 * (1 - u) * p2 + u ** 3 * p3)


def ribbon(centre, w0, w1):
    c = np.asarray(centre)
    d = np.gradient(c, axis=0)
    d /= np.linalg.norm(d, axis=1)[:, None]
    nrm = np.column_stack([d[:, 1], -d[:, 0]])
    w = np.linspace(w0, w1, len(c))[:, None]
    return np.vstack([c + nrm * w, (c - nrm * w)[::-1]])


def fleur_outline():
    parts = []
    # foot (embedded 4 mm into the band)
    r = list(bez2((15.0, 0.0), (9.5, 6.0), (10.0, 16.0), 16))
    foot = [(15.0, -4.0)] + r + [(-x, y) for x, y in r[::-1]] + [(-15.0, -4.0)]
    parts.append(poly(foot))
    parts.append(rrect(27.0, 6.4, 2.4).translate((0, 18.0)))
    # central petal
    r = list(bez3((5.5, 19.0), (15.5, 28.0), (11.5, 47.0), (0.0, PLAQUE_H), 48))
    parts.append(poly(r + [(-x, y) for x, y in r[::-1]][1:]))
    # side petals and the small lower leaves
    horn = ribbon([horn_point(t) for t in np.linspace(0, 1, 40)], 6.2, 4.6)
    leaf = ribbon(bez2(*LEAF, n=20), 3.4, 2.6)
    for sgn in (1, -1):
        parts.append(poly(horn * (sgn, 1)))
        parts.append(circle(6.0, 48).translate((sgn * HORN_TIP[0], HORN_TIP[1])))
        parts.append(poly(leaf * (sgn, 1)))
        parts.append(circle(3.3, 32).translate((sgn * LEAF[2][0], LEAF[2][1])))
    out = cs_union(parts)
    return out.offset(0.5, JoinType.Round).offset(-0.5, JoinType.Round)


def fleur_flat(pk, s0, colour):
    outline = fleur_outline()
    body = [extrude(outline, PLQ_BACK, PLQ_FRONT)]
    f = PLQ_FRONT
    clip = extrude(outline.offset(-0.5, JoinType.Round), -10, 10)
    # code, colour, position, mount height, mount top radius, where.  The mounts keep the
    # sizes the kit has always had; the 3.6 mm ones were drawn for a 5 mm stone.
    stones = [("R8", colour, (0.0, 25.5), 1.4, 5.1, "fleur-de-lis centre"),
              ("R6", "clear", (0.0, 7.5), 1.2, 4.1, "fleur-de-lis foot"),
              ("R6", "clear", (0.0, 37.5), 1.2, 4.1, "fleur-de-lis petal"),
              ("R4", "clear", (0.0, 46.5), 1.1, 3.6, "fleur-de-lis petal"),
              ("R4", "clear", (0.0, 54.0), 1.0, 3.1, "fleur-de-lis petal")]
    for sgn in (1, -1):
        for u, h, rad in ((0.38, 1.0, 3.6), (0.66, 1.0, 3.1)):
            p = horn_point(u)
            stones.append(("R4", "clear", (sgn * p[0], p[1]), h, rad, "fleur-de-lis petal"))
        stones.append(("R6", "clear", (sgn * HORN_TIP[0], HORN_TIP[1]), 1.2, 4.1, "fleur-de-lis petal"))
        stones.append(("R4", "clear", (sgn * LEAF[2][0], LEAF[2][1]), 0.9, 3.1, "fleur-de-lis leaf"))
    for code, col, (x, y), h, rad, where in stones:
        b = boss(circle(rad, 36), h).translate((x, y, f)) ^ clip
        body.append(b)
        pk.add(code, col, band_frame(s0 + x, BAND_H + y, PLQ_FRONT, lean=True), h - 1.1, where)
    return union(body).translate((0, BAND_H, 0))


# --------------------------------------------------------------------------
# Coronet = band + 4 crosses + 4 fleurs-de-lis (one print)
# --------------------------------------------------------------------------

def build_coronet():
    pk = Pockets("coronet")
    wall = sweep_closed(PLAN, [(-WALL, 0), (0, 0), (0, BAND_H), (-WALL, BAND_H)], 1440)
    solids = [wall]

    # bead rows
    n_beads = int(round(PLAN.L / BEAD_PITCH))
    s = (np.arange(n_beads) + 0.5) * PLAN.L / n_beads
    P, _, N = PLAN.at(s)
    r = BEAD_D / 2
    sph = Manifold.sphere(r, 20)
    for z in (1.0 + r, BAND_H - 1.0 - r):
        for (px, py), (nx, ny) in zip(P, N):
            solids.append(sph.translate((px + nx * 0.4, py + ny * 0.4, z)))

    # sixteen jewel clusters
    for k in range(16):
        code = "SQ12" if k % 2 == 0 else "RC10x14"
        s0 = k_s(k)
        solids.append(warp_to_band(band_cluster_boss(code).translate((0, BAND_H / 2, 0)), s0, False))
        pk.add(code, BAND_COLOURS[k], band_frame(s0, BAND_H / 2), 0.1, "band cluster centre")
        for x, y in cluster_layout(code):
            pk.add("R4", "clear", band_frame(s0 + x, BAND_H / 2 + y), 0.5, "band cluster surround")

    plaques = {}
    for k in (0, 4, 8, 12):
        plaques[k] = warp_to_band(band_cross_flat(pk, k_s(k), CROSS_COLOURS[k]), k_s(k), True)
    # the fleur-de-lis at station 14 is the one at the front on the wearer's right
    for k, col in zip((2, 6, 10, 14), ("ruby", "ruby", "ruby", "sapphire")):
        plaques[k] = warp_to_band(fleur_flat(pk, k_s(k), col), k_s(k), True)
    solids += list(plaques.values())
    man = pk.cut(union(solids))
    return man, pk, plaques, n_beads


# --------------------------------------------------------------------------
# Arches
# --------------------------------------------------------------------------
LEAN_A = math.radians(LEAN_DEG)
LHAT = np.array([math.sin(LEAN_A), math.cos(LEAN_A)])      # (r, z) up the plaque
RHAT = np.array([math.cos(LEAN_A), -math.sin(LEAN_A)])     # (r, z) outward

# outer-face profile of a side arch, traced from the reference photograph (r, z)
ARCH_CTRL = [(93.5, 116.5), (99.0, 123.0), (102.8, 130.5), (105.0, 139.0), (105.8, 147.0),
             (104.8, 156.0), (101.7, 164.0), (96.3, 171.2), (88.7, 176.2), (80.0, 178.6),
             (70.0, 177.6), (59.0, 174.2), (48.5, 169.3), (38.0, 164.6), (29.0, 161.9)]


def arch_curve(long_axis):
    r_wall = AY if long_axis else AX
    base = np.array([r_wall + PLQ_FRONT + PLAQUE_H * LEAN, BAND_H + PLAQUE_H])
    shift = (AY - AX) if long_axis else 0.0
    ctrl = []
    for r, z in ARCH_CTRL:
        w = min(1.0, max(0.0, (r - HUB_R) / (80.0 - HUB_R)))
        ctrl.append((r + shift * w, z))
    pts = ([base - 6 * LHAT, base, base + 3.0 * LHAT, base + 6.5 * LHAT + 1.6 * RHAT] + ctrl
           + [(HUB_R, HUB_Z), (HUB_R - 8.0, HUB_Z)])
    dense = catmull_rom(pts, 40)
    return Curve(dense, False, 4096), base


def xz_prism(pts_xz, y0, y1):
    """Extrude an (x, z) polygon along world Y between y0 and y1."""
    cs = poly(pts_xz)
    m = Manifold.extrude(cs, y1 - y0)                # local (x, y=z_world, z)
    # local (x, y, z) -> world (x, -z, y), then shift so Y spans y0..y1
    return m.transform(np.array([[1, 0, 0, 0], [0, 0, -1, y1], [0, 1, 0, 0]], dtype=np.float64))


def arch_frame(curve, s, t, d=0.0):
    P, T, N = curve.at(s)
    o = np.array([P[0] + N[0] * d, -t, P[1] + N[1] * d])
    ex = np.array([T[0], 0.0, T[1]])
    ey = np.array([0.0, -1.0, 0.0])
    ez = np.array([N[0], 0.0, N[1]])
    return tf_from_axes(o, ex, ey, ez)


def warp_to_arch(man, curve, s0):
    def f(v):
        v = np.asarray(v)
        P, _, N = curve.at(v[:, 0] + s0)
        return np.column_stack([P[:, 0] + N[:, 0] * v[:, 2], -v[:, 1], P[:, 1] + N[:, 1] * v[:, 2]])
    return man.refine_to_length(1.6).warp_batch(f)


def quatrefoil_layout():
    return [("R4", (0.0, 0.0))] + [("R6", (sx * 4.5, sy * 4.5)) for sx in (1, -1) for sy in (1, -1)]


def build_arch(long_axis, cross_plaque):
    """Half-arch in assembled position along +X.  cross_plaque: the plaque it clips on to."""
    name = "arch_front_back" if long_axis else "arch_side"
    pk = Pockets(name)
    curve, base = arch_curve(long_axis)
    L = curve.L
    hw = ARCH_W / 2

    s = np.linspace(0, L, 500)
    Po, _, No = curve.at(s)
    Pi = Po - No * ARCH_T
    solids = [xz_prism(np.vstack([Po, Pi[::-1]]), -hw, hw)]

    def loc(pts):   # (R, L) local coordinates at the top of the cross -> (r, z)
        return [tuple(base + p[0] * RHAT + p[1] * LHAT) for p in pts]

    # front lip that hooks over the top edge of the cross
    solids.append(xz_prism(loc([(-0.5, -2.5), (1.9, -2.5), (1.9, 0.5), (-0.5, 3.4)]), -hw, hw))
    # gusset joining the strip to the back tang
    gus = [base + (-6.8) * RHAT + 0.0 * LHAT, base + (-6.8) * RHAT + 4.0 * LHAT,
           base + (-3.0) * RHAT + 0.0 * LHAT]
    gus += [p for p in Pi[(s > 0.5) & (s < 16.0)]]
    solids.append(xz_prism(CrossSection([np.array(gus)]).hull().to_polygons()[0], -hw, hw))
    # back tang, tapered so it stays hidden behind the top arm of the cross
    tang = xz_prism(loc([(-6.8, -12.0), (-3.0, -12.0), (-3.0, 0.5), (-6.8, 0.5)]), -hw, hw)
    taper = Manifold.extrude(poly([(-8, -12.5), (8, -12.5), (20.5, 0.0), (20.5, 2.0),
                                   (-20.5, 2.0), (-20.5, 0.0)]), 12.0).translate((0, 0, -9.0))
    # taper local (x=t, y=L, z=R) -> world: r,z = base + R*RHAT + L*LHAT ; Y = t
    tfm = np.array([[0, LHAT[0], RHAT[0], base[0]], [1, 0, 0, 0], [0, LHAT[1], RHAT[1], base[1]]],
                   dtype=np.float64)
    solids.append(tang ^ taper.transform(tfm))

    # pin-wheel tongue under the hub plate (keeps the junction self-locating)
    tongue = Manifold.cube((HUB_R + 0.3 - 8.2, 27.8, 2.0)).translate((8.2, -7.8, HUB_Z - ARCH_T))
    tongue -= Manifold.cylinder(6.0, PEG_D / 2 + 0.25, -1, 32, True).translate(
        (PEG_XY[0], PEG_XY[1], HUB_Z - ARCH_T + 1.0))
    solids.append(tongue)

    # bead rows
    r = ARCH_BEAD_D / 2
    nb = int((L - 7.0) / 6.9)
    # the bead rows end 0.8 mm earlier than the strip, so the last bead clears the edge of the hub plate
    sb = 4.5 + np.arange(nb + 1) * (L - 7.8) / nb
    sph = Manifold.sphere(r, 20)
    for t in (-(hw - 3.4), hw - 3.4):
        for sv in sb:
            f = arch_frame(curve, sv, t, 0.4)
            solids.append(sph.translate(tuple(f[:, 3])))

    # jewel clusters
    # (lower, upper) oval.  A half-arch is printed twice, so a colour may be a pair: for the
    # side arch (wearer's left, wearer's right), for the long arch (back, front).
    lower = ("amethyst", "emerald") if long_axis else ("ruby", "emerald")
    colours_big = (lower, "emerald")
    plan = [(0.125, "Q"), (0.315, "B"), (0.505, "Q"), (0.69, "B"), (0.865, "Q")]
    nbig = 0
    for frac, kind in plan:
        s0 = frac * L
        if kind == "Q":
            lay = quatrefoil_layout()
            top = cs_union([circle(3.1 if c == "R4" else 4.1, 32).translate(p) for c, p in lay])
            top = top.offset(0.4, JoinType.Round).offset(-0.4, JoinType.Round)
            solids.append(warp_to_arch(boss(top, 1.4), curve, s0))
            for c, (x, y) in lay:
                pk.add(c, "clear", arch_frame(curve, s0 + x, y), 0.3, "arch quatrefoil")
        else:
            top = ellipse(10.2, 7.7)
            solids.append(warp_to_arch(boss(top, 1.6), curve, s0))
            pk.add("OV10x14", colours_big[nbig], arch_frame(curve, s0, 0.0), 0.1,
                   "arch large stone", rot=90.0)
            nbig += 1

    man = union(solids)
    # carve the seat for the top edge of the cross (with fitting clearance)
    cutters = []
    for dr, dz in ((0.0, 0.0), (0.3, 0.0), (-0.3, 0.0), (0.0, 0.25)):
        cutters.append(cross_plaque.translate((dr, 0, dz)))
    man = man - union(cutters)
    man = pk.cut(man)
    return man, pk, curve


# --------------------------------------------------------------------------
# Hub, monde, pin, top cross
# --------------------------------------------------------------------------


def build_hub():
    side = 2 * HUB_R - 0.4
    plate = Manifold.cube((side, side, 2.0), True).translate((0, 0, HUB_Z - 1.0))
    core = Manifold.cube((15.6, 15.6, 2.4), True).translate((0, 0, HUB_Z - 3.0 - 0.2 + 0.4))
    hole = Manifold.cylinder(10, PIN_D / 2 + 0.2, -1, 48, True).translate((0, 0, HUB_Z - 2))
    pegs = []
    for k in range(4):
        a = math.radians(90 * k)
        x = PEG_XY[0] * math.cos(a) - PEG_XY[1] * math.sin(a)
        y = PEG_XY[0] * math.sin(a) + PEG_XY[1] * math.cos(a)
        pegs.append(Manifold.cylinder(2.0, PEG_D / 2, PEG_D / 2, 32).translate((x, y, HUB_Z - 3.8)))
    return (plate + core + union(pegs)) - hole


def build_monde():
    pk = Pockets("monde")
    R = MONDE_R
    cz = MONDE_CZ
    parts = [Manifold.sphere(R, 128).translate((0, 0, cz))]
    # pedestal: flange, neck and a 45 degree cone up to the sphere (prints without support)
    parts.append(Manifold.cylinder(1.4, 13.0, 13.0, 96).translate((0, 0, HUB_Z)))
    parts.append(Manifold.cylinder(3.0, 13.0, 10.0, 96).translate((0, 0, HUB_Z + 1.4)))
    parts.append(Manifold.cylinder(5.7, 10.0, 10.0, 96).translate((0, 0, HUB_Z + 4.3)))
    z45 = cz - R * math.sin(math.radians(45))          # cone meets the sphere at 45 degrees
    r45 = R * math.cos(math.radians(45))
    parts.append(Manifold.cylinder(r45 - 10.0 + 0.5, 10.0, r45 + 0.5, 96)
                 .translate((0, 0, z45 - (r45 - 10.0))))
    # jewelled belt
    belt = poly([(R - 1.5, -6.2), (R + 1.1, -3.6), (R + 1.1, 3.6), (R - 1.5, 5.4)])
    parts.append(Manifold.revolve(belt, 128).translate((0, 0, cz)))
    # arched bands over the top, with beads
    upper = Manifold.cube((60, 60, 30), True).translate((0, 0, cz + 15 + 3.0))
    disc = Manifold.cylinder(5.6, R + 0.9, R + 0.9, 128, True)
    parts.append(disc.rotate((90, 0, 0)) ^ upper)
    parts.append(disc.rotate((0, 90, 0)) ^ upper)
    sph = Manifold.sphere(1.8, 16)
    for az in (0, 90, 180, 270):
        for lat in (17, 29, 41, 53, 65):
            a, b = math.radians(az), math.radians(lat)
            rr = R + 0.9
            parts.append(sph.translate((rr * math.cos(b) * math.cos(a), rr * math.cos(b) * math.sin(a),
                                        cz + rr * math.sin(b))))
    # collar for the cross
    parts.append(Manifold.cylinder(4.5, 10.4, 7.6, 64).translate((0, 0, cz + R - 3.0)))
    man = union(parts)
    for i in range(8):
        a = math.radians(i * 45.0)
        o = np.array([(R + 1.1) * math.cos(a), (R + 1.1) * math.sin(a), cz])
        ez = np.array([math.cos(a), math.sin(a), 0.0])
        ex = np.array([-math.sin(a), math.cos(a), 0.0])
        ey = np.cross(ez, ex)
        # the four stones facing front, back and sides are coloured: i = 0 is the wearer's
        # left side, 2 the back, 4 the wearer's right side, 6 the front
        if i % 2 == 0:
            pk.add("R5", "green" if i % 4 == 0 else "ruby", tf_from_axes(o, ex, ey, ez), -1.1,
                   "monde belt, front, back and sides")
        else:
            pk.add("R4", "clear", tf_from_axes(o, ex, ey, ez), -1.1, "monde belt")
    man = pk.cut(man)
    top = cz + R + 1.5
    man -= Manifold.cube((12.4, 6.9, 12.0), True).translate((0, 0, top - 10.5 + 6.0 - 0.5))
    man -= Manifold.cylinder(9.0, PIN_D / 2 + 0.2, -1, 48).translate((0, 0, HUB_Z - 1.0))
    return man, pk, top


def build_pin():
    return Manifold.cylinder(11.4, PIN_D / 2, PIN_D / 2, 64)


TOP_CROSS = dict(c=5.5, arm=(17.25, 15.5))
TC_T = 3.2


def build_top_cross_half():
    """One half (front or back face) of the cross on the monde, flat on the bed."""
    pk = Pockets("top_cross_half")
    g = TOP_CROSS
    c = g["c"]
    l, w = g["arm"]
    outline = cross_outline(c, (l, w), (l, w), (l + 0.75, w))
    tab = rect(12.0, 11.5).translate((0, -(c + l + 0.75) - 4.75))
    body = [extrude(outline + tab, 0, TC_T)]
    # top bead and the two pear-shaped drops (half-round; full once the halves are glued)
    tip = c + l
    half = Manifold.cube((200, 200, 100), True).translate((0, 0, 50))
    ball = Manifold.sphere(6.5, 48).translate((0, tip + 8.5, 0))
    neck = Manifold.sphere(3.0, 24).translate((0, tip + 0.6, 0))
    body.append(Manifold.batch_hull([neck, Manifold.sphere(3.0, 24).translate((0, tip + 4.0, 0))]) ^ half)
    body.append(ball ^ half)
    for sgn in (1, -1):
        big = Manifold.sphere(5.2, 40).translate((sgn * 27.6, -8.0, 0))
        small = Manifold.sphere(1.9, 20).translate((sgn * 26.2, 3.5, 0))
        link = Manifold.sphere(1.9, 20).translate((sgn * 22.0, 5.5, 0))
        body.append(Manifold.batch_hull([big, small]) ^ half)
        body.append(Manifold.batch_hull([small, link]) ^ half)
    # mounts
    body.append(boss(circle(5.2 + 1.2, 48), 1.2).translate((0, 0, TC_T)))
    arm_pos = [(0, 13.2), (0, -13.2), (13.2, 0), (-13.2, 0)]
    for p in arm_pos:
        body.append(boss(circle(3.2 + 1.0, 40), 1.0).translate((p[0], p[1], TC_T)))
    man = union(body)

    def fr(x, y):
        return np.array([[1, 0, 0, x], [0, 1, 0, y], [0, 0, 1, TC_T]], dtype=np.float64)

    pk.add("R10", "clear", fr(0, 0), -0.4, "top cross centre")
    # The side arms carry coloured stones.  The half is printed twice, so each colour is a
    # pair (front face, back face); +x is the wearer's left on the front face and the
    # wearer's right on the back face.
    for p in arm_pos[:2]:
        pk.add("R6", "clear", fr(*p), -0.4, "top cross top and bottom arm")
    pk.add("R5", ("ruby", "green"), fr(*arm_pos[2]), -0.4, "top cross side arm")
    pk.add("R5", ("ruby", "ruby"), fr(*arm_pos[3]), -0.4, "top cross side arm")
    for sx in (1, -1):
        for sy in (1, -1):
            pk.add("R4", "clear", fr(sx * 9.2, sy * 19.5), -1.1, "top cross arm tip")
            pk.add("R4", "clear", fr(sx * 19.5, sy * 9.2), -1.1, "top cross arm tip")
    man = pk.cut(man)
    # alignment holes for 1.75 mm filament offcuts (back face)
    for x in (8.4, -8.4):
        man -= Manifold.cylinder(2.4, 1.05, 1.05, 24).translate((x, 0, -0.01))
    return man, pk


def top_cross_tf(front, cross_base_z):
    """Print coordinates of a top-cross half -> assembled position."""
    g = TOP_CROSS
    cz = cross_base_z + g["c"] + g["arm"][0] + 0.75
    if front:
        m = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, cz]], dtype=np.float64)
    else:
        m = np.array([[-1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, cz]], dtype=np.float64)
    return m


# --------------------------------------------------------------------------
# Optional ermine band (a base ring the crown sits on; paint white or cover in fur)
# --------------------------------------------------------------------------

def build_ermine():
    # (offset from band wall, z).  The inside flares open downwards so it can sit on a head.
    prof = [(1.0, -27.9), (1.8, -28.7), (5.3, -28.7), (12.0, -22.0), (15.6, -16.0),
            (17.0, -9.0), (16.5, -3.0), (14.2, 1.4), (10.0, 3.2), (6.2, 2.2), (4.6, 0.0),
            (-4.25, 0.0), (-4.25, 6.0), (-6.4, 6.0), (-6.4, 0.0)]
    ring = sweep_closed(PLAN, prof, 720)
    # raised "ermine tails" to guide painting (black on white): a 0.9 mm relief that follows
    # the curved surface, pointed at the bottom so it prints without support
    fat = np.asarray(poly(prof).offset(0.9, JoinType.Round).to_polygons()[0], dtype=np.float64)

    def area(q):
        q = np.asarray(q, dtype=np.float64)
        return 0.5 * float(np.sum(q[:, 0] * np.roll(q[:, 1], -1) - np.roll(q[:, 0], -1) * q[:, 1]))

    if area(fat) * area(prof) < 0:
        fat = fat[::-1]
    shell = sweep_closed(PLAN, fat, 720)
    tail = CrossSection.batch_hull([circle(3.2, 32).translate((0, -3.0)),
                                    circle(0.25, 8).translate((0, -7.6)),
                                    circle(1.0, 16).translate((0, 7.0))])
    spots = []
    n = 14
    for i in range(n):
        s0 = PLAN.L * (i + 0.5) / n
        tf = band_frame(s0, -9.0 + (1.5 if i % 2 else -1.5), 16.2)
        spots.append(extrude(tail, -8.0, 4.0).transform(tf))
    return ring + (union(spots) ^ shell)


def build_cap_preview():
    """Rough stand-in for the purple velvet cap - for the pictures only, not a printed part."""
    zs = np.linspace(2.0, 168.0, 60)
    n = 180
    s = np.linspace(0, PLAN.L, n, endpoint=False)
    P, _, N = PLAN.at(s)
    V = np.zeros((len(zs), n, 3))
    for i, z in enumerate(zs):
        if z < 95:
            d = -WALL - 1.5 + 6.0 * max(0.0, (z - 45) / 50.0)
            k = 1.0
        else:
            d = -WALL + 4.5
            k = math.sqrt(max(0.0, 1.0 - ((z - 95) / 74.0) ** 2.2))
        V[i, :, 0] = (P[:, 0] + N[:, 0] * d) * k
        V[i, :, 1] = (P[:, 1] + N[:, 1] * d) * k
        V[i, :, 2] = z
    return mesh_from_grid(V, False)


# --------------------------------------------------------------------------
# Jewel test coupon
# --------------------------------------------------------------------------

def build_coupon():
    codes = list(STONES.keys())
    x = 4.0
    cut = []
    for code in codes:
        w, h = STONES[code][3]
        cut.append(extrude(stone_outline(code, pocket=True), 1.4, 5).translate((x + w / 2 + 0.5, 12.0, 0)))
        x += w + 4.5
    plate = Manifold.cube((x, 24.0, 3.0))
    return plate - union(cut)


# --------------------------------------------------------------------------
# Output
# --------------------------------------------------------------------------

def write_stl(path, man):
    mesh = man.to_mesh()
    v = np.asarray(mesh.vert_properties, dtype=np.float32)[:, :3]
    t = np.asarray(mesh.tri_verts, dtype=np.uint32)
    tri = v[t]
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    ln = np.linalg.norm(n, axis=1)
    n = n / np.where(ln == 0, 1, ln)[:, None]
    rec = np.zeros(len(t), dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    rec["n"], rec["v"] = n, tri
    with open(path, "wb") as fh:
        fh.write(b"St Edward's Crown replica kit".ljust(80, b" "))
        fh.write(struct.pack("<I", len(t)))
        fh.write(rec.tobytes())
    return len(t)


def to_bed(man):
    x0, y0, z0, x1, y1, z1 = man.bounding_box()
    return man.translate((-(x0 + x1) / 2, -(y0 + y1) / 2, -z0))


def check(name, man):
    st = str(man.status())
    comps = len(man.decompose())
    x0, y0, z0, x1, y1, z1 = man.bounding_box()
    size = (x1 - x0, y1 - y0, z1 - z0)
    ok = ("NoError" in st or "No error" in st) and comps == 1 and max(size) <= 250.0
    print(f"  {name:28s} {size[0]:6.1f} x {size[1]:6.1f} x {size[2]:6.1f} mm  "
          f"vol {man.volume() / 1000:6.1f} cm3  tris {man.num_tri():7d}  pieces {comps}  "
          f"{'OK' if ok else 'CHECK'}")
    return dict(name=name, size=[round(float(a), 1) for a in size],
                volume_cm3=round(man.volume() / 1000, 1), tris=man.num_tri(), pieces=comps, ok=ok)


def main():
    out_stl = os.path.join(HERE, "stl")
    out_prev = os.path.join(HERE, "preview", "assembly")
    os.makedirs(out_stl, exist_ok=True)
    os.makedirs(out_prev, exist_ok=True)

    print(f"band outer wall {2 * AX:.0f} x {2 * AY:.0f} mm, perimeter {PLAN.L:.1f} mm")
    coronet, pk_cor, plaques, n_beads = build_coronet()
    print(f"beads per row on the band: {n_beads}")

    arch_s, pk_as, curve_s = build_arch(False, plaques[4])
    back_plaque = plaques[8].transform(rot_z(-90.0))
    arch_l, pk_al, curve_l = build_arch(True, back_plaque)
    print(f"arch lengths: side {curve_s.L:.1f} mm, front/back {curve_l.L:.1f} mm")
    hub = build_hub()
    monde, pk_m, monde_top = build_monde()
    pin = build_pin()
    tch, pk_tc = build_top_cross_half()
    ermine = build_ermine()
    coupon = build_coupon()

    # ---- printable parts, in print orientation -------------------------------
    on_side = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0]], dtype=np.float64)   # Y -> -Z
    flip = np.array([[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 0]], dtype=np.float64)
    parts = [
        ("01_coronet_x1", to_bed(coronet)),
        ("02_arch_side_x2", to_bed(arch_s.transform(on_side))),
        ("03_arch_front_back_x2", to_bed(arch_l.transform(on_side))),
        ("04_arch_hub_x1", to_bed(hub.transform(flip))),
        ("05_monde_x1", to_bed(monde)),
        ("06_top_cross_half_x2", to_bed(tch)),
        ("07_pin_x1", to_bed(pin)),
        ("08_ermine_band_optional_x1", to_bed(ermine)),
        ("00_jewel_test_coupon", to_bed(coupon)),
    ]
    report = []
    print("printable parts (print orientation):")
    for name, man in parts:
        man = to_bed(man.simplify(0.01))
        report.append(check(name, man))
        write_stl(os.path.join(out_stl, name + ".stl"), man)

    # ---- assembled preview ---------------------------------------------------
    tc_base = monde_top
    asm = {
        "coronet": coronet,
        "arch_right": arch_s,
        "arch_left": arch_s.transform(rot_z(180)),
        "arch_back": arch_l.transform(rot_z(90)),
        "arch_front": arch_l.transform(rot_z(-90)),
        "hub": hub,
        "monde": monde,
        "pin": pin.translate((0, 0, HUB_Z - 4.4)),
        "top_cross_front": tch.transform(top_cross_tf(True, tc_base)),
        "top_cross_back": tch.transform(top_cross_tf(False, tc_base)),
        "ermine": ermine,
    }
    for name, man in asm.items():
        write_stl(os.path.join(out_prev, name + ".stl"), man.simplify(0.02))
    # exploded view (for the assembly drawing)
    out_exp = os.path.join(HERE, "preview", "exploded")
    os.makedirs(out_exp, exist_ok=True)
    shift = {"coronet": (0, 0, 0), "arch_right": (45, 0, 45), "arch_left": (-45, 0, 45),
             "arch_back": (0, 45, 45), "arch_front": (0, -45, 45), "hub": (0, 0, 75),
             "pin": (0, 0, 100), "monde": (0, 0, 120), "top_cross_front": (0, -18, 170),
             "top_cross_back": (0, 18, 170), "ermine": (0, 0, -45)}
    for name, man in asm.items():
        write_stl(os.path.join(out_exp, name + ".stl"), man.simplify(0.02).translate(shift[name]))

    write_stl(os.path.join(out_prev, "cap_preview.stl"), build_cap_preview())

    gems = {}

    def add_gems(pk, tf=None, copy=0):
        for col, g in pk.gems:
            if not isinstance(col, str):
                col = col[copy]
            gems.setdefault(col, []).append(g if tf is None else g.transform(tf))

    add_gems(pk_cor)
    add_gems(pk_as)                                     # wearer's left
    add_gems(pk_as, rot_z(180), 1)                      # wearer's right
    add_gems(pk_al, rot_z(90))                          # back
    add_gems(pk_al, rot_z(-90), 1)                      # front
    add_gems(pk_m)
    add_gems(pk_tc, top_cross_tf(True, tc_base))        # front face
    add_gems(pk_tc, top_cross_tf(False, tc_base), 1)    # back face
    for old in os.listdir(out_prev):
        if old.startswith("gems_") and old[5:-4] not in gems:
            os.remove(os.path.join(out_prev, old))
    for col, lst in gems.items():
        write_stl(os.path.join(out_prev, f"gems_{col}.stl"), union(lst))

    # interference check between assembled gold parts
    names = [n for n in asm if n not in ("ermine",)]
    print("assembly interference (mm3, should be ~0):")
    worst = 0.0
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            v = (asm[names[i]] ^ asm[names[j]]).volume()
            if v > 0.5:
                print(f"  {names[i]} / {names[j]}: {v:.1f}")
            worst = max(worst, v)
    print(f"  worst overlap {worst:.2f} mm3")
    thin = []
    for pk, man in ((pk_cor, coronet), (pk_as, arch_s), (pk_al, arch_l), (pk_m, monde), (pk_tc, tch)):
        thin += [(pk.part,) + t for t in pk.thin_walls(man)]
    print(f"jewel pockets with less than 0.4 mm of wall round them: {len(thin)}")
    for t in thin:
        print("  ", t)
    zs = [m.bounding_box() for n, m in asm.items() if n != "ermine"]
    frame_h = max(b[5] for b in zs) - min(b[2] for b in zs)
    eb = ermine.bounding_box()
    total_h = max(b[5] for b in zs) - eb[2]
    width = max(b[3] for b in zs) - min(b[0] for b in zs)
    depth = max(b[4] for b in zs) - min(b[1] for b in zs)
    print(f"gold frame: {width:.1f} wide x {depth:.1f} deep x {frame_h:.1f} tall;"
          f" with ermine band {total_h:.1f} tall; ermine band {eb[3] - eb[0]:.1f} x {eb[4] - eb[1]:.1f}")

    # ---- jewel schedule -------------------------------------------------------
    mult = {"coronet": 1, "arch_side": 2, "arch_front_back": 2, "monde": 1, "top_cross_half": 2}
    table = {}
    where = {}
    for j in JEWELS:
        cols = [j["colour"]] * mult[j["part"]] if isinstance(j["colour"], str) else j["colour"]
        assert len(cols) == mult[j["part"]]
        for col in cols:
            key = (j["code"], col)
            table[key] = table.get(key, 0) + 1
            where.setdefault(key, set()).add(j["where"])
    by_code = {}
    for (code, col), n in table.items():
        by_code.setdefault(code, {})[col] = n
    lines = ["| Stone | Pocket (mm) | Total | Suggested colours | Where |", "|---|---|---|---|---|"]
    total = 0
    order = list(STONES.keys())
    for code in order:
        if code not in by_code:
            continue
        cols = by_code[code]
        n = sum(cols.values())
        total += n
        places = sorted(set().union(*[where[(code, c)] for c in cols]))
        pw, ph = (v + 2 * POCKET_EXTRA for v in STONES[code][3])
        slot = f"{pw:.1f} round" if STONES[code][1] == "round" else f"{pw:.1f} x {ph:.1f}"
        lines.append(f"| {STONES[code][0]} | {slot} | {n} | "
                     + ", ".join(f"{v} {k}" for k, v in sorted(cols.items(), key=lambda kv: -kv[1]))
                     + " | " + "; ".join(places) + " |")
    lines.append(f"| **All stones** | | **{total}** | | |")
    with open(os.path.join(HERE, "jewel_schedule.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))

    with open(os.path.join(HERE, "preview", "report.json"), "w") as fh:
        json.dump(dict(parts=report, frame=dict(width=round(width, 1), depth=round(depth, 1),
                                                height=round(frame_h, 1),
                                                height_with_ermine=round(total_h, 1)),
                       band=dict(perimeter=round(PLAN.L, 1), beads_per_row=n_beads),
                       jewels={f"{k[0]}:{k[1]}": v for k, v in table.items()},
                       colours=COLOURS), fh, indent=1)
    return 0 if all(r["ok"] for r in report) and not thin else 1


if __name__ == "__main__":
    sys.exit(main())
