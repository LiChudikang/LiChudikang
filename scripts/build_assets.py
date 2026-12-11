#!/usr/bin/env python3
"""Generate the SVG assets for the GitHub profile README.

Minimal, monochrome, theme-aware: every asset is written in a dark and a
light variant (`*-dark.svg`, `*-light.svg`) with a transparent background so
it sits natively on GitHub's own page colour.

Run:  python3 scripts/build_assets.py      (stdlib only)
"""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)

THEMES = {
    "dark": dict(fg="#E6EDF3", muted="#8B949E", faint="#6E7681", line="#30363D", dot="#30363D", live="#3FB950"),
    "light": dict(fg="#1F2328", muted="#59636E", faint="#818B98", line="#D1D9E0", dot="#D1D9E0", live="#1A7F37"),
}

SANS = "-apple-system, BlinkMacSystemFont, 'Inter', 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'JetBrains Mono', Menlo, Consolas, monospace"
STYLE = f".s{{font-family:{SANS};}} .m{{font-family:{MONO};}}"


def esc(s: str) -> str:
    return escape(s, {'"': "&quot;"})


def svg(w: int, h: int, label: str, body: str, extra_style: str = "") -> str:
    return (
        f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" '
        f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(label)}">\n'
        f"<style>{STYLE}{extra_style}</style>\n{body}\n</svg>\n"
    )


def write(name: str, content: str) -> None:
    (OUT / name).write_text(content, encoding="utf-8")


def text_w(s: str, size: float, k: float = 0.56) -> float:
    return len(s) * size * k


# ── Hero ────────────────────────────────────────────────────────────────────
def hero(t: dict, theme: str) -> str:
    W, H = 880, 230
    # dot matrix on the right with a slow travelling highlight
    dots = []
    x0, y0, cols, rows, step = 600, 34, 24, 11, 11
    for r in range(rows):
        for c in range(cols):
            dots.append(f'<circle cx="{x0 + c * step}" cy="{y0 + r * step}" r="1.1"/>')
    dots_s = "".join(dots)
    meta = ["CUHK-Shenzhen CSE ’26", "Jin Jiang Hotels", "Tévo Intelligence"]
    sep = f'<tspan fill="{t["line"]}" xml:space="preserve">   /   </tspan>'
    meta_s = [f'<text x="2" y="193" font-size="12.5" fill="{t["muted"]}" class="s">' + sep.join(esc(m) for m in meta) + "</text>"]
    eyebrow = "AI SYSTEMS ENGINEER — SHENZHEN"
    mx = 2 + len(eyebrow) * (11 * 0.6 + 2.2) + 26
    body = f"""
<defs>
  <radialGradient id="hl" cx="660" cy="90" r="120" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
    <animate attributeName="cx" values="660;820;720;660" dur="18s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.4;0.7;1" keySplines=".45 0 .55 1;.45 0 .55 1;.45 0 .55 1"/>
    <animate attributeName="cy" values="90;120;150;90" dur="18s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.4;0.7;1" keySplines=".45 0 .55 1;.45 0 .55 1;.45 0 .55 1"/>
  </radialGradient>
  <mask id="mk"><rect x="560" y="0" width="320" height="{H}" fill="url(#hl)"/></mask>
  <linearGradient id="fade" x1="560" y1="0" x2="880" y2="0" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.35" stop-color="#fff"/><stop offset="1" stop-color="#fff"/>
  </linearGradient>
  <mask id="edge"><rect x="560" y="0" width="320" height="{H}" fill="url(#fade)"/></mask>
</defs>
<g mask="url(#edge)">
  <g fill="{t["dot"]}">{dots_s}</g>
  <g fill="{t["fg"]}" opacity="0.55" mask="url(#mk)">{dots_s}</g>
</g>

<text x="2" y="52" font-size="11" letter-spacing="2.2" fill="{t["faint"]}" class="m">{eyebrow}</text>
<text x="0" y="106" font-size="46" font-weight="600" letter-spacing="-1.6" fill="{t["fg"]}" class="s">Chudikang Li</text>
<text x="{text_w('Chudikang Li', 46, 0.5) + 6:.0f}" y="106" font-size="46" font-weight="300" letter-spacing="-1.6" fill="{t["faint"]}" class="s">Dico</text>
<text x="2" y="144" font-size="16" fill="{t["muted"]}" class="s">Building grounded, human-in-the-loop AI systems that run in production.</text>
{"".join(meta_s)}
<g transform="translate({mx:.0f},0)">
  <circle cx="3" cy="48" r="3" fill="{t["live"]}"><animate attributeName="opacity" values="1;0.35;1" dur="3s" repeatCount="indefinite"/></circle>
  <text x="13" y="52" font-size="11" letter-spacing="1" fill="{t["muted"]}" class="m">APPLYING MSc CS/AI · HK</text>
</g>
"""
    return svg(W, H, "Chudikang Li (Dico) — AI Systems Engineer", body)


