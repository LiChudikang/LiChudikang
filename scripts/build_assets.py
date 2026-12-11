#!/usr/bin/env python3
"""Generate the SVG artwork for the GitHub profile README (stdlib only).

    python3 scripts/build_assets.py

Every asset has a `-light` (daytime) and `-dark` (night) variant. Display
lettering is drawn from outlines in lettering.json, because images on GitHub
cannot load web fonts: Bricolage Grotesque (SIL OFL) and Yellowtail (Apache 2.0).
"""
from __future__ import annotations

import json
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "assets"
LETTERS = json.loads((HERE / "lettering.json").read_text(encoding="utf-8"))
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"

THEMES = {
    "light": dict(sky0="#BFE0F5", sky1="#EDF7FC", ink="#17305A", soft="#3D5680", wall="#2F6C93", wall2="#245779",
                  pane="#A9D3EA", lit="#FFD166", sign="#D93A5E", glow="0", ground="#8CBF9F", orb="#FFD166",
                  text="#1F2328", muted="#59636E", panel="#E3F1F9", shape="#2F6C93", pale="#FFFFFF", track="#9CC6DE", on="#17305A"),
    "dark": dict(sky0="#131A3F", sky1="#433B7C", ink="#F4F1FF", soft="#C3C4EA", wall="#27336E", wall2="#1E2859",
                 pane="#182047", lit="#FFCB6B", sign="#FF8FA8", glow="0.55", ground="#101635", orb="#EDEBFF",
                 text="#E6EDF3", muted="#9DA7B3", panel="#1E2752", shape="#8FA4F0", pale="#303C7C", track="#5562AC", on="#17204A"),
}


def esc(s: str) -> str:
    return escape(s, {'"': "&quot;"})


def lettering(text: str, x: float, y: float, size: float, fill: str, font: str = "display", track: float = 0) -> str:
    f = LETTERS[font]
    k = size / f["upm"]
    out, cx = [], 0.0
    for ch in text:
        adv, d = f["glyphs"][ch]
        if d:
            out.append(f'<path transform="translate({cx:.0f} 0)" d="{d}"/>')
        cx += adv + track / k
    return f'<g transform="translate({x} {y}) scale({k:.5f} {-k:.5f})" fill="{fill}">{"".join(out)}</g>'


def letter_w(text: str, size: float, font: str = "display") -> float:
    f = LETTERS[font]
    return sum(f["glyphs"][c][0] for c in text) * size / f["upm"]


def text(x, y, s, size, fill, anchor="start", weight=400) -> str:
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{fill}">{esc(s)}</text>'


def rect(x, y, w, h, fill, r=0, extra="") -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'


def svg(w, h, label, body, css="") -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
            f'aria-label="{esc(label)}"><style>text{{font-family:{SANS}}}{css}</style>{body}</svg>\n')


# ── Hero: a hotel with your name on the roof ────────────────────────────────
def hotel(t, x, ground, cols, rows) -> str:
    """Façade standing on y=ground. Lit windows switch on once, then stay on."""
    cw, rh = 34, 34
    w, h = cols * cw + 24, rows * rh + 66
    top = ground - h
    p = [rect(x, top, w, h, t["wall"], 3), rect(x - 6, top - 7, w + 12, 9, t["wall2"], 2)]
    n = 0
    for r in range(rows):
        for c in range(cols):
            wx, wy = x + 19 + c * cw, top + 16 + r * rh
            p.append(rect(wx, wy, 20, 22, t["pane"], 2))
            if (r * 5 + c * 3 + r * c) % 7 in (0, 3, 5):
                p.append(rect(wx, wy, 20, 22, t["lit"], 2, f'class="on" style="animation-delay:{0.25 + (n * 7 % 11) * 0.13:.2f}s"'))
                n += 1
    mid = x + w / 2
    p.append(rect(mid - 34, ground - 46, 68, 7, t["sign"], 2))
    p.append(rect(mid - 22, ground - 39, 21, 39, t["lit"]) + rect(mid + 1, ground - 39, 21, 39, t["lit"]))
    size = 78
    sw = letter_w("Dico", size, "sign")
    for dx in (-sw * 0.3, sw * 0.28):
        p.append(rect(mid + dx - 1.5, top - 34, 3, 30, t["wall2"]))
    sx, sy = mid - sw / 2, top - 26
    if t["glow"] != "0":
        p.append(f'<g filter="url(#glow)" opacity="{t["glow"]}">{lettering("Dico", sx, sy, size, t["sign"], "sign")}</g>')
    p.append(lettering("Dico", sx, sy, size, t["sign"], "sign"))
    return "".join(p)


