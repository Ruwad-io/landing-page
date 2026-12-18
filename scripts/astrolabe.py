"""Astrolabe drawings for the Ruwad site, computed for latitude 48.85 N.

Stereographic projection from the south pole onto the equator plane:
the equator has radius RE, a point of declination d lies at RE*tan((90-d)/2).
"""
import math

PHI = 48.85          # latitude of the plate
EPS = 23.44          # obliquity of the ecliptic

# A few bright stars whose names come from Arabic: (name, RA hours, Dec degrees)
STARS = [
    ("Algol", 3.14, 40.96), ("Aldebaran", 4.60, 16.51), ("Rigel", 5.24, -8.20),
    ("Betelgeuse", 5.92, 7.41), ("Alphard", 9.46, -8.66), ("Dubhe", 11.06, 61.75),
    ("Denebola", 11.82, 14.57), ("Alkaid", 13.79, 49.31), ("Vega", 18.62, 38.78),
    ("Altair", 19.85, 8.87), ("Deneb", 20.69, 45.28),
]


def f(x):
    return f"{x:.1f}"


def rad(re, dec):
    return re * math.tan(math.radians((90 - dec) / 2))


def astrolabe(cx, cy, re, rot=0.0, op=1.0, labels=False, animate=True, uid="a"):
    """Return the inner SVG markup (a <g>) of an astrolabe centred on (cx, cy)."""
    rcap = rad(re, -EPS)
    rcan = rad(re, EPS)
    rlimb = rcap * 1.075
    anim = (lambda d=None: ' pathLength="1" class="rl"' + (f' style="--d:{d}"' if d else '')) if animate else (lambda d=None: '')
    o = lambda a: f"{a * op:.3f}".rstrip("0").rstrip(".")
    out = [f'<g fill="none" stroke="#D5A43A" stroke-linecap="round">']
    # almucantars, altitude 0..80
    alm = []
    for i, a in enumerate(range(0, 90, 10)):
        y1 = cy - rad(re, a + PHI - 90)
        y2 = cy + rad(re, 90 - PHI + a)
        alm.append(((y1 + y2) / 2, (y2 - y1) / 2))
    hy, hr = alm[0]
    zen = cy - rad(re, PHI)
    nad = cy + rad(re, -PHI)
    by = (zen + nad) / 2
    hd = (nad - zen) / 2
    out.append(f'<defs><clipPath id="hz{uid}"><circle cx="{f(cx)}" cy="{f(hy)}" r="{f(hr)}"/></clipPath>'
               f'<clipPath id="cp{uid}"><circle cx="{f(cx)}" cy="{f(cy)}" r="{f(rcap)}"/></clipPath></defs>')
    out.append(f'<g clip-path="url(#cp{uid})">')
    for i, (yc, r) in enumerate(alm):
        w, a = ("1.3", o(.62)) if i == 0 else ("0.7", o(.32))
        out.append(f'<circle cx="{f(cx)}" cy="{f(yc)}" r="{f(r)}" stroke-width="{w}" opacity="{a}"{anim(f"{0.25 + 0.07 * i:.2f}s")}/>')
    out.append(f'<g clip-path="url(#hz{uid})">')
    for az in (30, 60):
        dx = hd / math.tan(math.radians(az))
        r = math.hypot(dx, hd)
        for s in (-1, 1):
            out.append(f'<circle cx="{f(cx + s * dx)}" cy="{f(by)}" r="{f(r)}" stroke-width="0.6" opacity="{o(.24)}"{anim(".9s")}/>')
    out.append(f'<line x1="{f(cx)}" y1="{f(zen)}" x2="{f(cx)}" y2="{f(nad)}" stroke-width=".6" opacity="{o(.24)}"{anim(".9s")}/>')
    out.append('</g>')
    out.append(f'<line x1="{f(cx)}" y1="{f(cy - rcap)}" x2="{f(cx)}" y2="{f(cy + rcap)}" stroke-width=".7" opacity="{o(.34)}"{anim()}/>')
    out.append(f'<line x1="{f(cx - rcap)}" y1="{f(cy)}" x2="{f(cx + rcap)}" y2="{f(cy)}" stroke-width=".7" opacity="{o(.34)}"{anim()}/>')
    out.append('</g>')
    for r, w, a in ((rcan, "0.8", .40), (re, "0.9", .46), (rcap, "1.2", .60), (rlimb, "1.0", .50)):
        out.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" stroke-width="{w}" opacity="{o(a)}"{anim()}/>')
    # limb scale: 180 ticks, every 2 degrees
    d = []
    for i in range(180):
        t = math.radians(i * 2)
        ln = (rlimb - rcap) if i % 15 == 0 else rlimb * (0.0383 if i % 5 == 0 else 0.0196)
        sx, sy = math.sin(t), -math.cos(t)
        d.append(f"M{f(cx + rlimb * sx)} {f(cy + rlimb * sy)}L{f(cx + (rlimb - ln) * sx)} {f(cy + (rlimb - ln) * sy)}")
    out.append(f'<path d="{"".join(d)}" stroke-width=".7" opacity="{o(.42)}"/>')
    if rot is not None:
        out.append(rete(cx, cy, re, rcan, rcap, rot, o, anim, labels))
    out.append('</g>')
    return "".join(out)


def rete(cx, cy, re, rcan, rcap, rot, o, anim, labels):
    er = (rcan + rcap) / 2
    off = (rcap - rcan) / 2
    t = math.radians(rot)
    ex, ey = cx + off * math.sin(t), cy - off * math.cos(t)
    out = [f'<g class="rete" style="transform-origin:{f(cx)}px {f(cy)}px">',
           f'<circle cx="{f(ex)}" cy="{f(ey)}" r="{f(er)}" stroke-width="1.1" opacity="{o(.75)}"{anim()}/>',
           f'<circle cx="{f(ex)}" cy="{f(ey)}" r="{f(er - 13)}" stroke-width="0.7" opacity="{o(.5)}"{anim()}/>']
    d = []
    for i in range(36):
        a = math.radians(i * 10)
        ln = 13 if i % 3 == 0 else 6
        sx, sy = math.sin(a), -math.cos(a)
        d.append(f"M{f(ex + er * sx)} {f(ey + er * sy)}L{f(ex + (er - ln) * sx)} {f(ey + (er - ln) * sy)}")
    out.append(f'<path d="{"".join(d)}" stroke-width=".8" opacity="{o(.6)}"/>')
    for name, ra, dec in STARS:
        a = math.radians(ra * 15 + rot + 180)
        r = rad(re, dec)
        x, y = cx + r * math.sin(a), cy - r * math.cos(a)
        if labels:
            # a small flame-shaped pointer, as on a real rete
            ux, uy = (cx - x), (cy - y)
            n = math.hypot(ux, uy) or 1
            ux, uy = ux / n, uy / n
            px, py = -uy, ux
            bx, by = x + ux * 17, y + uy * 17
            out.append(f'<path d="M{f(x)} {f(y)}L{f(bx + px * 2.6)} {f(by + py * 2.6)}Q{f(x + ux * 21)} {f(y + uy * 21)} {f(bx - px * 2.6)} {f(by - py * 2.6)}Z" fill="#D5A43A" opacity="{o(.85)}" stroke="none"/>')
            right = x >= cx - 40
            anchor = "start" if right else "end"
            lx = x + (8 if right else -8)
            out.append(f'<text x="{f(lx)}" y="{f(y - 7)}" text-anchor="{anchor}" class="star">{name}</text>')
        out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="2.1" fill="#F3F4F1" opacity="{o(.95)}" stroke="none"/>')
    out.append('</g>')
    return "".join(out)