# ── Metrics ─────────────────────────────────────────────────────────────────
def metrics(t: dict, theme: str) -> str:
    W, H = 880, 104
    items = [
        ("100K+", "frontline staff served", "JinKun · Jin Jiang Hotels"),
        ("5,700+", "documents in production RAG", "130+ paying users"),
        ("Live", "hotel operations AI pilot", "H.OS · Wyndham Garden"),
        ("4", "open-source repositories", "agents · guardrails · EDC"),
    ]
    cw = W / 4
    parts = [f'<line x1="0" y1="0.5" x2="{W}" y2="0.5" stroke="{t["line"]}"/>',
             f'<line x1="0" y1="{H - 0.5}" x2="{W}" y2="{H - 0.5}" stroke="{t["line"]}"/>']
    for i, (n, label, sub) in enumerate(items):
        x = i * cw + (2 if i == 0 else 24)
        if i:
            parts.append(f'<line x1="{i * cw}" y1="22" x2="{i * cw}" y2="{H - 22}" stroke="{t["line"]}"/>')
        parts.append(f'<text x="{x}" y="50" font-size="28" font-weight="500" letter-spacing="-0.8" fill="{t["fg"]}" class="s">{esc(n)}</text>')
        parts.append(f'<text x="{x}" y="72" font-size="12.5" fill="{t["muted"]}" class="s">{esc(label)}</text>')
        parts.append(f'<text x="{x}" y="88" font-size="10.5" fill="{t["faint"]}" class="m">{esc(sub)}</text>')
    return svg(W, H, "Impact: 100K+ staff served, 5,700+ docs in production RAG, live H.OS pilot, 4 open-source repos", "\n".join(parts))


# ── Section header ──────────────────────────────────────────────────────────
def section(t: dict, theme: str, idx: str, title: str) -> str:
    W, H = 880, 40
    tx = 34
    end = tx + text_w(title, 15, 0.55) + 16
    body = f"""
<text x="0" y="26" font-size="11" letter-spacing="1" fill="{t["faint"]}" class="m">{idx}</text>
<text x="{tx}" y="26" font-size="15" font-weight="600" letter-spacing="-0.1" fill="{t["fg"]}" class="s">{esc(title)}</text>
<line x1="{end:.0f}" y1="21.5" x2="{W}" y2="21.5" stroke="{t["line"]}"/>"""
    return svg(W, H, title, body)


# ── Project cards ───────────────────────────────────────────────────────────
def wrap(text: str, n: int) -> list[str]:
    out, cur = [], ""
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return out + ([cur] if cur else [])


def card(t: dict, theme: str, *, label: str, title: str, lang: str, desc: str, tags: list[str], link: bool) -> str:
    W, H = 434, 204
    lines = wrap(desc, 56)[:3]
    d = "".join(f'<text x="24" y="{104 + i * 20}" font-size="13" fill="{t["muted"]}" class="s">{esc(l)}</text>' for i, l in enumerate(lines))
    arrow = ""
    lang_x = W - 24
    if link:
        arrow = f'<text x="{W - 24}" y="37" text-anchor="end" font-size="13" fill="{t["muted"]}" class="s">↗</text>'
        lang_x = W - 44
    body = f"""
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="10" stroke="{t["line"]}"/>
<text x="24" y="36" font-size="10.5" letter-spacing="1.4" fill="{t["faint"]}" class="m">{esc(label)}</text>
<text x="{lang_x}" y="36" text-anchor="end" font-size="11" fill="{t["faint"]}" class="m">{esc(lang)}</text>
<text x="24" y="72" font-size="17" font-weight="600" letter-spacing="-0.3" fill="{t["fg"]}" class="s">{esc(title)}</text>
{arrow}
{d}
<line x1="24" y1="{H - 44}" x2="{W - 24}" y2="{H - 44}" stroke="{t["line"]}" stroke-dasharray="2 3"/>
<text x="24" y="{H - 22}" font-size="11" fill="{t["faint"]}" class="m" xml:space="preserve">{esc("   ·   ".join(tags))}</text>"""
    return svg(W, H, f"{title} — {desc}", body)