HERO_CSS = ("@keyframes on{from{opacity:0}to{opacity:1}}.on{animation:on .35s both}"
            "@media(prefers-reduced-motion:reduce){.on{animation:none}}")


def hero(t, dark, mobile) -> str:
    W, H = (420, 520) if mobile else (860, 360)
    g = H - 26
    defs = (f'<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="{t["sky0"]}"/><stop offset="1" stop-color="{t["sky1"]}"/></linearGradient>'
            f'<clipPath id="c"><rect width="{W}" height="{H}" rx="14"/></clipPath>'
            '<filter id="glow" x="-40%" y="-60%" width="180%" height="220%"><feGaussianBlur stdDeviation="7"/></filter></defs>')
    b = [rect(0, 0, W, H, "url(#sky)")]
    if dark:
        for i in range(44):
            sx, sy = (i * 137 + 40) % W, (i * 61 + 14) % int(H * .6)
            if (sy < 160 and sy > 24) if mobile else (30 < sx < 480 and 70 < sy):
                continue
            b.append(f'<circle cx="{sx}" cy="{sy}" r="{0.8 + i % 3 * 0.35:.2f}" fill="#fff" opacity="{0.35 + i % 4 * 0.12:.2f}"/>')
    ox, oy = (372, 46) if mobile else (806, 54)
    if dark:
        b.append(f'<path d="M{ox - 4} {oy - 20}A20 20 0 1 1 {ox - 20} {oy + 6}A17 17 0 0 0 {ox - 4} {oy - 20}z" fill="{t["orb"]}"/>')
    else:
        b.append(f'<circle cx="{ox}" cy="{oy}" r="20" fill="{t["orb"]}"/>')
    # neighbouring blocks, kept low so the hotel stands out
    blocks = [(-34, 74), (52, 50), (330, 92)] if mobile else [(-20, 40), (66, 66), (152, 34), (238, 54), (324, 78), (410, 46), (496, 64), (798, 92)]
    for x, h in blocks:
        b.append(rect(x, g - h, 84, h, t["wall2"], 0, 'opacity=".28"'))
    b.append(hotel(t, 98, g, 6, 4) if mobile else hotel(t, 560, g, 6, 5))
    b.append(rect(0, g, W, 26, t["ground"]))
    x = 26 if mobile else 44
    if mobile:
        b.append(lettering("Chudikang Li", x, 78, 50, t["ink"], track=-.8))
        for i, s in enumerate(["I build AI systems for hotels.", "The model advises, a person decides."]):
            b.append(text(x, 116 + i * 27, s, 19, t["soft"]))
    else:
        b.append(lettering("Chudikang Li", x, 142, 74, t["ink"], track=-1.4))
        for i, s in enumerate(["I build AI systems for hotels.", "The model advises, a person decides."]):
            b.append(text(x + 2, 186 + i * 30, s, 21, t["soft"]))
    return svg(W, H, "Chudikang Li (Dico). I build AI systems for hotels. The model advises, a person decides.",
               defs + f'<g clip-path="url(#c)">{"".join(b)}</g>', HERO_CSS)


# ── H.OS loop: the marker waits at the approval step ────────────────────────
STEPS = ["Sense", "Analyse", "Recommend", "Manager approves", "Execute", "Verify", "Learn"]


