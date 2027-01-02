"""Drawing kit: a copy of prod_info/.svg_src/kit.py that needs no extra Python package. Letter widths of Inter are in widths.json
(made by widths.cjs). lint() reports text that leaves the canvas, runs over other text or crosses the edge of a box."""
import json
import math
import os

FF = "Inter, Aptos, 'Helvetica Neue', Helvetica, Arial, sans-serif"
W_ = "#FFFFFF"
GROUND, NAVY, BLUE, SKY, BT, BL = "#F6F9FD", "#1E3A5F", "#3A6FA8", "#8DB6DE", "#DFEBF8", "#F1F6FC"
RED, RED2, RT, RL = "#CF4B58", "#E79AA2", "#FBE3E5", "#FDF3F4"
TEAL, TEAL2, TT, TL = "#23808C", "#86C3CB", "#DAF0F2", "#F0F9FA"
AMB, AT = "#B9781A", "#FBEED5"
INK, BODY, MUT, LINE, GREY, GT = "#1B2E47", "#34475E", "#64768D", "#CFDDEC", "#9DADC0", "#E9EFF6"
TINT = {NAVY: BT, BLUE: BT, SKY: BL, RED: RT, TEAL: TT, AMB: AT, GREY: GT, MUT: GT}

_wd = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "widths.json")))


def tw(t, size, weight=400):
    w = 0
    for i, part in enumerate(str(t).split("**")):
        k = _wd["700" if i % 2 or weight >= 700 else "600" if weight >= 600 else "400"]
        w += sum(k.get(c, 600) for c in part)
    return w * size / 1000


