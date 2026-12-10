#!/usr/bin/env python3
"""Generate the animated SVG assets for the GitHub profile README.

Run:  python3 scripts/build_assets.py
All output goes to ./assets. Pure stdlib, no dependencies.
"""
from __future__ import annotations

import math
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)

# ── Palette ────────────────────────────────────────────────────────────────
BG = "#05070F"
PANEL = "#0A0F1C"
PANEL_2 = "#0D1426"
LINE = "#1B2436"
TEXT = "#F1F5F9"
MUTED = "#94A3B8"
DIM = "#64748B"
CYAN = "#22D3EE"
BLUE = "#3B82F6"
VIOLET = "#A855F7"
PINK = "#EC4899"
GREEN = "#34D399"
AMBER = "#F59E0B"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"

BASE_STYLE = f"""
    .sans {{ font-family: {SANS}; }}
    .mono {{ font-family: {MONO}; }}
"""


def esc(s: str) -> str:
    return escape(s, {'"': "&quot;"})


def write(name: str, svg: str) -> None:
    (OUT / name).write_text(svg.strip() + "\n", encoding="utf-8")
    print(f"  wrote assets/{name}  ({len(svg):,} bytes)")


def rounded_rect_path(x: float, y: float, w: float, h: float, r: float) -> tuple[str, float]:
    """Path for a rounded rect starting top-left, clockwise, plus its perimeter."""
    d = (
        f"M{x + r},{y} H{x + w - r} A{r},{r} 0 0 1 {x + w},{y + r} "
        f"V{y + h - r} A{r},{r} 0 0 1 {x + w - r},{y + h} "
        f"H{x + r} A{r},{r} 0 0 1 {x},{y + h - r} "
        f"V{y + r} A{r},{r} 0 0 1 {x + r},{y} Z"
    )
    perim = 2 * (w - 2 * r) + 2 * (h - 2 * r) + 2 * math.pi * r
    return d, perim


def comet_border(x, y, w, h, r, color_a, color_b, dur, uid, length=160, delay=0.0) -> str:
    """A glowing segment that travels around a rounded-rect border forever."""
    d, perim = rounded_rect_path(x, y, w, h, r)
    gap = perim - length
    return f"""
    <path d="{d}" fill="none" stroke="url(#comet-{uid})" stroke-width="1.6"
          stroke-linecap="round" stroke-dasharray="{length:.1f} {gap:.1f}" filter="url(#glow-{uid})">
      <animate attributeName="stroke-dashoffset" values="0;{-perim:.1f}" dur="{dur}s"
               begin="{delay}s" repeatCount="indefinite"/>
    </path>
    <linearGradient id="comet-{uid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{color_a}"/>
      <stop offset="100%" stop-color="{color_b}"/>
    </linearGradient>
    <filter id="glow-{uid}" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="2.2" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>"""