def loop(t, dark, mobile) -> str:
    if mobile:
        W, H = 420, 500
        pts = [(120, 60), (300, 60), (300, 185), (300, 310), (300, 435), (120, 435), (120, 247)]
        corners = [(120, 60), (300, 60), (300, 435), (120, 435)]
        stop = 3
    else:
        W, H = 860, 270
        pts = [(100, 80), (300, 80), (500, 80), (720, 80), (720, 200), (410, 200), (100, 200)]
        corners = [(100, 80), (720, 80), (720, 200), (100, 200)]
        stop = 3
    # the marker waits in view, just short of the approval step
    wait = (300, 268) if mobile else (598, 80)
    route = pts[:stop] + [wait] + pts[stop:] + [pts[0]]
    dist = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(route, route[1:])]
    move, pause, total = 72.0, 28.0, sum(dist)
    keys, at = [], 0.0
    for i, (x, y) in enumerate(route):
        keys.append(f"{at:.2f}%{{transform:translate({x}px,{y}px)}}")
        if i == stop:
            at += pause
            keys.append(f"{at:.2f}%{{transform:translate({x}px,{y}px)}}")
        if i < len(dist):
            at += dist[i] / total * move
    css = (f"@keyframes go{{{''.join(keys)}}}.dot{{animation:go 11s linear infinite}}"
           f"@media(prefers-reduced-motion:reduce){{.dot{{animation:none;transform:translate({wait[0]}px,{wait[1]}px)}}}}")
    poly = " ".join(f"{x},{y}" for x, y in corners)
    b = [rect(0, 0, W, H, t["panel"], 14), f'<polygon points="{poly}" fill="none" stroke="{t["track"]}" stroke-width="3"/>']
    chips = []
    for i, ((x, y), s) in enumerate(zip(pts, STEPS)):
        person = i == stop
        size = 19 if person else 18
        w = len(s) * size * .54 + (44 if person else 42)
        h = 56 if person else 42
        chips.append(rect(x - w / 2, y - h / 2, w, h, t["lit"] if person else t["pale"], h / 2))
        chips.append(text(x, y + 6, s, size, t["on"] if person else t["text"], "middle", 700 if person else 500))
    b.append(f'<circle class="dot" r="9" fill="{t["sign"]}"/>')
    b.append("".join(chips))
    return svg(W, H, "H.OS works in a loop: " + ", ".join(STEPS).lower() + ", then sense again.", "".join(b), css)


# ── Project pictures (420 × 150 panel) ──────────────────────────────────────
def line(x1, y1, x2, y2, c, w=3, extra="") -> str:
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {extra}/>'


def circ(x, y, r, c) -> str:
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'


def pic_guard(t):  # a figure that traces back to the facts, and one that does not
    return (rect(50, 35, 120, 80, t["shape"], 6) + text(110, 83, "0.716", 24, t["panel"], "middle", 700)
            + line(170, 58, 248, 50, t["lit"], 4) + rect(250, 28, 120, 42, t["lit"], 21) + text(310, 56, "72%", 21, t["on"], "middle", 700)
            + rect(250, 82, 120, 42, t["pale"], 21) + text(310, 110, "85%", 21, t["muted"], "middle", 700)
            + line(278, 103, 342, 103, t["sign"], 4))


def pic_trace(t):  # nested tool-call spans
    spans = [(50, 320, "shape"), (72, 96, "track"), (178, 130, "lit"), (200, 60, "track"), (318, 52, "sign")]
    return "".join(rect(x, 24 + i * 21, w, 14, t[c], 7) for i, (x, w, c) in enumerate(spans))


def pic_research(t):  # seven sources, one report
    out = []
    for i in range(7):
        y = 21 + i * 18
        out.append(f'<path d="M96 {y}C190 {y} 190 75 280 75" fill="none" stroke="{t["track"]}" stroke-width="2.5"/>' + circ(90, y, 6.5, t["lit"] if i % 3 == 1 else t["shape"]))
    out.append(rect(280, 25, 78, 100, t["pale"], 5) + rect(294, 41, 50, 8, t["sign"], 4))
    out += [rect(294, 61 + i * 14, w, 5, t["track"], 2.5) for i, w in enumerate((50, 42, 50, 30))]
    return "".join(out)


def pic_dataspace(t):  # three participants exchanging data
    a, b, c = (210, 34), (110, 112), (310, 112)
    out = [line(*p, *q, t["track"], 4) for p, q in ((a, b), (b, c), (a, c))]
    out += [circ(*a, 22, t["lit"]), circ(*b, 22, t["shape"]), circ(*c, 22, t["sign"])]
    out += [rect(x - 7, y - 5, 14, 10, t["panel"], 2) for x, y in (a, b, c)]
    return "".join(out)


def pic_rag(t):  # teaching videos become a pre-investment report
    out = [rect(54 + i * 14, 26 + i * 14, 120, 72, t[c], 7, f'stroke="{t["panel"]}" stroke-width="3"') for i, c in enumerate(("track", "lit", "shape"))]
    out.append(f'<path d="M134 74v32l28-16z" fill="{t["panel"]}"/>' + line(218, 80, 262, 80, t["track"], 4))
    out.append(rect(280, 22, 84, 106, t["pale"], 5))
    out += [rect(294 + i * 15, 76 - h, 10, h, t[c], 2) for i, (h, c) in enumerate(((16, "shape"), (28, "shape"), (22, "shape"), (38, "lit")))]
    out += [rect(294, 90 + i * 12, w, 5, t["track"], 2.5) for i, w in enumerate((56, 40))]
    return "".join(out)


