#!/usr/bin/env python3
"""Eerie, smile-centred animated SVG assets for the profile README.

Palette: near-black, deep crimson, bone white. Motion is slow and smooth:
a hand-painted smile that draws itself, blinks, drifts and widens, plus fog,
dust and an occasional light flicker.
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

C = dict(
    BG="#07060a", BG2="#110b0f", PANEL="#0d0a0c", LINE="#2a1519",
    RED="#c1121f", RED2="#e63946", DEEP="#5c0a12", BONE="#e9e2d3", MUTED="#8d8187", DIM="#5a4e53",
    SERIF="Georgia,'Times New Roman',Times,serif",
    MONO="'Courier New',Courier,'Liberation Mono',monospace",
    SANS="-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif",
)


def tpl(s, **kw):
    for k, v in {**C, **kw}.items():
        s = s.replace(f"%{k}%", str(v))
    return s


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def save(name, svg):
    (OUT / name).write_text(tpl(svg).strip() + "\n", encoding="utf-8")
    print("wrote", name)


SMOOTH = 'calcMode="spline" keyTimes="0;.5;1" keySplines=".45 0 .55 1;.45 0 .55 1"'


import os
PREVIEW = os.environ.get("PREVIEW") == "1"  # bake final drip positions in for static renders


def ring_pts(r, seed, turns=1.06, n=90):
    """A hand-painted circle: low-frequency wobble, ends overlapping like a real brush loop."""
    rnd = random.Random(seed)
    p1, p2 = rnd.uniform(0, 6), rnd.uniform(0, 6)
    pts = []
    for i in range(n + 1):
        t = i / n
        a = -math.pi / 2 + t * turns * 2 * math.pi
        rr = r + 3.2 * math.sin(3 * a + p1) + 1.6 * math.sin(7 * a + p2) + t * 4.5 + rnd.uniform(-.4, .4)
        pts.append((rr * math.cos(a), rr * math.sin(a)))
    return pts


def ring(r, seed, turns=1.06, n=90):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in ring_pts(r, seed, turns, n))


def bez_y(p0, p1, p2, p3, x):
    """y of a cubic bezier at the given x (nearest sample)."""
    best = (1e9, 0)
    for i in range(0, 1001):
        t = i / 1000
        u = 1 - t
        bx = u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0]
        by = u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1]
        if abs(bx - x) < best[0]:
            best = (abs(bx - x), by)
    return best[1]


def drip(x, y0, length, s, w=5.0, dur=20, color="%RED%"):
    """A slow paint run: stem creeps down, bead swells at the tip, wet highlight on the bead."""
    e = s + .16
    L2 = length * 1.18
    kt = f"0;{s:.3f};{e:.3f};.92;1"
    sp = 'calcMode="spline" keySplines="0 0 1 1;.35 0 .65 1;0 0 1 1;0 0 1 1"'
    fin = y0 + L2 if PREVIEW else y0
    mv = "" if PREVIEW else (f'<animateTransform attributeName="transform" type="translate" dur="{dur}s" repeatCount="indefinite" '
                             f'values="0 0;0 0;0 {length:.1f};0 {L2:.1f};0 {L2:.1f}" keyTimes="{kt}" {sp}/>')
    grow = "" if PREVIEW else (f'<animate attributeName="y2" dur="{dur}s" repeatCount="indefinite" '
                               f'values="{y0:.1f};{y0:.1f};{y0 + length:.1f};{y0 + L2:.1f};{y0 + L2:.1f}" keyTimes="{kt}" {sp}/>')
    op = "" if PREVIEW else (f'<animate attributeName="opacity" dur="{dur}s" repeatCount="indefinite" values="0;0;1;1;0" '
                             f'keyTimes="0;{s:.3f};{s + .02:.3f};.93;1"/>')
    return (f'<g opacity="{1 if PREVIEW else 0}">{op}'
            f'<line x1="{x:.1f}" y1="{y0 - 3:.1f}" x2="{x:.1f}" y2="{fin:.1f}" stroke="{color}" stroke-width="{w}" stroke-linecap="round">{grow}</line>'
            f'<g transform="translate(0 {(L2 if PREVIEW else 0):.1f})">{mv}'
            f'<ellipse cx="{x:.1f}" cy="{y0:.1f}" rx="{w * 1.08:.1f}" ry="{w * 1.3:.1f}" fill="{color}"/>'
            f'<ellipse cx="{x - w * .35:.1f}" cy="{y0 - w * .3:.1f}" rx="{w * .26:.1f}" ry="{w * .42:.1f}" fill="#ff9a9a" opacity=".5"/></g></g>')


# ───────────────────────── HERO ─────────────────────────
HERO = """
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="460" viewBox="0 0 900 460" role="img" aria-label="Aviral Mishra. A hand-painted red smile watches from the dark.">
<defs>
  <radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="%RED%" stop-opacity=".30"/><stop offset=".55" stop-color="%RED%" stop-opacity=".08"/><stop offset="1" stop-color="%RED%" stop-opacity="0"/></radialGradient>
  <radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".9"/></radialGradient>
  <linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%BG%"/><stop offset="1" stop-color="%BG2%"/></linearGradient>
  <filter id="fog" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="26"/></filter>
  <filter id="soft"><feGaussianBlur stdDeviation="1.1"/></filter>
  <clipPath id="frame"><rect width="900" height="460" rx="16"/></clipPath>