# ═══════════════════════════════════════════════════════════════════════════
# HERO
# ═══════════════════════════════════════════════════════════════════════════
def build_hero() -> None:
    W, H = 880, 340
    CW = 7.22  # mono char width @ 12px

    # ---- Typewriter terminal --------------------------------------------
    term_x, term_y = 36, 140
    lines = [
        [("$ ", GREEN), ("whoami", CYAN), ("  → ", DIM), ("Chudikang Li · CUHK-SZ CSE '26 · AI Engineer", "#CBD5E1")],
        [("$ ", GREEN), ("ship --prod", VIOLET), ("  → ", DIM), ("H.OS · JinKun (100k+) · Grounded RAG", "#CBD5E1")],
        [("$ ", GREEN), ("cat principle.txt", AMBER), ("  → ", DIM), ('"AI advises, humans decide."', GREEN)],
    ]
    T = 15.0          # loop length (s)
    start = 0.6       # first keystroke
    per_char = 0.042
    line_pause = 0.45
    clear_at = 13.9

    # build discrete timeline for clip widths and cursor position
    t = start
    line_events = []  # per line: list of (time, width)
    cursor_events = [(0.0, 0.0, 0)]  # (time, x, line_idx)
    for li, segs in enumerate(lines):
        text = "".join(s for s, _ in segs)
        ev = [(0.0, 0.0)]
        # prompt "$ " appears instantly, rest typed
        ev.append((t, 2 * CW))
        cursor_events.append((t, 2 * CW, li))
        t += 0.25
        for i in range(3, len(text) + 1):
            ev.append((t, i * CW))
            cursor_events.append((t, i * CW, li))
            t += per_char if text[i - 1] != " " else per_char * 0.6
        ev.append((clear_at, 0.0))
        line_events.append(ev)
        t += line_pause
    cursor_events.append((clear_at, 0.0, 0))

    def discrete(ev, attr, fmt="{:.1f}"):
        kt = ";".join(f"{min(e[0] / T, 1):.4f}" for e in ev)
        vals = ";".join(fmt.format(e[1]) for e in ev)
        return (f'<animate attributeName="{attr}" calcMode="discrete" dur="{T}s" '
                f'repeatCount="indefinite" keyTimes="{kt}" values="{vals}"/>')

    line_h = 24
    term_rows = []
    for li, segs in enumerate(lines):
        y = term_y + 52 + li * line_h
        tspans = "".join(f'<tspan fill="{c}">{esc(s)}</tspan>' for s, c in segs)
        term_rows.append(f"""
      <clipPath id="tl{li}"><rect x="{term_x + 18}" y="{y - 14}" height="20" width="440">
        {discrete(line_events[li], "width")}
      </rect></clipPath>
      <text x="{term_x + 18}" y="{y}" font-size="12" class="mono" clip-path="url(#tl{li})" xml:space="preserve">{tspans}</text>""")

    cx_ev = [(e[0], term_x + 18 + e[1] + 1) for e in cursor_events]
    cy_ev = [(e[0], term_y + 52 + e[2] * line_h - 11) for e in cursor_events]
    cursor = f"""
      <rect x="{term_x + 19}" y="{term_y + 41}" width="7" height="14" rx="1" fill="{CYAN}" opacity="0.9">
        {discrete(cx_ev, "x")}
        {discrete(cy_ev, "y")}
        <animate attributeName="opacity" values="0.95;0.95;0;0" keyTimes="0;0.5;0.5;1" dur="1s" repeatCount="indefinite"/>
      </rect>"""

    # ---- Perspective floor ----------------------------------------------
    floor = []
    vp_x, horizon = 690, 252
    for i in range(-9, 10):
        x2 = vp_x + i * 120
        floor.append(f'<line x1="{vp_x}" y1="{horizon}" x2="{x2}" y2="{H + 40}" />')
    floor_v = "\n        ".join(floor)
    floor_h = []
    n = 6
    for i in range(n):
        delay = -i * (3.6 / n)
        floor_h.append(f"""
        <line x1="0" x2="{W}" y1="{horizon}" y2="{horizon}">
          <animate attributeName="y1" values="{horizon};{H + 4}" dur="3.6s" begin="{delay:.2f}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines="0.55 0 1 0.45"/>
          <animate attributeName="y2" values="{horizon};{H + 4}" dur="3.6s" begin="{delay:.2f}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines="0.55 0 1 0.45"/>
        </line>""")

    # ---- Orbital AI core --------------------------------------------------
    ocx, ocy = 690, 132
    orbits = [
        # rx, ry, rot, color, dur, nodes[(label, color, offset)]
        (126, 40, -16, CYAN, 14, [("AGENT", CYAN, 0.0), ("RAG", VIOLET, 0.5)]),
        (104, 32, 24, VIOLET, 10, [("TOOLS", BLUE, 0.25), ("GUARD", GREEN, 0.75)]),
        (74, 24, -64, AMBER, 8, [("HUMAN", AMBER, 0.1)]),
    ]
    orbit_svg = []
    for k, (rx, ry, rot, col, dur, nodes) in enumerate(orbits):
        a = math.radians(rot)
        # parametric ellipse rotated, as a path for animateMotion
        pts = []
        for s in range(0, 73):
            th = 2 * math.pi * s / 72
            px = rx * math.cos(th)
            py = ry * math.sin(th)
            X = ocx + px * math.cos(a) - py * math.sin(a)
            Y = ocy + px * math.sin(a) + py * math.cos(a)
            pts.append(f"{X:.1f},{Y:.1f}")
        d = "M" + " L".join(pts) + " Z"
        orbit_svg.append(f"""
      <path id="orb{k}" d="{d}" fill="none" stroke="{col}" stroke-opacity="0.22" stroke-width="1"/>
      <path d="{d}" fill="none" stroke="{col}" stroke-opacity="0.75" stroke-width="1.3"
            stroke-dasharray="3 14" filter="url(#glow)">
        <animate attributeName="stroke-dashoffset" values="0;-170" dur="{dur / 2:.1f}s" repeatCount="indefinite"/>
      </path>""")
        for label, ncol, off in nodes:
            begin = -off * dur
            orbit_svg.append(f"""
      <g>
        <circle r="11" fill="{ncol}" opacity="0.14"/>
        <circle r="4.6" fill="{ncol}" filter="url(#glow)"/>
        <text x="9" y="-8" font-size="9.5" font-weight="600" letter-spacing="0.8" fill="{ncol}" class="mono">{label}</text>
        <animateMotion dur="{dur}s" begin="{begin:.2f}s" repeatCount="indefinite"><mpath href="#orb{k}" xlink:href="#orb{k}"/></animateMotion>
      </g>""")

    core = f"""
      <circle cx="{ocx}" cy="{ocy}" r="44" fill="url(#coreHalo)">
        <animate attributeName="r" values="40;50;40" dur="3.2s" repeatCount="indefinite"/>
      </circle>
      <circle cx="{ocx}" cy="{ocy}" r="21" fill="url(#coreFill)" filter="url(#glowStrong)"/>
      <circle cx="{ocx}" cy="{ocy}" r="27" fill="none" stroke="{CYAN}" stroke-opacity="0.5" stroke-dasharray="2 6">
        <animateTransform attributeName="transform" type="rotate" from="0 {ocx} {ocy}" to="360 {ocx} {ocy}" dur="9s" repeatCount="indefinite"/>
      </circle>
      <circle cx="{ocx}" cy="{ocy}" r="33" fill="none" stroke="{VIOLET}" stroke-opacity="0.35" stroke-dasharray="14 10">
        <animateTransform attributeName="transform" type="rotate" from="360 {ocx} {ocy}" to="0 {ocx} {ocy}" dur="13s" repeatCount="indefinite"/>
      </circle>
      <text x="{ocx}" y="{ocy + 4}" text-anchor="middle" font-size="12" font-weight="800" fill="#04111F" class="mono">LLM</text>"""

    # ---- Chips -------------------------------------------------------------
    chips = [("◆", CYAN, "CUHK-Shenzhen CSE '26"), ("◆", VIOLET, "AI Innovation @ Jin Jiang Hotels"), ("◆", AMBER, "CTO @ Tévo Intelligence")]
    chip_svg, cx = [], 36
    for glyph, col, label in chips:
        w = 34 + len(label) * 6.9
        chip_svg.append(f"""
      <g transform="translate({cx:.1f},284)">
        <rect width="{w:.1f}" height="30" rx="15" fill="{PANEL}" fill-opacity="0.9" stroke="{LINE}"/>
        <text x="14" y="19.5" font-size="9" fill="{col}" class="sans">{glyph}</text>
        <text x="27" y="19.5" font-size="12" font-weight="500" fill="#E2E8F0" class="sans">{esc(label)}</text>
      </g>""")
        cx += w + 10

    name_x, name_y = 34, 112
    svg = f"""
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" role="img" aria-label="Dico — Chudikang Li, AI Systems Engineer">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#04060D"/><stop offset="55%" stop-color="#080D1A"/><stop offset="100%" stop-color="#0B0A1C"/>
    </linearGradient>
    <radialGradient id="auroraA"><stop offset="0%" stop-color="{CYAN}" stop-opacity="0.32"/><stop offset="60%" stop-color="{BLUE}" stop-opacity="0.08"/><stop offset="100%" stop-color="{BG}" stop-opacity="0"/></radialGradient>
    <radialGradient id="auroraB"><stop offset="0%" stop-color="{VIOLET}" stop-opacity="0.30"/><stop offset="60%" stop-color="{PINK}" stop-opacity="0.06"/><stop offset="100%" stop-color="{BG}" stop-opacity="0"/></radialGradient>
    <radialGradient id="auroraC"><stop offset="0%" stop-color="{GREEN}" stop-opacity="0.16"/><stop offset="100%" stop-color="{BG}" stop-opacity="0"/></radialGradient>
    <radialGradient id="coreHalo"><stop offset="0%" stop-color="{CYAN}" stop-opacity="0.45"/><stop offset="55%" stop-color="{VIOLET}" stop-opacity="0.12"/><stop offset="100%" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
    <radialGradient id="coreFill" cx="35%" cy="35%"><stop offset="0%" stop-color="#E0FBFF"/><stop offset="45%" stop-color="{CYAN}"/><stop offset="100%" stop-color="{VIOLET}"/></radialGradient>
    <pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="0.9" fill="#28344C" fill-opacity="0.6"/></pattern>
    <linearGradient id="nameGrad" x1="0" y1="0" x2="300" y2="0" gradientUnits="userSpaceOnUse" spreadMethod="reflect">
      <stop offset="0%" stop-color="#FFFFFF"/><stop offset="35%" stop-color="#A5F3FC"/><stop offset="70%" stop-color="#C4B5FD"/><stop offset="100%" stop-color="#F9A8D4"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="0 0;300 0;0 0" dur="8s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="border" x1="0" y1="0" x2="{W}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{CYAN}"/><stop offset="33%" stop-color="{VIOLET}"/><stop offset="66%" stop-color="{PINK}"/><stop offset="100%" stop-color="{CYAN}"/>
      <animateTransform attributeName="gradientTransform" type="rotate" values="0 {W / 2} {H / 2};360 {W / 2} {H / 2}" dur="10s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="scan" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0"/><stop offset="50%" stop-color="{CYAN}" stop-opacity="0.07"/><stop offset="100%" stop-color="{CYAN}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="floorFade" x1="0" y1="{horizon}" x2="0" y2="{H}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#fff" stop-opacity="0"/><stop offset="100%" stop-color="#fff" stop-opacity="1"/>
    </linearGradient>
    <mask id="floorMask"><rect x="0" y="{horizon}" width="{W}" height="{H - horizon}" fill="url(#floorFade)"/></mask>
    <linearGradient id="floorStroke" x1="0" y1="0" x2="{W}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{VIOLET}"/><stop offset="100%" stop-color="{CYAN}"/>
    </linearGradient>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="2.4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="glowStrong" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="card"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18"/></clipPath>
  </defs>
  <style>{BASE_STYLE}
    @keyframes driftA {{ 0%,100% {{ transform: translate(0,0) scale(1); }} 50% {{ transform: translate(-40px,22px) scale(1.12); }} }}
    @keyframes driftB {{ 0%,100% {{ transform: translate(0,0) scale(1); }} 50% {{ transform: translate(36px,-24px) scale(1.1); }} }}
    @keyframes glitchA {{ 0%,88%,100% {{ opacity:0; transform: translate(0,0); }} 89% {{ opacity:.85; transform: translate(-3px,1px); }} 91% {{ opacity:.85; transform: translate(2px,-1px); }} 93% {{ opacity:0; }} }}
    @keyframes glitchB {{ 0%,88%,100% {{ opacity:0; transform: translate(0,0); }} 89% {{ opacity:.85; transform: translate(3px,-1px); }} 91% {{ opacity:.85; transform: translate(-2px,1px); }} 93% {{ opacity:0; }} }}
    @keyframes pulse {{ 0%,100% {{ opacity:1; }} 50% {{ opacity:.3; }} }}
    @keyframes scanY {{ 0% {{ transform: translateY(-120px); }} 100% {{ transform: translateY({H + 40}px); }} }}
    @keyframes rise {{ 0% {{ opacity:0; transform: translateY(8px); }} 100% {{ opacity:1; transform: translateY(0); }} }}
    .a {{ animation: driftA 12s ease-in-out infinite; transform-origin: center; transform-box: fill-box; }}
    .b {{ animation: driftB 15s ease-in-out infinite; transform-origin: center; transform-box: fill-box; }}
    .ga {{ animation: glitchA 6s steps(1,end) infinite; }}
    .gb {{ animation: glitchB 6s steps(1,end) infinite; animation-delay: .05s; }}
    .live {{ animation: pulse 1.8s ease-in-out infinite; }}
    .scan {{ animation: scanY 7s linear infinite; }}
    .r1 {{ animation: rise .7s ease-out both; }}
    .r2 {{ animation: rise .7s ease-out .15s both; }}
    .r3 {{ animation: rise .7s ease-out .3s both; }}
    .r4 {{ animation: rise .7s ease-out .45s both; }}
  </style>

  <g clip-path="url(#card)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <rect width="{W}" height="{H}" fill="url(#dots)"/>
    <ellipse cx="720" cy="70" rx="280" ry="190" fill="url(#auroraA)" class="a"/>
    <ellipse cx="470" cy="300" rx="260" ry="170" fill="url(#auroraB)" class="b"/>
    <ellipse cx="90" cy="300" rx="200" ry="120" fill="url(#auroraC)"/>

    <!-- synthwave floor -->
    <g mask="url(#floorMask)" stroke="url(#floorStroke)" stroke-opacity="0.45" stroke-width="1">
        {floor_v}
        {"".join(floor_h)}
    </g>

    <!-- scanning light -->
    <rect y="0" width="{W}" height="120" fill="url(#scan)" class="scan"/>

    <!-- orbital AI core -->
    <g>{"".join(orbit_svg)}
      {core}
    </g>

    <!-- status pill -->
    <g>
      <rect x="36" y="28" width="356" height="26" rx="13" fill="{PANEL}" fill-opacity="0.9" stroke="{LINE}"/>
      <circle cx="51" cy="41" r="7" fill="{GREEN}" opacity="0.18" class="live"/>
      <circle cx="51" cy="41" r="3.5" fill="{GREEN}" filter="url(#glow)"/>
      <text x="64" y="45" font-size="10.5" font-weight="600" letter-spacing="0.6" fill="{MUTED}" class="mono">APPLYING FOR HK MSc (CS/AI) · ONLINE</text>
    </g>

    <!-- name with glitch -->
    <g>
      <text x="{name_x}" y="{name_y}" font-size="60" font-weight="800" letter-spacing="-1.5" fill="{CYAN}" class="sans ga">Dico</text>
      <text x="{name_x}" y="{name_y}" font-size="60" font-weight="800" letter-spacing="-1.5" fill="{PINK}" class="sans gb">Dico</text>
      <text x="{name_x}" y="{name_y}" font-size="60" font-weight="800" letter-spacing="-1.5" fill="url(#nameGrad)" class="sans">Dico</text>
      <text x="{name_x + 158}" y="{name_y - 26}" font-size="17" font-weight="600" fill="#E2E8F0" class="sans">Chudikang Li</text>
      <text x="{name_x + 158}" y="{name_y - 4}" font-size="12.5" fill="{CYAN}" class="mono">@LiChudikang <tspan fill="{DIM}">· AI Systems Engineer</tspan></text>
    </g>

    <!-- terminal -->
    <g>
      <rect x="{term_x}" y="{term_y}" width="478" height="124" rx="12" fill="#060A14" fill-opacity="0.92" stroke="{LINE}"/>
      <rect x="{term_x}" y="{term_y}" width="478" height="28" rx="12" fill="{PANEL_2}"/>
      <rect x="{term_x}" y="{term_y + 16}" width="478" height="12" fill="{PANEL_2}"/>
      <line x1="{term_x}" x2="{term_x + 478}" y1="{term_y + 28}" y2="{term_y + 28}" stroke="{LINE}"/>
      <circle cx="{term_x + 16}" cy="{term_y + 14}" r="4.5" fill="#FF5F57"/>
      <circle cx="{term_x + 31}" cy="{term_y + 14}" r="4.5" fill="#FEBC2E"/>
      <circle cx="{term_x + 46}" cy="{term_y + 14}" r="4.5" fill="#28C840"/>
      <text x="{term_x + 239}" y="{term_y + 18}" text-anchor="middle" font-size="10.5" fill="{DIM}" class="mono">dico@shenzhen: ~/ai-systems — zsh</text>
      {"".join(term_rows)}
      {cursor}
    </g>

    <!-- chips -->
    <g>{"".join(chip_svg)}
    </g>
  </g>

  <!-- animated gradient border -->
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" stroke="url(#border)" stroke-width="1.5" stroke-opacity="0.9"/>
</svg>"""
    write("hero.svg", svg)