def wrap(t, size, width, weight=400):
    out = []
    for chunk in str(t).split("\n"):
        cur = ""
        for w in chunk.split():
            n = (cur + " " + w).strip()
            if not cur or tw(n, size, weight) <= width:
                cur = n
            else:
                out.append(cur)
                cur = w
        out.append(cur)
    # carry an open ** over a line break
    res, open_ = [], False
    for ln in out:
        if open_:
            ln = "**" + ln
        open_ = ln.count("**") % 2 == 1
        res.append(ln + "**" if open_ else ln)
    return res


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# icons on a 48 x 48 grid: @F tinted + outlined, @N outlined, @S solid, @W white + outlined
I = {
    "key": '<circle cx="14" cy="24" r="9" @F/><circle cx="14" cy="24" r="2.6" @S/><path d="M23 24H44M36 24v8M42 24v6" @N/>',
    "lock": '<rect x="10" y="21" width="28" height="21" rx="4" @F/><path d="M16 21v-6a8 8 0 0 1 16 0v6" @N/><circle cx="24" cy="31" r="3" @S/>',
    "unlock": '<rect x="10" y="21" width="28" height="21" rx="4" @F/><path d="M16 21v-8a8 8 0 0 1 15-4" @N/><circle cx="24" cy="31" r="3" @S/>',
    "shield": '<path d="M24 4l17 6v13c0 11-8 18-17 21C15 41 7 34 7 23V10z" @F/><path d="M16 24l6 6 11-12" @N/>',
    "doc": '<path d="M11 4h18l9 9v31H11z" @F/><path d="M29 4v9h9M17 21h14M17 28h14M17 35h9" @N/>',
    "sign": '<path d="M9 4h18l9 9v31H9z" @F/><path d="M15 18h13M15 24h13M13 36c4-8 6 4 9-2s4 2 8 0" @N/><path d="M44 17L32 33l-1 4 4-1 12-16z" @W/>',
    "person": '<circle cx="24" cy="14" r="9" @F/><path d="M6 43c1-22 35-22 36 0z" @F/>',
    "people": '<circle cx="10" cy="17" r="5.5" @W/><path d="M1 38c0-14 18-14 18 0z" @W/><circle cx="38" cy="17" r="5.5" @W/><path d="M29 38c0-14 18-14 18 0z" @W/><circle cx="24" cy="14" r="7.5" @F/><path d="M10 42c0-19 28-19 28 0z" @F/>',
    "bank": '<path d="M4 17L24 5l20 12z" @F/><path d="M10 20v15M19 20v15M29 20v15M38 20v15" @N/><rect x="5" y="36" width="38" height="6" rx="1" @F/>',
    "gov": '<path d="M13 20a11 11 0 0 1 22 0z" @F/><path d="M24 9V2M24 3h7v3h-7M12 23v13M20 23v13M28 23v13M36 23v13" @N/><rect x="8" y="19" width="32" height="4" @F/><rect x="5" y="36" width="38" height="6" rx="1" @F/>',
    "coop": '<path d="M2 24l10-9 10 9v18H2z" @W/><path d="M26 24l10-9 10 9v18H26z" @W/><path d="M12 21L24 9l12 12v21H12z" @F/><rect x="20" y="30" width="8" height="12" @W/>',
    "house": '<path d="M10 20L24 7l14 13v22H10z" @F/><path d="M5 24L24 7l19 17" @N/><rect x="19" y="28" width="10" height="14" @W/>',
    "hospital": '<rect x="7" y="8" width="34" height="34" rx="2" @F/><path d="M24 14v14M17 21h14" @N/><rect x="19" y="33" width="10" height="9" @W/>',
    "cloud": '<path d="M13 38a10 10 0 0 1-1-20 13 13 0 0 1 25-1 10.500 10.500 0 0 1-1 21z" @F/>',
    "server": '<rect x="6" y="6" width="36" height="10" rx="2" @F/><rect x="6" y="19" width="36" height="10" rx="2" @F/><rect x="6" y="32" width="36" height="10" rx="2" @F/><path d="M12 11h12M12 24h12M12 37h12" @N/><circle cx="36" cy="11" r="1.800" @S/><circle cx="36" cy="24" r="1.800" @S/><circle cx="36" cy="37" r="1.800" @S/>',
    "disk": '<rect x="8" y="5" width="32" height="38" rx="4" @F/><circle cx="24" cy="20" r="10" @W/><circle cx="24" cy="20" r="2.500" @S/><path d="M14 37h12" @N/>',
    "db": '<path d="M7 11v26c0 8 34 8 34 0V11" @F/><ellipse cx="24" cy="11" rx="17" ry="6" @W/><path d="M7 20c0 8 34 8 34 0M7 29c0 8 34 8 34 0" @N/>',
    "phone": '<rect x="12" y="3" width="24" height="42" rx="5" @F/><path d="M20 39h8" @N/>',
    "laptop": '<rect x="8" y="8" width="32" height="23" rx="2" @F/><path d="M3 38h42l-5-7H8z" @W/>',
    "browser": '<rect x="4" y="7" width="40" height="34" rx="3" @F/><path d="M4 16h40" @N/><circle cx="9.500" cy="11.500" r="1.500" @S/><circle cx="14.500" cy="11.500" r="1.500" @S/><path d="M19 23l-5 5 5 5M29 23l5 5-5 5" @N/>',
    "store": '<path d="M8 15h32l3 28H5z" @F/><path d="M16 20v-7a8 8 0 0 1 16 0v7" @N/>',
    "chip": '<rect x="11" y="11" width="26" height="26" rx="3" @F/><rect x="18" y="18" width="12" height="12" rx="1" @W/><path d="M17 11V4M24 11V4M31 11V4M17 44v-7M24 44v-7M31 44v-7M11 17H4M11 24H4M11 31H4M44 17h-7M44 24h-7M44 31h-7" @N/>',
    "ai": '<path d="M22 5l5 13 13 5-13 5-5 13-5-13-13-5 13-5z" @F/><path d="M39 5v8M35 9h8M40 36v6M37 39h6" @N/>',
    "robot": '<rect x="8" y="15" width="32" height="24" rx="6" @F/><path d="M24 15V7M4 24v7M44 24v7M18 33h12" @N/><circle cx="24" cy="6" r="2.500" @S/><circle cx="17" cy="25" r="2.600" @S/><circle cx="31" cy="25" r="2.600" @S/>',
    "net": '<path d="M9 13L27 7l14 15-10 18-19-5zM9 13l22 27M27 7L12 35M41 22L12 35" @N/><circle cx="9" cy="13" r="4.500" @F/><circle cx="27" cy="7" r="4.500" @F/><circle cx="41" cy="22" r="4.500" @F/><circle cx="31" cy="40" r="4.500" @F/><circle cx="12" cy="35" r="4.500" @F/>',
    "globe": '<circle cx="24" cy="24" r="19" @F/><ellipse cx="24" cy="24" rx="8.500" ry="19" @N/><path d="M5 24h38M8 14h32M8 34h32" @N/>',
    "tower": '<path d="M14 44l10-28 10 28M18 33h12" @N/><circle cx="24" cy="13" r="3.500" @S/><path d="M15 21a12 12 0 0 1 0-16M33 21a12 12 0 0 0 0-16M9 25a19 19 0 0 1 0-24M39 25a19 19 0 0 0 0-24" @N/>',
    "sat": '<rect x="18" y="14" width="12" height="14" rx="2" @F/><path d="M3 16h12v10H3zM33 16h12v10H33z" @W/><path d="M24 28v5M15 36a11 11 0 0 0 18 0M10 40a19 19 0 0 0 28 0" @N/>',
    "gear": '<path d="M20 4h8l1 6 5 2 5-3 5 6-4 5 1 4 5 3-2 8-6 0-4 4 0 6-8 1-3-5h-4l-5 4-6-4 1-6-3-4-6-2 1-8 6-2 2-4-3-5 6-5 5 3 4-2z" @F/><circle cx="24" cy="25" r="7" @W/>',
    "clock": '<circle cx="24" cy="24" r="19" @F/><path d="M24 12v12l8 6" @N/>',
    "cal": '<rect x="6" y="9" width="36" height="33" rx="3" @F/><path d="M6 19h36M15 4v9M33 4v9M14 27h4M22 27h4M30 27h4M14 34h4M22 34h4" @N/>',
    "coin": '<circle cx="24" cy="24" r="19" @F/><path d="M31 18c-2-5-14-5-14 1 0 7 14 3 14 10 0 6-12 6-14 1M24 10v28" @N/>',
    "chart": '<path d="M5 5v38h39" @N/><rect x="11" y="28" width="7" height="15" @F/><rect x="22" y="19" width="7" height="24" @F/><rect x="33" y="10" width="7" height="33" @F/>',
    "vote": '<path d="M16 3h16v20H16z" @W/><path d="M20 11l3 3 5-6" @N/><path d="M5 23h38v20H5z" @F/><path d="M13 23h22" @N/>',
    "sun": '<circle cx="24" cy="24" r="9" @F/><path d="M24 4v6M24 38v6M4 24h6M38 24h6M10 10l4 4M34 34l4 4M10 38l4-4M34 14l4-4" @N/>',
    "find": '<circle cx="20" cy="20" r="14" @F/><path d="M30 30l14 14" @N/>',
    "ledger": '<rect x="2" y="15" width="13" height="18" rx="2" @F/><rect x="18" y="15" width="13" height="18" rx="2" @F/><rect x="34" y="15" width="13" height="18" rx="2" @F/><path d="M15 24h3M31 24h3M6 21h5M6 26h5M22 21h5M22 26h5M38 21h5M38 26h5" @N/>',
    "tree": '<path d="M24 45V25M24 36l8-6M24 32l-7-5" @N/><path d="M24 3c10 0 13 7 12 11 7 3 6 15-4 15H16C6 29 5 17 12 14 11 10 14 3 24 3z" @F/><path d="M24 40V22M24 30l6-5M24 27l-5-4" @N/>',
    "battery": '<rect x="4" y="13" width="36" height="22" rx="4" @F/><path d="M44 20v8M12 19v10M19 19v10M26 19v10" @N/>',
    "wrench": '<path d="M42 11l-7 7-6-1-1-6 7-7c-7-3-15 3-13 12L6 32c-5 6 4 15 10 10l16-16c9 2 14-7 10-15z" @F/>',
    "eye": '<path d="M2 24c10-18 34-18 44 0-10 18-34 18-44 0z" @F/><circle cx="24" cy="24" r="7" @W/><circle cx="24" cy="24" r="2.500" @S/>',
    "warn": '<path d="M24 5l21 37H3z" @F/><path d="M24 18v11" @N/><circle cx="24" cy="35.500" r="2" @S/>',
    "x": '<circle cx="24" cy="24" r="19" @F/><path d="M16 16l16 16M32 16L16 32" @N/>',
    "ok": '<circle cx="24" cy="24" r="19" @F/><path d="M14 25l7 7 13-15" @N/>',
    "loop": '<path d="M41 24a17 17 0 0 1-31 9M7 24a17 17 0 0 1 31-9" @N/><path d="M39 5v11H28M9 43V32h11" @N/>',
    "hands": '<circle cx="17" cy="24" r="13" @F/><circle cx="31" cy="24" r="13" @N/>',
    "mail": '<rect x="4" y="10" width="40" height="29" rx="3" @F/><path d="M5 12l19 15 19-15" @N/>',
    "chat": '<path d="M5 7h38v27H21l-9 9v-9H5z" @F/><path d="M13 17h22M13 24h14" @N/>',
    "term": '<rect x="4" y="8" width="40" height="32" rx="3" @F/><path d="M11 18l7 6-7 6M22 31h12" @N/>',
    "hour": '<path d="M11 5h26M11 43h26" @N/><path d="M14 5c0 12 8 13 8 19s-8 7-8 19h20c0-12-8-13-8-19s8-7 8-19z" @F/><path d="M19 38l5-6 5 6z" @S/>',
    "scale": '<path d="M24 6v35M14 42h20M8 13h32" @N/><path d="M2 28l6-15 6 15c-2 5-10 5-12 0zM34 28l6-15 6 15c-2 5-10 5-12 0z" @F/>',
    "atom": '<ellipse cx="24" cy="24" rx="20" ry="8" @F/><ellipse cx="24" cy="24" rx="20" ry="8" transform="rotate(60 24 24)" @N/><ellipse cx="24" cy="24" rx="20" ry="8" transform="rotate(120 24 24)" @N/><circle cx="24" cy="24" r="3" @S/>',
    "card": '<rect x="4" y="11" width="40" height="27" rx="4" @F/><path d="M4 19h40M10 30h10" @N/>',
    "plug": '<path d="M14 18h20v8a10 10 0 0 1-20 0z" @F/><path d="M19 18V7M29 18V7M24 36v9" @N/>',
    "box": '<path d="M24 4l19 10v20L24 44 5 34V14z" @F/><path d="M5 14l19 10 19-10M24 24v20" @N/>',
    "code": '<rect x="4" y="7" width="40" height="34" rx="3" @F/><path d="M17 17l-7 7 7 7M31 17l7 7-7 7M27 14l-6 20" @N/>',
    "drop": '<path d="M24 4c8 11 14 18 14 26a14 14 0 0 1-28 0c0-8 6-15 14-26z" @F/>',
    "bolt": '<path d="M28 3L9 27h13l-3 18 20-26H26z" @F/>',
    "mic": '<rect x="17" y="4" width="14" height="24" rx="7" @F/><path d="M10 23a14 14 0 0 0 28 0M24 37v7M17 44h14" @N/>',
    "flag": '<path d="M10 45V4" @N/><path d="M10 6h28l-7 9 7 9H10z" @F/>',
    "stop": '<path d="M15 4h18l11 11v18L33 44H15L4 33V15z" @F/><path d="M14 24h20" @N/>',
    "layers": '<path d="M24 5l20 10-20 10L4 15z" @F/><path d="M4 24l20 10 20-10M4 33l20 10 20-10" @N/>',
    "sim": '<path d="M12 4h17l8 8v32H12z" @F/><rect x="18" y="23" width="13" height="14" rx="2" @W/>',
}