# ── Stack ───────────────────────────────────────────────────────────────────
def stack(t: dict, theme: str) -> str:
    W = 880
    cols = [
        ("LANGUAGES", ["Python", "TypeScript", "Java", "SQL"]),
        ("AI / LLM", ["Claude API", "LangGraph", "Pydantic AI", "RAGFlow"]),
        ("PRODUCT", ["FastAPI", "React / Next.js", "Vue 3", "WeChat Mini Program"]),
        ("INFRA / DATA", ["PostgreSQL · Supabase", "Redis · SQLite", "Docker · Kubernetes", "Terraform · Actions"]),
    ]
    H = 30 + 4 * 24 + 8
    cw = W / 4
    parts = []
    for i, (head, items) in enumerate(cols):
        x = i * cw + 2
        parts.append(f'<text x="{x}" y="16" font-size="10.5" letter-spacing="1.4" fill="{t["faint"]}" class="m">{head}</text>')
        for j, it in enumerate(items):
            parts.append(f'<text x="{x}" y="{46 + j * 24}" font-size="13.5" fill="{t["fg"]}" class="s">{esc(it)}</text>')
    return svg(W, H, "Tech stack", "\n".join(parts))


# ── Build ───────────────────────────────────────────────────────────────────
CARDS = {
    "grounded-guard": dict(label="OPEN SOURCE", title="grounded-guard", lang="Python", link=True,
        desc="Zero-dependency verifier that requires every number in an LLM reply to trace back to its source facts. Distilled from production.",
        tags=["LLM guardrails", "zero-deps", "pytest CI"]),
    "agent-trace-kit": dict(label="OPEN SOURCE", title="agent-trace-kit", lang="Python", link=True,
        desc="Framework-agnostic turn and tool-call tracer for AI agents, with bounded session memory and optional Prometheus telemetry.",
        tags=["observability", "LangGraph", "Prometheus"]),
    "tevo-research-agent": dict(label="OPEN SOURCE", title="tevo-research-agent", lang="Python", link=True,
        desc="Market-research agent that gathers signals from seven platforms and turns them into scored, structured demand reports.",
        tags=["agents", "Claude API", "Supabase"]),
    "hk-dataspace": dict(label="RESEARCH · CSC4240", title="HK Federated Dataspace", lang="Java", link=True,
        desc="Federated Hong Kong transport dataspace on Eclipse EDC — ODRL policies, verifiable credentials, Kubernetes deployment.",
        tags=["Eclipse EDC", "ODRL", "Kubernetes"]),
    "hos": dict(label="PRODUCTION", title="H.OS — Hotel Operations AI", lang="Python", link=False,
        desc="Pricing recommendations, task dispatch and grounded owner Q&A. Human-in-the-loop by design: AI advises, humans decide.",
        tags=["live pilot", "FastAPI", "Pydantic AI"]),
    "jinkun": dict(label="PRODUCTION", title="JinKun — Performance Suite", lang="TypeScript", link=False,
        desc="AI-assisted points dashboard and regional performance accounting deployed across Jin Jiang Hotels' frontline.",
        tags=["100K+ staff", "React", "Node.js"]),
    "rag": dict(label="PRODUCTION", title="Hotel Investment RAG", lang="Python", link=False,
        desc="Retrieval assistant over 5,700+ investment and hospitality documents, pairing deterministic finance with LLM synthesis.",
        tags=["130+ paying users", "RAGFlow", "vector search"]),
    "ordering-agent": dict(label="PRODUCTION · CSC4100", title="Conversational Ordering Agent", lang="Python", link=False,
        desc="Multi-turn voice ordering agent on LangGraph with tool-calling state management and live kitchen dashboards.",
        tags=["LangGraph", "STT / TTS", "Vue 3"]),
}


def main() -> None:
    for f in OUT.glob("*.svg"):
        f.unlink()
    for theme, t in THEMES.items():
        write(f"hero-{theme}.svg", hero(t, theme))
        write(f"metrics-{theme}.svg", metrics(t, theme))
        write(f"stack-{theme}.svg", stack(t, theme))
        for slug, idx, title in [("oss", "01", "Open source & research"),
                                 ("prod", "02", "Production systems"),
                                 ("stack", "03", "Stack")]:
            write(f"section-{slug}-{theme}.svg", section(t, theme, idx, title))
        for slug, c in CARDS.items():
            write(f"card-{slug}-{theme}.svg", card(t, theme, **c))
    print(f"wrote {len(list(OUT.glob('*.svg')))} files to assets/")


if __name__ == "__main__":
    main()