# ═══════════════════════════════════════════════════════════════════════════
# METRICS
# ═══════════════════════════════════════════════════════════════════════════
def build_metrics() -> None:
    W, H = 880, 128
    cards = [
        ("100K+", "Frontline Staff Served", "JinKun · Jin Jiang Hotels", CYAN, BLUE),
        ("5,700+", "Docs in Production RAG", "130+ paying users", GREEN, CYAN),
        ("LIVE", "H.OS Hotel AI Pilot", "Wyndham Garden Shenzhen", VIOLET, PINK),
        ("4", "Open-Source Repos", "Agents · Guard · EDC", AMBER, PINK),
    ]
    cw, gap = 211, 12
    body = []
    for i, (big, label, sub, ca, cb) in enumerate(cards):
        x = i * (cw + gap) + 1
        uid = f"m{i}"
        # sparkline
        pts = []
        import random
        rnd = random.Random(i * 7 + 3)
        v = 0.3
        for k in range(14):
            v = max(0.08, min(0.95, v + rnd.uniform(-0.18, 0.26)))
            pts.append((x + 128 + k * 5.6, 52 - v * 30))
        poly = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
        plen = sum(math.dist(pts[k], pts[k + 1]) for k in range(len(pts) - 1))
        lx, ly = pts[-1]
        body.append(f"""
  <g>
    <linearGradient id="fill-{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{ca}" stop-opacity="0.16"/><stop offset="100%" stop-color="{ca}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="txt-{uid}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{ca}"/><stop offset="100%" stop-color="{cb}"/>
    </linearGradient>
    <rect x="{x}" y="1" width="{cw - 2}" height="{H - 2}" rx="14" fill="{PANEL}" stroke="{LINE}"/>
    <rect x="{x}" y="1" width="{cw - 2}" height="{H - 2}" rx="14" fill="url(#fill-{uid})"/>
    {comet_border(x, 1, cw - 2, H - 2, 14, ca, cb, 6 + i * 0.7, uid, 110, -i * 1.3)}
    <text x="{x + 18}" y="50" font-size="30" font-weight="800" letter-spacing="-0.5" fill="url(#txt-{uid})" class="sans">{esc(big)}</text>
    <polyline points="{poly}" fill="none" stroke="{ca}" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"
              stroke-dasharray="{plen:.1f}" stroke-dashoffset="{plen:.1f}" opacity="0.9">
      <animate attributeName="stroke-dashoffset" values="{plen:.1f};0;0;{plen:.1f}" keyTimes="0;0.35;0.85;1" dur="5s" begin="{i * 0.4}s" repeatCount="indefinite"/>
    </polyline>
    <circle cx="{lx:.1f}" cy="{ly:.1f}" r="2.6" fill="{ca}">
      <animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.33;0.36;0.85;1" dur="5s" begin="{i * 0.4}s" repeatCount="indefinite"/>
    </circle>
    <text x="{x + 18}" y="82" font-size="13" font-weight="650" fill="{TEXT}" class="sans">{esc(label)}</text>
    <text x="{x + 18}" y="104" font-size="10.5" fill="{DIM}" class="mono">{esc(sub)}</text>
  </g>""")
    svg = f"""
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Impact metrics">
  <style>{BASE_STYLE}</style>
  {"".join(body)}
</svg>"""
    write("metrics.svg", svg)