class SVG:
    def __init__(s, h, w=1600, bg=GROUND):
        s.w, s.h, s.o, s.T, s.B, s.warn = w, h, [], [], [], []
        s.bg = bg

    def add(s, x):
        s.o.append(x)

    # ---------------------------------------------------------------- shapes
    def r(s, x, y, w, h, fill=W_, rx=0, st=None, sw=2.5, dash=None, op=None, box=True):
        a = f' stroke="{st}" stroke-width="{sw}"' if st else ""
        a += f' stroke-dasharray="{dash}"' if dash else ""
        a += f' opacity="{op}"' if op is not None else ""
        s.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{a}/>')
        if box and w > 50 and h > 30:
            s.B.append((x, y, x + w, y + h))

    def card(s, x, y, w, h, fill=W_, st=LINE, rx=20, sw=2.5):
        s.r(x + 1, y + 6, w - 2, h, "#DDE7F2", rx, box=False)
        s.r(x, y, w, h, fill, rx, st, sw)

    def c(s, x, y, r, fill=W_, st=None, sw=3, dash=None, op=None):
        a = f' stroke="{st}" stroke-width="{sw}"' if st else ""
        a += f' stroke-dasharray="{dash}"' if dash else ""
        a += f' opacity="{op}"' if op is not None else ""
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}"{a}/>')

    def path(s, d, st=None, sw=3.5, fill="none", dash=None, op=None, cap="round"):
        a = f' stroke="{st}" stroke-width="{sw}" stroke-linecap="{cap}" stroke-linejoin="round"' if st else ""
        a += f' stroke-dasharray="{dash}"' if dash else ""
        a += f' opacity="{op}"' if op is not None else ""
        s.add(f'<path d="{d}" fill="{fill}"{a}/>')

    def l(s, x1, y1, x2, y2, st=GREY, sw=3, dash=None, op=None):
        s.path(f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}", st, sw, dash=dash, op=op)

    def poly(s, pts, fill, st=None, sw=2.5, op=None):
        s.path("M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + "Z", st, sw, fill, op=op)

    def head(s, x, y, ang, col, k=11):
        p = [(x + k * 1.5 * math.cos(ang), y + k * 1.5 * math.sin(ang))]
        for d in (2.35, -2.35):
            p.append((x + k * 1.1 * math.cos(ang + d), y + k * 1.1 * math.sin(ang + d)))
        s.poly(p, col)

    def arr(s, x1, y1, x2, y2, col=BLUE, sw=4.5, dash=None, k=11):
        a = math.atan2(y2 - y1, x2 - x1)
        ex, ey = x2 - 1.5 * k * math.cos(a), y2 - 1.5 * k * math.sin(a)
        s.l(x1, y1, ex, ey, col, sw, dash)
        s.head(ex, ey, a, col, k)

    def curve(s, x1, y1, cx, cy, x2, y2, col=BLUE, sw=4.5, dash=None, k=11):
        a = math.atan2(y2 - cy, x2 - cx)
        ex, ey = x2 - 1.5 * k * math.cos(a), y2 - 1.5 * k * math.sin(a)
        s.path(f"M{x1:.1f} {y1:.1f}Q{cx:.1f} {cy:.1f} {ex:.1f} {ey:.1f}", col, sw, dash=dash)
        s.head(ex, ey, a, col, k)

    def arc(s, cx, cy, r, a0, a1, col=BLUE, sw=4.5, arrow=False, k=11, dash=None, cap="round"):
        """Arc from a0 to a1 in degrees, clockwise from 3 o'clock."""
        p = lambda a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
        e = a1 - math.degrees(1.4 * k / r) if arrow else a1
        (x1, y1), (x2, y2) = p(a0), p(e)
        s.path(f"M{x1:.1f} {y1:.1f}A{r} {r} 0 {int(e - a0 > 180)} 1 {x2:.1f} {y2:.1f}", col, sw, dash=dash, cap=cap)
        if arrow:
            s.head(x2, y2, math.radians(e + 90), col, k)

    def ic(s, kind, cx, cy, r=36, col=BLUE, tint=None, sw=3.4):
        k = r / 24
        t = tint or TINT.get(col, BT)
        st = f'stroke="{col}" stroke-width="{sw / k:.2f}" stroke-linecap="round" stroke-linejoin="round"'
        b = I[kind].replace("@F", f'fill="{t}" {st}').replace("@N", f'fill="none" {st}')
        b = b.replace("@S", f'fill="{col}"').replace("@W", f'fill="{W_}" {st}')
        s.add(f'<g transform="translate({cx - r:.1f} {cy - r:.1f}) scale({k:.3f})">{b}</g>')

    def med(s, kind, cx, cy, r=46, col=BLUE, fill=None):
        """Icon inside a round medallion."""
        s.c(cx, cy, r, fill or TINT.get(col, BT))
        s.ic(kind, cx, cy, r * 0.56, col, W_)

    def num(s, n, cx, cy, r=24, col=NAVY):
        s.c(cx, cy, r, col)
        s.t(cx, cy + r * 0.36, n, r * 1.05, W_, 700, "m", chk=False)

    # ------------------------------------------------------------------ text
    def t(s, x, y, t, size=26, col=INK, wt=400, a="s", mw=None, chk=True, ls=0):
        w = tw(t, size, wt) + ls * len(str(t))
        if mw and w > mw + 1:
            s.warn.append(f"too wide ({w:.0f}>{mw}): {t}")
        x0 = x - (w / 2 if a == "m" else w if a == "e" else 0)
        if chk:
            s.T.append((x0, y - size * 0.76, x0 + w, y + size * 0.2, t))
        at = {"m": ' text-anchor="middle"', "e": ' text-anchor="end"'}.get(a, "")
        at += f' letter-spacing="{ls}"' if ls else ""
        # The width is fixed, so that the text also fits with another font when the reader has no Inter.
        at += f' textLength="{w:.1f}" lengthAdjust="spacingAndGlyphs"' if len(str(t)) > 2 else ""
        body = "".join(f'<tspan font-weight="700">{esc(p)}</tspan>' if i % 2 else esc(p) for i, p in enumerate(str(t).split("**")))
        s.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size:.4g}" font-weight="{wt}" fill="{col}"{at}>{body}</text>')

    def p(s, x, y, t, size=25, width=300, col=BODY, wt=400, a="s", lh=1.34):
        """Wrapped text; returns the baseline for the next line."""
        for ln in wrap(t, size, width, wt):
            s.t(x, y, ln, size, col, wt, a, width)
            y += size * lh
        return y

    def cap(s, x, y, t, col=MUT, a="s", size=22):
        s.t(x, y, t.upper(), size, col, 700, a, ls=1.3)

    def pill(s, cx, cy, t, col=BLUE, size=24, solid=False, pad=20, w=None):
        w = w or tw(t, size, 700) + 2 * pad
        h = size * 1.8
        s.r(cx - w / 2, cy - h / 2, w, h, col if solid else TINT.get(col, BT), h / 2)
        s.t(cx, cy + size * 0.36, t, size, W_ if solid else col, 700, "m", w - 12)

    def foot(s, t, col=NAVY, size=28, h=74):
        y = s.h - h - 26
        for b in s.B:
            if b[3] > y - 12:
                s.warn.append(f"box runs into footer: {b}")
        s.r(40, y, s.w - 80, h, col, 14)
        s.t(s.w / 2, y + h / 2 + size * 0.36, t, size, W_, 400, "m", s.w - 130)

    # -------------------------------------------------------- larger drawings
    def phone(s, x, y, w, h, col=NAVY, screen=W_):
        s.r(x, y, w, h, col, w * 0.14)
        m = w * 0.05
        s.r(x + m, y + m, w - 2 * m, h - 2 * m, screen, w * 0.1)
        s.r(x + w * 0.38, y + m * 1.7, w * 0.24, m * 0.9, col, m * 0.45, box=False)

    def pod(s, x, y, w, h, n=6, col=NAVY):
        """Immersion pod: an open tank with cells standing in liquid."""
        s.r(x + w * 0.05, y + h, w * 0.12, h * 0.07, col, 3, box=False)
        s.r(x + w * 0.83, y + h, w * 0.12, h * 0.07, col, 3, box=False)
        s.r(x, y, w, h, W_, h * 0.09, col, 4)
        q = (w - 4) / 8
        lv = y + h * 0.27
        s.path(f"M{x + 2:.1f} {lv:.1f}" + "".join(f"q{q / 2:.1f} {-h * 0.06 if i % 2 else h * 0.06:.1f} {q:.1f} 0" for i in range(8))[:-0 or None]
               + f"V{y + h - h * 0.09:.1f}q0 {h * 0.075:.1f} {-h * 0.08:.1f} {h * 0.075:.1f}H{x + h * 0.09:.1f}q{-h * 0.08:.1f} 0 {-h * 0.08:.1f} {-h * 0.075:.1f}z", None, 0, "#CFE3F6")
        g = w * 0.88 / n
        for i in range(n):
            cx = x + w * 0.06 + i * g + g * 0.14
            s.r(cx, y + h * 0.15, g * 0.72, h * 0.72, W_, 4, BLUE, 2.5, box=False)
            for j in range(4):
                s.l(cx + g * 0.2, y + h * (0.3 + j * 0.13), cx + g * 0.52, y + h * (0.3 + j * 0.13), SKY, 3)
            s.c(cx + g * 0.36, y + h * 0.215, min(4, g * 0.1), TEAL)

    def container(s, x, y, w, h, col=NAVY, n=8, door=True):
        s.r(x, y, w, h, BT, 5, col, 4)
        dw = w * 0.2 if door else 0
        g = (w - dw - 16) / n
        for i in range(n):
            s.r(x + 10 + i * g, y + h * 0.13, g * 0.62, h * 0.74, W_, 2, SKY, 2, box=False)
        if door:
            s.r(x + w - dw, y + h * 0.1, dw * 0.42, h * 0.8, W_, 2, col, 3, box=False)
            s.r(x + w - dw * 0.52, y + h * 0.1, dw * 0.42, h * 0.8, W_, 2, col, 3, box=False)
        for fx in (0.03, 0.9):
            s.r(x + w * fx, y + h, w * 0.07, h * 0.07, col, 1, box=False)

    # ------------------------------------------------------------------ save
    def lint(s):
        w = list(s.warn)
        for i, (x0, y0, x1, y1, t) in enumerate(s.T):
            if x0 < 14 or x1 > s.w - 14 or y0 < 8 or y1 > s.h - 8:
                w.append(f"off canvas: {t}")
            for X0, Y0, X1, Y1, u in s.T[i + 1:]:
                if min(x1, X1) - max(x0, X0) > 2 and min(y1, Y1) - max(y0, Y0) > 0:
                    w.append(f"overlap: {t} / {u}")
            for X0, Y0, X1, Y1 in s.B:
                if min(x1, X1) - max(x0, X0) > 3 and min(y1, Y1) - max(y0, Y0) > 4:
                    if x0 < X0 - 1 or x1 > X1 + 1 or y0 < Y0 - 2 or y1 > Y1 + 2:
                        w.append(f"crosses box edge: {t}")
                        break
        return w

    def save(s, p):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}" font-family="{FF}" text-rendering="geometricPrecision">'
                f'<rect width="{s.w}" height="{s.h}" rx="18" fill="{s.bg}"/>')
        with open(p, "w") as f:
            f.write("\n".join([head] + s.o + ["</svg>"]) + "\n")