</defs>
<style>
.rec{animation:rec 1.8s ease-in-out infinite}
@keyframes rec{0%,100%{opacity:1}50%{opacity:.15}}
.dust{opacity:0;animation:rise 14s linear infinite}
@keyframes rise{0%{opacity:0;transform:translateY(0)}15%{opacity:.55}85%{opacity:.25}100%{opacity:0;transform:translateY(-90px)}}
.eyeL,.eyeR{transform-box:fill-box;transform-origin:center}
.eyeL{animation:blink 7.3s ease-in-out infinite}
.eyeR{animation:blink 9.1s ease-in-out infinite;animation-delay:-2.4s}
@keyframes blink{0%,91%,100%{transform:scaleY(1)}94.5%{transform:scaleY(.05)}}
.scan{animation:scan 9s linear infinite}
@keyframes scan{0%{transform:translateY(-10px);opacity:0}8%{opacity:.07}92%{opacity:.07}100%{transform:translateY(470px);opacity:0}}
</style>

<g clip-path="url(#frame)">
<rect width="900" height="460" fill="url(#floor)"/>

<!-- fog -->
<g filter="url(#fog)" fill="%BONE%">
  <ellipse cx="240" cy="360" rx="260" ry="46" opacity=".07"><animateTransform attributeName="transform" type="translate" values="-90 0;110 -10;-90 0" dur="38s" repeatCount="indefinite" __SM__/></ellipse>
  <ellipse cx="640" cy="400" rx="300" ry="50" opacity=".06"><animateTransform attributeName="transform" type="translate" values="100 0;-120 8;100 0" dur="46s" repeatCount="indefinite" __SM__/></ellipse>
  <ellipse cx="520" cy="120" rx="220" ry="36" opacity=".045"><animateTransform attributeName="transform" type="translate" values="-60 0;80 6;-60 0" dur="52s" repeatCount="indefinite" __SM__/></ellipse>
</g>

<!-- breathing red light behind the smile -->
<circle cx="668" cy="232" r="240" fill="url(#glow)"><animate attributeName="opacity" values=".65;1;.65" dur="6s" repeatCount="indefinite" __SM__/></circle>

<!-- ghost of the smile, drifting out of register -->
<g transform="translate(668 232)" opacity=".1">
  <g>
    <animateTransform attributeName="transform" type="rotate" values="-2.5;2.5;-2.5" dur="16s" repeatCount="indefinite" __SM__/>
    <animateTransform attributeName="transform" additive="sum" type="translate" calcMode="discrete" values="0 0;0 0;14 -5;-9 4;0 0;0 0" keyTimes="0;.86;.875;.89;.905;1" dur="11s" repeatCount="indefinite"/>
    <g transform="scale(1.3)" filter="url(#soft)">
      <path d="__RING_G__" fill="none" stroke="%RED2%" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
      <ellipse cx="-40" cy="-28" rx="10" ry="17" fill="%RED2%"/><ellipse cx="42" cy="-30" rx="10" ry="17" fill="%RED2%"/>
      <path d="M-66 10 C-50 70 50 74 68 8" fill="none" stroke="%RED2%" stroke-width="7" stroke-linecap="round"/>
    </g>
  </g>