# ═══════════════════════════════════════════════════════════════════════════
# SECTION HEADERS
# ═══════════════════════════════════════════════════════════════════════════
def build_section(slug: str, idx: str, title: str, sub: str, ca: str, cb: str) -> None:
    W, H = 880, 64
    svg = f"""
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(title)}">
  <defs>
    <linearGradient id="t" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#FFFFFF"/><stop offset="100%" stop-color="{cb}"/></linearGradient>
    <linearGradient id="beam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{ca}" stop-opacity="0"/><stop offset="60%" stop-color="{ca}"/><stop offset="100%" stop-color="{cb}" stop-opacity="0"/>
    </linearGradient>
    <filter id="g" x="-20%" y="-200%" width="140%" height="500%"><feGaussianBlur stdDeviation="2"/></filter>
    <clipPath id="c"><rect width="{W}" height="{H}"/></clipPath>
  </defs>
  <style>{BASE_STYLE}
    @keyframes slide {{ 0% {{ transform: translateX(-260px); }} 100% {{ transform: translateX({W + 40}px); }} }}
    @keyframes blink {{ 0%,49% {{ opacity:1; }} 50%,100% {{ opacity:0; }} }}
    .beam {{ animation: slide 4.5s cubic-bezier(.6,0,.4,1) infinite; }}
    .blink {{ animation: blink 1.1s step-end infinite; }}
  </style>
  <g clip-path="url(#c)">
    <rect x="1" y="12" width="44" height="26" rx="7" fill="{PANEL}" stroke="{ca}" stroke-opacity="0.5"/>
    <text x="23" y="30" text-anchor="middle" font-size="12" font-weight="700" fill="{ca}" class="mono">{idx}</text>
    <text x="60" y="33" font-size="22" font-weight="800" letter-spacing="-0.3" fill="url(#t)" class="sans">{esc(title)}</text>
    <text x="{W - 2}" y="31" text-anchor="end" font-size="11" fill="{DIM}" class="mono">{esc(sub)}<tspan fill="{ca}" class="blink"> ▌</tspan></text>
    <rect y="54" width="{W}" height="1" fill="{LINE}"/>
    <g class="beam">
      <rect y="53" width="240" height="3" rx="1.5" fill="url(#beam)" filter="url(#g)"/>
      <rect y="54" width="240" height="1.5" fill="url(#beam)"/>
    </g>
  </g>
</svg>"""
    write(f"section-{slug}.svg", svg)