def pic_order(t):  # a spoken order and a cup of tea
    wave = "".join(line(82 + i * 15, 64 - h, 82 + i * 15, 64 + h, t["panel"], 5) for i, h in enumerate((6, 14, 22, 11, 18, 8, 13, 5)))
    return (rect(54, 26, 162, 76, t["shape"], 20) + f'<path d="M88 98v28l30-28z" fill="{t["shape"]}"/>' + wave
            + line(328, 12, 316, 48, t["sign"], 6) + f'<path d="M276 46h84l-11 86h-62z" fill="{t["pale"]}"/><path d="M280 74h76l-7 58h-62z" fill="{t["lit"]}"/>'
            + rect(270, 38, 96, 11, t["shape"], 5) + "".join(circ(x, y, 5, t["on"]) for x, y in ((300, 122), (314, 116), (328, 123), (340, 115))))


def pic_usage(t):  # activation, usage and credits
    out = [f'<circle cx="112" cy="75" r="38" fill="none" stroke="{t["pale"]}" stroke-width="16"/>',
           f'<circle cx="112" cy="75" r="38" fill="none" stroke="{t["lit"]}" stroke-width="16" stroke-dasharray="160 300" transform="rotate(-90 112 75)"/>']
    pts = "196,108 232,92 268,97 304,62 340,68 374,34"
    out.append(f'<polyline points="{pts}" fill="none" stroke="{t["shape"]}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>' + circ(374, 34, 8, t["sign"]) + line(196, 126, 374, 126, t["track"], 3))
    return "".join(out)


def pic_score(t):  # six regional rule sets through one engine
    out = []
    for i in range(6):
        x = 60 + i * 60
        out.append(rect(x - 20, 20, 40, 30, t["lit"] if i == 3 else t["shape"], 5) + line(x, 50, x, 78, t["track"], 3))
    out.append(rect(40, 78, 340, 18, t["sign"], 9) + line(210, 96, 210, 112, t["track"], 3) + rect(150, 110, 120, 24, t["pale"], 5) + rect(164, 119, 92, 6, t["track"], 3))
    return "".join(out)


CARDS = {
    "rag": ("Hotel investment assistant", ["Writes pre-investment reports and answers", "follow-up questions. Code computes every figure."], pic_rag),
    "ordering-agent": ("Conversational ordering", ["A LangGraph agent that takes tea orders by voice", "or text, across several rounds of changes."], pic_order),
    "jinkun": ("AI usage dashboard", ["Activation, usage and credit tracking for JinKun,", "Jin Jiang's AI platform for 100,000+ staff."], pic_usage),
    "scoring": ("Performance scoring engine", ["Six provincial regions' scoring rules for", "hotel managers, encoded and checked in code."], pic_score),
    "grounded-guard": ("grounded-guard", ["Rejects an LLM reply when a number in it", "cannot be traced to the source facts."], pic_guard),
    "agent-trace-kit": ("agent-trace-kit", ["Records each agent turn and tool call, with", "optional Prometheus metrics."], pic_trace),
    "tevo-research-agent": ("tevo-research-agent", ["Collects market signals from seven sources and", "turns them into a scored demand report."], pic_research),
    "hk-dataspace": ("HK transport dataspace", ["Three participants share live transport data under", "enforceable policies. Two-person course project."], pic_dataspace),
}


def card(t, title, lines, pic) -> str:
    W, H = 420, 258
    body = (rect(0, 0, W, 150, t["panel"], 12) + pic(t) + lettering(title, 2, 184, 23, t["text"], track=-.2)
            + "".join(text(2, 208 + i * 21, s, 15.5, t["muted"]) for i, s in enumerate(lines)))
    return svg(W, H, f"{title}. {' '.join(lines)}", body)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for f in OUT.glob("*.svg"):
        f.unlink()
    for name, t in THEMES.items():
        dark = name == "dark"
        for suffix, mobile in (("", False), ("-mobile", True)):
            (OUT / f"hero{suffix}-{name}.svg").write_text(hero(t, dark, mobile), encoding="utf-8")
            (OUT / f"loop{suffix}-{name}.svg").write_text(loop(t, dark, mobile), encoding="utf-8")
        for slug, c in CARDS.items():
            (OUT / f"card-{slug}-{name}.svg").write_text(card(t, *c), encoding="utf-8")
    print(f"wrote {len(list(OUT.glob('*.svg')))} files to assets/")


if __name__ == "__main__":
    main()