</g>

<!-- the smile -->
<g transform="translate(668 232)">
  <g>
    <animateTransform attributeName="transform" type="scale" values="1;1.018;1" dur="8s" repeatCount="indefinite" __SM__/>
    __FACE__
    __DRIPS__
    <g><animateTransform attributeName="transform" type="translate" values="0 0;5 1.5;-4 -1;0 0" dur="15s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.33;.66;1" keySplines=".45 0 .55 1;.45 0 .55 1;.45 0 .55 1"/>
      <g opacity="1"><animate attributeName="opacity" dur="20s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;.15;.19;.93;1"/>
        <g class="eyeL"><ellipse cx="-40" cy="-28" rx="10.5" ry="17.5" fill="%RED%"/></g>
        <g class="eyeR"><ellipse cx="42" cy="-31" rx="10" ry="17" fill="%RED%"/></g>
      </g>
    </g>
  </g>
</g>

<!-- dust -->
__DUST__

<!-- left column -->
<g>
  <circle class="rec" cx="60" cy="58" r="4.5" fill="%RED2%"/>
  <text x="74" y="62" style="font:700 11px %MONO%;letter-spacing:3px;fill:%MUTED%">REC  FILE 001 / UNDER OBSERVATION</text>
</g>
<text x="58" y="150" style="font:700 64px %SERIF%;fill:%RED%;opacity:.4">Aviral Mishra
  <animateTransform attributeName="transform" type="translate" values="2 2;-1 3;3 1;2 2" dur="9s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.33;.66;1" keySplines=".45 0 .55 1;.45 0 .55 1;.45 0 .55 1"/></text>
<text x="56" y="148" style="font:700 64px %SERIF%;fill:%BONE%">Aviral Mishra</text>
<text x="58" y="184" style="font:400 12px %MONO%;letter-spacing:3.5px;fill:%MUTED%">COMPETITIVE PROGRAMMER</text>
<text x="58" y="204" style="font:400 12px %MONO%;letter-spacing:3.5px;fill:%MUTED%">FULL-STACK DEVELOPER</text>
<rect x="58" y="224" width="0" height="2" fill="%RED%"><animate attributeName="width" values="0;230;230;0" keyTimes="0;.08;.92;1" dur="20s" repeatCount="indefinite"/></rect>

<!-- whispers -->
__WHISPERS__

<!-- tags -->
__TAGS__