# ═══════════════════════════════════════════════════════════════════════════
# PROJECT CARDS
# ═══════════════════════════════════════════════════════════════════════════
def wrap(text: str, max_chars: int) -> list[str]:
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) > max_chars:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}" if cur else w
    if cur:
        lines.append(cur)
    return lines


ICONS = {
    # 24x24 stroke icons
    "shield": "M12 3l7 3v5c0 4.5-3 8.3-7 10-4-1.7-7-5.5-7-10V6l7-3z M9 12l2 2 4-4",
    "pulse": "M3 12h4l2-6 4 12 2-6h6",
    "search": "M11 4a7 7 0 1 1 0 14 7 7 0 0 1 0-14z M16.5 16.5L21 21",
    "network": "M12 3v4 M5 19l4-4 M19 19l-4-4 M12 7a5 5 0 1 1 0 10 5 5 0 0 1 0-10z M12 3h0 M5 19h0 M19 19h0",
    "hotel": "M4 21V5l8-2 8 2v16 M9 9h1 M14 9h1 M9 13h1 M14 13h1 M10 21v-4h4v4",
    "chart": "M4 20V10 M10 20V4 M16 20v-7 M22 20H2",
    "book": "M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2V5z M4 19a2 2 0 0 1 2-2h13",
    "chat": "M4 5h16v10H9l-5 4V5z M8 9h8 M8 12h5",
}