<!-- camera effects -->
<rect class="scan" x="0" y="0" width="900" height="2" fill="%BONE%"/>
<rect width="900" height="460" fill="url(#vig)"/>
<rect width="900" height="460" fill="#000" opacity="0"><animate attributeName="opacity" dur="11s" repeatCount="indefinite" calcMode="discrete" values="0;0;.45;0;.25;0;0" keyTimes="0;.9;.905;.92;.925;.94;1"/></rect>
</g>
<rect x=".75" y=".75" width="898.5" height="458.5" rx="15.5" fill="none" stroke="%LINE%" stroke-width="1.5"/>
</svg>
"""


def draw(d, color, w, s, e, dur, extra="", morph=""):
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" '
            f'pathLength="1" stroke-dasharray="1" stroke-dashoffset="0" {extra}>'
            f'<animate attributeName="stroke-dashoffset" dur="{dur}s" repeatCount="indefinite" values="1.02;1.02;0;0" keyTimes="0;{s};{e};1"/>'
            f'<animate attributeName="opacity" dur="{dur}s" repeatCount="indefinite" values="1;1;0" keyTimes="0;.93;1"/>{morph}</path>')


def hero():
    rnd = random.Random(8)
    dust = "".join(
        f'<circle class="dust" cx="{rnd.randint(30, 870)}" cy="{rnd.randint(120, 440)}" r="{rnd.choice([.8, 1, 1.4])}" fill="%BONE%" '
        f'style="animation-delay:{-rnd.uniform(0, 14):.1f}s;animation-duration:{rnd.uniform(11, 18):.1f}s"/>' for _ in range(34))
    smile_a, smile_b = "M-66 10 C-50 70 50 74 68 8", "M-71 4 C-54 88 54 92 74 -2"
    morph = (f'<animate attributeName="d" dur="10s" repeatCount="indefinite" values="{smile_a};{smile_b};{smile_a}" '
             f'calcMode="spline" keyTimes="0;.5;1" keySplines=".45 0 .55 1;.45 0 .55 1"/>')
    face = (draw(ring(118, 3), "%RED%", 9, .02, .15, 20) +
            draw(ring(116, 11), "%RED%", 3.5, .03, .16, 20, 'stroke-opacity=".55"') +
            draw(smile_a, "%RED%", 9, .20, .31, 20, morph=morph))
    # drips: three off the lower edge of the face, three off the smile (these ride the smile's morph)
    pts = ring_pts(118, 3)
    rim = []
    for tx, ln, st in [(44, 52, .36), (-14, 82, .44), (-62, 40, .40)]:
        near = sorted((q for q in pts if q[1] > 40), key=lambda q: abs(q[0] - tx))[:4]
        rim.append(drip(tx, max(q[1] for q in near) - 1, ln, st, 5.4))
    A = ((-66, 10), (-50, 70), (50, 74), (68, 8))
    B = ((-71, 4), (-54, 88), (54, 92), (74, -2))
    sm = []
    for tx, ln, st in [(-38, 40, .42), (20, 46, .50), (52, 26, .46)]:
        ya = bez_y(*A, tx)
        sm.append(drip(tx, ya + 1, ln, st, 4.4))
    dy = lambda tx: bez_y(*B, tx) - bez_y(*A, tx)
    mid = sum(dy(t) for t in (-38, 20, 52)) / 3
    smile_drips = (f'<g>' + ("" if PREVIEW else f'<animateTransform attributeName="transform" type="translate" dur="10s" repeatCount="indefinite" '
                   f'values="0 0;0 {mid:.1f};0 0" calcMode="spline" keyTimes="0;.5;1" keySplines=".45 0 .55 1;.45 0 .55 1"/>') + "".join(sm) + '</g>')
    drips = "".join(rim) + smile_drips
    lines = ["Tyger Tyger.", "Something here is smiling.", "Keep scrolling. It will wait."]
    wh = []
    for i, t in enumerate(lines):
        s = i / 3 + .02
        wh.append(f'<text x="58" y="290" style="font:italic 400 23px %SERIF%;fill:%BONE%;opacity:0">{esc(t)}'
                  f'<animate attributeName="opacity" dur="15s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;{s:.3f};{s + .05:.3f};{s + .25:.3f};{s + .30:.3f};1"/>'
                  f'<animateTransform attributeName="transform" type="translate" dur="15s" repeatCount="indefinite" values="0 8;0 8;0 0;0 -3;0 -8;0 -8" keyTimes="0;{s:.3f};{s + .05:.3f};{s + .25:.3f};{s + .30:.3f};1"/></text>')
    tags, x = [], 58
    for label in ["CODEFORCES PUPIL", "IT ENGINEERING", "BUILDING CONVERGE"]:
        w = int(len(label) * 6.7 + 22)
        tags.append(f'<rect x="{x + .5}" y="376.5" width="{w}" height="24" rx="12" fill="none" stroke="%DEEP%"/>'
                    f'<text x="{x + w / 2}" y="392" text-anchor="middle" style="font:700 10px %MONO%;letter-spacing:1.4px;fill:%MUTED%">{label}</text>')
        x += w + 8
    svg = (HERO.replace("__SM__", SMOOTH).replace("__RING_G__", ring(118, 3)).replace("__FACE__", face).replace("__DRIPS__", drips)
           .replace("__DUST__", dust).replace("__WHISPERS__", "".join(wh)).replace("__TAGS__", "".join(tags)))
    save("hero.svg", svg)


# ───────────────────────── GLYPH (the recurring motif) ─────────────────────────
def glyph(cx, cy, scale=1.0, delay=0):
    a, b = "M-5 2 Q0 7 5 2", "M-6.5 0.5 Q0 11.5 6.5 -0.5"
    return (f'<g transform="translate({cx} {cy}) scale({scale})"><circle r="10" fill="none" stroke="%RED%" stroke-width="1.7"/>'
            f'<circle cx="-3.6" cy="-2.6" r="1.5" fill="%RED%"/><circle cx="3.6" cy="-2.8" r="1.5" fill="%RED%"/>'
            f'<path d="{a}" fill="none" stroke="%RED%" stroke-width="1.7" stroke-linecap="round">'
            f'<animate attributeName="d" dur="7s" begin="{delay}s" repeatCount="indefinite" values="{a};{b};{a}" {SMOOTH}/></path></g>')


# ───────────────────────── HEADINGS ─────────────────────────
HEAD = """
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="56" viewBox="0 0 900 56" role="img" aria-label="%TITLE%">
<style>
.n{font:700 11px %MONO%;letter-spacing:3px;fill:%RED2%}
.t{font:700 24px %SERIF%;fill:%BONE%}
.s{font:400 12px %MONO%;letter-spacing:2px;fill:%DIM%}
.sw{animation:sw 6s ease-in-out infinite}
@keyframes sw{0%{transform:translateX(-90px);opacity:0}20%{opacity:.8}70%,100%{transform:translateX(900px);opacity:0}}
</style>
<rect x=".5" y=".5" width="899" height="55" rx="12" fill="%PANEL%" stroke="%LINE%"/>
__GLYPH__
<text class="n" x="54" y="33">FILE %NUM%</text>
<text class="t" x="142" y="36">%TITLE%</text>
<text class="s" x="874" y="33" text-anchor="end">%SUB%</text>
<rect x="14" y="51" width="0" height="1.6" fill="%RED%"><animate attributeName="width" from="0" to="872" dur="1.8s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .8 .2 1"/></rect>
<rect class="sw" x="14" y="50.5" width="80" height="2.6" fill="%RED2%" opacity="0"/>
</svg>
"""


def headings():
    for slug, num, title, sub in [
        ("about", "01", "About me", "the subject"),
        ("cases", "02", "Case files", "open cases"),
        ("palace", "03", "Evidence room", "exhibits"),
        ("stats", "04", "Live stats", "surveillance"),
        ("activity", "05", "Activity", "patterns"),
    ]:
        save(f"heading-{slug}.svg", HEAD.replace("__GLYPH__", glyph(30, 28, 1.05, int(num) * .7)).replace("%NUM%", num).replace("%TITLE%", title).replace("%SUB%", sub))


# ───────────────────────── CASE CARDS ─────────────────────────
CARD = """
<svg xmlns="http://www.w3.org/2000/svg" width="280" height="176" viewBox="0 0 280 176" role="img" aria-label="%TITLE%: %ARIA%">
<style>
.no{font:700 10.5px %MONO%;letter-spacing:2.5px;fill:%RED2%}
.st{font:700 9.5px %MONO%;letter-spacing:1.6px;fill:%SC%}
.ti{font:700 23px %SERIF%;fill:%BONE%}
.de{font:400 12.5px %SANS%;fill:%MUTED%}
.tg{font:700 9.5px %MONO%;letter-spacing:1px;fill:%MUTED%}
.bd{fill:none;stroke:%RED%;stroke-width:1.6;stroke-linecap:round;stroke-dasharray:80 800;animation:run 7s linear infinite}
@keyframes run{to{stroke-dashoffset:-880}}
.pl{animation:pulse 2.4s ease-in-out infinite}
@keyframes pulse{50%{opacity:.2}}
.fu{opacity:0;animation:fu 1s cubic-bezier(.2,.8,.2,1) forwards}
@keyframes fu{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
</style>
<rect x="1" y="1" width="278" height="174" rx="14" fill="%PANEL%" stroke="%LINE%"/>
<rect class="bd" x="1" y="1" width="278" height="174" rx="14"/>
<g class="fu" style="animation-delay:.1s">
  <text class="no" x="20" y="32">CASE %NUM%</text>
  <circle class="pl" cx="%DOTX%" cy="28" r="3.2" fill="%SC%"/>
  <text class="st" x="262" y="32" text-anchor="end">%STATUS%</text>
</g>
<text class="ti fu" x="20" y="68" style="animation-delay:.2s">%TITLE%</text>
<g class="fu" style="animation-delay:.3s"><text class="de" x="20" y="92">%L1%</text><text class="de" x="20" y="110">%L2%</text></g>
%TAGS%
%GLYPH%
</svg>
"""


def card(slug, num, status, sc, title, l1, l2, tags, delay):
    tag_svg, x = [], 20
    for j, t in enumerate(tags):
        w = int(len(t) * 6.4 + 20)
        tag_svg.append(f'<g class="fu" style="animation-delay:{0.4 + j * 0.1:.1f}s"><rect x="{x + .5}" y="134.5" width="{w}" height="22" rx="11" fill="none" stroke="%DEEP%"/>'
                       f'<text class="tg" x="{x + w / 2}" y="149" text-anchor="middle">{esc(t.upper())}</text></g>')
        x += w + 8
    dotx = 262 - int(len(status) * 7.4 + 12)
    svg = (CARD.replace("%NUM%", num).replace("%STATUS%", status).replace("%SC%", sc).replace("%TITLE%", esc(title))
           .replace("%ARIA%", esc(l1 + " " + l2)).replace("%L1%", esc(l1)).replace("%L2%", esc(l2))
           .replace("%TAGS%", "".join(tag_svg)).replace("%DOTX%", str(dotx)).replace("%GLYPH%", glyph(252, 146, .8, delay)))
    save(f"card-{slug}.svg", svg)


def cards():
    card("converge", "#001", "IN PROGRESS", "#4ade80", "Converge", "A shared whiteboard where teams", "think together, live.", ["React", "tldraw", "Node.js"], 0)
    card("url", "#002", "ON GITHUB", "#e63946", "URL Shortener", "Turn long links into short,", "tidy ones you can share.", ["Web app", "Backend"], 1.4)
    card("ai", "#003", "OPEN", "#e9e2d3", "Converge AI", "Next lead: an assistant that", "helps teams on the board.", ["AI", "Next up"], 2.8)


# ───────────────────────── EVIDENCE ROOM ─────────────────────────
def palace():
    rooms = [
        ("EXHIBIT A", "The Facade", "Frontend", ["React · Vite", "Tailwind CSS", "HTML · CSS"], "#c1121f"),
        ("EXHIBIT B", "The Machinery", "Backend & data", ["Node.js · Express", "MongoDB", "Firebase"], "#e63946"),
        ("EXHIBIT C", "The Archive", "Algorithms", ["Data structures", "Codeforces", "LeetCode"], "#d4a373"),
        ("EXHIBIT D", "The Lockbox", "Security", ["Authentication", "Cookie sessions", "Protected rooms"], "#9d0208"),
        ("EXHIBIT E", "The Dock", "Shipping", ["Git · GitHub", "Vercel", "Render"], "#e9e2d3"),
    ]
    out = []
    for i, (num, name, sub, items, col) in enumerate(rooms):
        x = i * 184
        its = "".join(f'<text class="it" x="{x + 16}" y="{118 + j * 22}"><tspan fill="{col}">&#8250;</tspan> {esc(t)}</text>' for j, t in enumerate(items))
        out.append(
            f'<g class="fu" style="animation-delay:{i * 0.14:.2f}s">'
            f'<rect x="{x + .5}" y="10.5" width="163" height="169" rx="14" fill="%PANEL%" stroke="%LINE%"/>'
            f'<rect class="lit" x="{x + .5}" y="10.5" width="163" height="169" rx="14" fill="{col}" stroke="{col}" style="animation-delay:{i * 1.6}s"/>'
            f'<text class="rm" x="{x + 16}" y="36" fill="{col}">{num}</text>'
            f'<text class="rn" x="{x + 16}" y="64">{esc(name)}</text><text class="sb" x="{x + 16}" y="82">{esc(sub)}</text>'
            f'<line x1="{x + 16}" y1="94" x2="{x + 147}" y2="94" stroke="%LINE%"/>{its}</g>')
    svg = """
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="190" viewBox="0 0 900 190" role="img" aria-label="Evidence room: skills organised as five exhibits">
<style>
.rm{font:700 10.5px %MONO%;letter-spacing:2.5px}
.rn{font:700 17px %SERIF%;fill:%BONE%}
.sb{font:400 12px %SANS%;fill:%MUTED%}
.it{font:400 12.5px %SANS%;fill:%BONE%}
.lit{fill-opacity:0;stroke-opacity:.12;animation:lit 8s ease-in-out infinite}
@keyframes lit{0%{fill-opacity:0;stroke-opacity:.12}8%,18%{fill-opacity:.1;stroke-opacity:.95}30%,100%{fill-opacity:0;stroke-opacity:.12}}
.fu{opacity:0;animation:fu 1s cubic-bezier(.2,.8,.2,1) forwards}
@keyframes fu{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
</style>
""" + "".join(out) + "</svg>"
    save("palace.svg", svg)


# ───────────────────────── FOOTER ─────────────────────────
def footer():
    a, b = "M60 34 C 260 112 640 112 840 34", "M40 24 C 250 140 650 140 860 24"
    A = ((60, 34), (260, 112), (640, 112), (840, 34))
    B = ((40, 24), (250, 140), (650, 140), (860, 24))
    ds = [(170, 30, .26), (300, 36, .32), (610, 28, .29), (740, 34, .35)]
    fd = "".join(drip(x, bez_y(*A, x) + 1, ln, st, 4.2) for x, ln, st in ds)
    fdy = sum(bez_y(*B, x) - bez_y(*A, x) for x, _, _ in ds) / len(ds)
    fmorph = "" if PREVIEW else (f'<animateTransform attributeName="transform" type="translate" dur="10s" repeatCount="indefinite" '
                                 f'values="0 0;0 {fdy:.1f};0 0" {SMOOTH}/>')
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="150" viewBox="0 0 900 150" role="img" aria-label="Still smiling.">
<defs><filter id="fog" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="22"/></filter>
<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".85"/></radialGradient></defs>
<style>
.f{{font:700 12px %MONO%;letter-spacing:6px;fill:%MUTED%;animation:pulse 5s ease-in-out infinite}}
@keyframes pulse{{50%{{opacity:.35}}}}
</style>
<rect width="900" height="150" rx="14" fill="%BG%"/>
<g filter="url(#fog)" fill="%BONE%"><ellipse cx="450" cy="120" rx="360" ry="22" opacity=".06"><animateTransform attributeName="transform" type="translate" values="-80 0;80 0;-80 0" dur="30s" repeatCount="indefinite" {SMOOTH}/></ellipse></g>
<path d="{a}" fill="none" stroke="%RED%" stroke-width="5" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="0">
  <animate attributeName="d" dur="10s" repeatCount="indefinite" values="{a};{b};{a}" {SMOOTH}/>
  <animate attributeName="stroke-dashoffset" dur="20s" repeatCount="indefinite" values="1.02;1.02;0;0" keyTimes="0;.04;.2;1"/>
  <animate attributeName="opacity" dur="20s" repeatCount="indefinite" values="1;1;0" keyTimes="0;.93;1"/>
</path>
<g>{fmorph}{fd}</g>
<text class="f" x="450" y="138" text-anchor="middle">STILL SMILING</text>
<rect width="900" height="150" rx="14" fill="url(#vig)"/>
<rect x=".75" y=".75" width="898.5" height="148.5" rx="13.5" fill="none" stroke="%LINE%" stroke-width="1.5"/>
</svg>
"""
    save("footer.svg", svg)


if __name__ == "__main__":
    hero(); headings(); cards(); palace(); footer()