def build_card(slug: str, *, kind: str, title: str, sub: str, desc: str, tags: list[str],
               icon: str, ca: str, cb: str, lang: tuple[str, str] | None, private: bool) -> None:
    W, H = 434, 240
    uid = slug.replace("-", "")
    lines = wrap(desc, 60)[:4]
    desc_svg = "".join(
        f'<text x="24" y="{124 + i * 19}" font-size="12.5" fill="#A8B3C7" class="sans">{esc(l)}</text>' for i, l in enumerate(lines)
    )
    # tags
    tx, tag_svg = 24, []
    for t in tags:
        w = len(t) * 6.6 + 18
        if tx + w > W - 20:
            break
        tag_svg.append(f"""
    <g transform="translate({tx:.1f},{H - 40})">
      <rect width="{w:.1f}" height="22" rx="6" fill="{ca}" fill-opacity="0.08" stroke="{ca}" stroke-opacity="0.35"/>
      <text x="{w / 2:.1f}" y="15" text-anchor="middle" font-size="10.5" fill="{ca}" class="mono">{esc(t)}</text>
    </g>""")
        tx += w + 7
    badge_text = "PRIVATE · PROD" if private else "OPEN SOURCE  ↗"
    badge_w = len(badge_text) * 6.4 + 20
    lang_svg = ""
    if lang:
        lw = len(lang[0]) * 6.3 + 14
        lx = W - 24 - badge_w - 12 - lw
        lang_svg = f"""
    <circle cx="{lx + 4.5:.1f}" cy="32" r="4.5" fill="{lang[1]}"/>
    <text x="{lx + 14:.1f}" y="36" font-size="11" fill="{MUTED}" class="sans">{esc(lang[0])}</text>"""
    svg = f"""
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(title)} — {esc(sub)}">
  <defs>
    <radialGradient id="orb-{uid}"><stop offset="0%" stop-color="{ca}" stop-opacity="0.30"/><stop offset="100%" stop-color="{ca}" stop-opacity="0"/></radialGradient>
    <linearGradient id="ic-{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="{ca}"/><stop offset="100%" stop-color="{cb}"/></linearGradient>
    <linearGradient id="tt-{uid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#FFFFFF"/><stop offset="100%" stop-color="{ca}"/></linearGradient>
    <pattern id="grid-{uid}" width="18" height="18" patternUnits="userSpaceOnUse"><path d="M18 0H0V18" stroke="#1A2335" stroke-width="0.6"/></pattern>
    <clipPath id="clip-{uid}"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16"/></clipPath>
  </defs>
  <style>{BASE_STYLE}
    @keyframes breathe {{ 0%,100% {{ opacity:.55; transform: scale(1); }} 50% {{ opacity:1; transform: scale(1.15); }} }}
    .orb {{ animation: breathe 5s ease-in-out infinite; transform-origin: center; transform-box: fill-box; }}
  </style>
  <g clip-path="url(#clip-{uid})">
    <rect width="{W}" height="{H}" fill="{PANEL}"/>
    <rect width="{W}" height="{H}" fill="url(#grid-{uid})" opacity="0.55"/>
    <ellipse cx="{W - 30}" cy="20" rx="170" ry="120" fill="url(#orb-{uid})" class="orb"/>
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16" stroke="{LINE}"/>
  {comet_border(1, 1, W - 2, H - 2, 16, ca, cb, 7, uid, 140)}

  <rect x="24" y="20" width="36" height="36" rx="10" fill="url(#ic-{uid})" fill-opacity="0.16" stroke="url(#ic-{uid})" stroke-opacity="0.7"/>
  <g transform="translate(30,26)" stroke="url(#ic-{uid})" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" fill="none">
    <path d="{ICONS[icon]}"/>
  </g>
  {lang_svg}
  <rect x="{W - 24 - badge_w:.1f}" y="21" width="{badge_w:.1f}" height="22" rx="11" fill="{BG}" stroke="{ca if not private else LINE}" stroke-opacity="0.6"/>
  <text x="{W - 24 - badge_w / 2:.1f}" y="36" text-anchor="middle" font-size="9.5" font-weight="700" letter-spacing="0.8" fill="{ca if not private else MUTED}" class="mono">{badge_text}</text>

  <text x="24" y="80" font-size="18" font-weight="800" letter-spacing="-0.2" fill="url(#tt-{uid})" class="sans">{esc(title)}</text>
  <text x="24" y="98" font-size="10.5" fill="{ca}" class="mono" opacity="0.9">{esc(kind)} · {esc(sub)}</text>
  {desc_svg}
  {"".join(tag_svg)}
</svg>"""
    write(f"card-{slug}.svg", svg)


# ═══════════════════════════════════════════════════════════════════════════
# FOOTER
# ═══════════════════════════════════════════════════════════════════════════
def build_footer() -> None:
    W, H = 880, 150

    def wave(amp, length, y0, phase=0.0):
        pts = [f"M0,{H}"]
        for x in range(0, W * 2 + 1, 10):
            y = y0 + amp * math.sin(2 * math.pi * x / length + phase)
            pts.append(f"L{x},{y:.1f}")
        pts.append(f"L{W * 2},{H} Z")
        return " ".join(pts)

    svg = f"""
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Thanks for visiting">
  <defs>
    <linearGradient id="w1" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="{CYAN}"/><stop offset="100%" stop-color="{VIOLET}"/></linearGradient>
    <linearGradient id="w2" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="{VIOLET}"/><stop offset="100%" stop-color="{PINK}"/></linearGradient>
    <linearGradient id="ft" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#FFFFFF"/><stop offset="50%" stop-color="#A5F3FC"/><stop offset="100%" stop-color="#C4B5FD"/></linearGradient>
    <clipPath id="c"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18"/></clipPath>
  </defs>
  <style>{BASE_STYLE}
    @keyframes flowL {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-{W // 2}px); }} }}
    .w1 {{ animation: flowL 9s linear infinite; }}
    .w2 {{ animation: flowL 6s linear infinite reverse; }}
    .w3 {{ animation: flowL 13s linear infinite; }}
  </style>
  <g clip-path="url(#c)">
    <rect width="{W}" height="{H}" fill="{BG}"/>
    <path d="{wave(10, 440, 104)}" fill="url(#w2)" opacity="0.18" class="w3"/>
    <path d="{wave(8, 440, 112, 1.6)}" fill="url(#w1)" opacity="0.28" class="w2"/>
    <path d="{wave(6, 440, 122, 3.1)}" fill="url(#w1)" opacity="0.55" class="w1"/>
    <text x="{W / 2}" y="54" text-anchor="middle" font-size="22" font-weight="800" fill="url(#ft)" class="sans">Thanks for stopping by.</text>
    <text x="{W / 2}" y="80" text-anchor="middle" font-size="11.5" fill="{MUTED}" class="mono">open to research collaboration · MSc discussions · AI product work</text>
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" stroke="{LINE}"/>
</svg>"""
    write("footer.svg", svg)


# ═══════════════════════════════════════════════════════════════════════════
def main() -> None:
    print("Building profile assets…")
    build_hero()
    build_metrics()

    build_section("oss", "01", "Open Source & Research", "github.com/LiChudikang", CYAN, VIOLET)
    build_section("prod", "02", "Production AI Systems", "deployed · real users · real money", VIOLET, PINK)
    build_section("stack", "03", "Tech Stack", "tools I ship with", GREEN, CYAN)
    build_section("activity", "04", "Contribution Activity", "auto-updated daily via GitHub Actions", AMBER, PINK)

    PY = ("Python", "#3572A5")
    TS = ("TypeScript", "#3178C6")
    JAVA = ("Java", "#B07219")

    build_card("grounded-guard", kind="LLM Guardrails", title="grounded-guard",
               sub="zero-dependency verifier", icon="shield", ca=GREEN, cb=CYAN, lang=PY, private=False,
               desc="Every number in an LLM reply must trace back to the serialized fact block — handles thousands "
                    "separators, ratio-to-percent rounding, plus retry / fallback hooks. Distilled from H.OS production.",
               tags=["Python", "Zero-Deps", "Guardrails", "Pytest CI"])
    build_card("agent-trace-kit", kind="Observability", title="agent-trace-kit",
               sub="agent telemetry", icon="pulse", ca=CYAN, cb=BLUE, lang=PY, private=False,
               desc="Framework-agnostic turn / tool-call tracer with bounded LRU session memory, payload truncation, "
                    "checkpoint sanitization counters and a zero-crash @observe_tool Prometheus decorator.",
               tags=["Python", "LangGraph", "Prometheus", "Tracing"])
    build_card("tevo-research-agent", kind="Agentic Research", title="tevo-research-agent",
               sub="market-demand agent", icon="search", ca=VIOLET, cb=PINK, lang=PY, private=False,
               desc="Autonomous loop collecting signals across 7 platforms (Trends, YouTube, TikTok, Instagram, X, "
                    "Places, Jina), LLM semantic analysis, and PDF reports with Certainty Scores.",
               tags=["Python", "Claude API", "Supabase", "WeasyPrint"])
    build_card("csc4240-hk-federated-dataspace", kind="CUHK-SZ CSC4240", title="HK Federated Dataspace",
               sub="Eclipse EDC", icon="network", ca=AMBER, cb=PINK, lang=JAVA, private=False,
               desc="Federated Hong Kong transport dataspace on Eclipse Dataspace Components: custom ODRL policies, "
                    "DCP verifiable credentials, K8s / Terraform deploy, S3-push over live ETA bus data.",
               tags=["Java", "EDC / ODRL", "Kubernetes", "Terraform"])

    build_card("hos", kind="Sole Developer", title="H.OS — Hotel Operations AI",
               sub="live @ Wyndham Garden SZ", icon="hotel", ca=VIOLET, cb=CYAN, lang=PY, private=True,
               desc="End-to-end hotel ops AI: dynamic pricing recommendations, automated task dispatch and grounded "
                    "owner Q&A under a human-in-the-loop design — AI advises, humans decide.",
               tags=["FastAPI", "Pydantic AI", "React", "HITL"])
    build_card("jinkun", kind="Jin Jiang Hotels", title="JinKun — AI Performance Suite",
               sub="100,000+ frontline staff", icon="chart", ca=CYAN, cb=GREEN, lang=TS, private=True,
               desc="AI-assisted points dashboard plus regional performance-accounting and pricing systems deployed "
                    "across Jin Jiang Hotels' frontline operations at enterprise scale.",
               tags=["TypeScript", "React", "Node.js", "SQLite"])
    build_card("rag", kind="Commercial", title="Hotel Investment RAG",
               sub="130+ paying users", icon="book", ca=PINK, cb=VIOLET, lang=PY, private=True,
               desc="Domain-specific retrieval assistant indexing 5,700+ investment & hospitality documents, pairing "
                    "deterministic financial calculation with LLM prose synthesis.",
               tags=["RAGFlow", "Vector Search", "Mini Program"])
    build_card("tea-agent", kind="CSC4100 NLP · Grade A", title="Tea-Drink Ordering Agent",
               sub="voice + multi-turn", icon="chat", ca=AMBER, cb=GREEN, lang=PY, private=True,
               desc="Multi-turn conversational ordering built on LangGraph with voice STT / TTS, tool-calling state "
                    "management and real-time kitchen and admin dashboards.",
               tags=["LangGraph", "FastAPI", "Vue 3", "Redis"])

    build_footer()
    print("Done.")


if __name__ == "__main__":
    main()
