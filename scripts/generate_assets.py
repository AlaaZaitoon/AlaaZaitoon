#!/usr/bin/env python3
"""Generate dual-theme static SVGs matching D:\\Projects\\portfolio\\app\\globals.css."""

from pathlib import Path
from xml.etree import ElementTree as ET

OUT_DIR = Path(__file__).resolve().parent.parent / "assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": {
        "bg_start": "#22201e",
        "bg_end": "#2a2724",
        "card": "#2e2a26",
        "text": "#f5f5dc",
        "secondary": "#d2b48c",
        "muted": "#b5a695",
        "accent": "#84a98c",
        "sage": "#a2ad91",
        "gold": "#dfc08a",
        "gold_bg": "#352e22",
        "border": "#3f463d",
        "border_gold": "#5e5035",
        "grid": "#312d29",
    },
    "light": {
        "bg_start": "#f3ebd9",
        "bg_end": "#e5dac9",
        "card": "#faf6ee",
        "text": "#3d2314",
        "secondary": "#6f4e37",
        "muted": "#6b5747",
        "accent": "#3e6249",
        "sage": "#5b7352",
        "gold": "#8c6422",
        "gold_bg": "#f1e6cc",
        "border": "#c9cfc0",
        "border_gold": "#cbb68a",
        "grid": "#e3d9c6",
    },
}

FONT_SANS = "'Segoe UI', 'Inter', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', 'Cascadia Code', Consolas, 'Courier New', monospace"


def write_svg(name: str, content: str) -> None:
    assert "\u2014" not in content and "\u2013" not in content, f"Dash found in {name}"
    ET.fromstring(content)
    path = OUT_DIR / name
    path.write_text(content, encoding="utf-8", newline="\n")
    print(f"OK: {path.name} ({len(content)} bytes)")


def make_hero(mode: str, t: dict) -> str:
    # Keep all left-side text strictly within x=[36..585] so it never touches cards at x=626.
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="202" viewBox="0 0 880 202" role="img" aria-label="Alaa Zaitoon">
  <defs>
    <linearGradient id="bg-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_start']}"/>
      <stop offset="100%" stop-color="{t['bg_end']}"/>
    </linearGradient>
    <radialGradient id="glow-{mode}" cx="86%" cy="22%" r="46%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid-{mode}" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="{t['grid']}" stroke-width="0.6" opacity="0.5"/>
    </pattern>
  </defs>

  <rect x="0.75" y="0.75" width="878.5" height="200.5" rx="16" fill="url(#bg-{mode})" stroke="{t['border']}" stroke-width="1.2"/>
  <rect x="1" y="1" width="878" height="200" rx="16" fill="url(#grid-{mode})" opacity="0.6"/>
  <rect x="1" y="1" width="878" height="200" rx="16" fill="url(#glow-{mode})"/>

  <!-- Left column (max width ~540px, wide gap before cards at x=626) -->
  <rect x="36" y="34" width="24" height="2.5" rx="1.25" fill="{t['accent']}"/>
  <text x="68" y="39" fill="{t['accent']}" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="2">HORUS UNIVERSITY &#xB7; EGYPT</text>

  <text x="36" y="92" fill="{t['text']}" font-family="{FONT_SANS}" font-size="42" font-weight="700" letter-spacing="-0.6">Alaa Zaitoon</text>
  <text x="36" y="122" fill="{t['secondary']}" font-family="{FONT_SANS}" font-size="16" font-weight="500">AI &amp; Intelligent Systems student</text>
  <text x="36" y="146" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="12">Python &#xB7; FastAPI &#xB7; PostgreSQL &#xB7; Next.js &#xB7; Flutter</text>

  <!-- Right metric cards -->
  <g transform="translate(626, 36)">
    <rect x="0" y="0" width="218" height="44" rx="10" fill="{t['gold_bg']}" stroke="{t['border_gold']}" stroke-width="1"/>
    <text x="16" y="27" fill="{t['gold']}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700">2x #1 IN DEPT</text>
    <text x="202" y="27" text-anchor="end" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="11">2025, 2026</text>

    <rect x="0" y="56" width="103" height="52" rx="10" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="51.5" y="80" text-anchor="middle" fill="{t['text']}" font-family="{FONT_SANS}" font-size="19" font-weight="700">3.78</text>
    <text x="51.5" y="98" text-anchor="middle" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10">GPA</text>

    <rect x="115" y="56" width="103" height="52" rx="10" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="166.5" y="80" text-anchor="middle" fill="{t['accent']}" font-family="{FONT_SANS}" font-size="19" font-weight="700">7</text>
    <text x="166.5" y="98" text-anchor="middle" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10">LIVE APPS</text>
  </g>

  <line x1="36" y1="168" x2="844" y2="168" stroke="{t['border']}" stroke-width="1"/>
  <text x="36" y="187" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10.5">contact.alaazaitoon@gmail.com</text>
  <text x="844" y="187" text-anchor="end" fill="{t['secondary']}" font-family="{FONT_MONO}" font-size="10.5">alaa-zaitoon.vercel.app</text>
</svg>
'''


def make_honors(mode: str, t: dict) -> str:
    # Short labels so every card keeps >= 24px right padding.
    items = [
        ("JUL 2026", "#1 in Department", "Year 2 &#xB7; Horus Univ.", t["gold"], t["border_gold"]),
        ("AUG 2026", "ITI Training", "Flutter, Firebase &amp; GenAI", t["accent"], t["border"]),
        ("JUL 2025", "#1 in Department", "Year 1 &#xB7; Horus Univ.", t["gold"], t["border_gold"]),
        ("OCT 2024", "BEDO Tech Visit", "Robotics &amp; industry", t["sage"], t["border"]),
    ]
    cards = []
    for idx, (date, title, sub, accent_c, border_c) in enumerate(items):
        x = 18 + idx * 213
        cards.append(f'''  <g transform="translate({x}, 16)">
    <rect x="0" y="0" width="201" height="82" rx="11" fill="{t['card']}" stroke="{border_c}" stroke-width="1"/>
    <rect x="0" y="14" width="3" height="54" rx="1.5" fill="{accent_c}"/>
    <text x="16" y="26" fill="{accent_c}" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="1.0">{date}</text>
    <text x="16" y="47" fill="{t['text']}" font-family="{FONT_SANS}" font-size="13" font-weight="700">{title}</text>
    <text x="16" y="65" fill="{t['muted']}" font-family="{FONT_SANS}" font-size="11">{sub}</text>
  </g>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="114" viewBox="0 0 880 114" role="img" aria-label="Honors and Training">
  <rect x="0.75" y="0.75" width="878.5" height="112.5" rx="14" fill="{t['bg_start']}" stroke="{t['border']}" stroke-width="1"/>
{chr(10).join(cards)}
</svg>
'''


def make_divider(mode: str, t: dict) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="16" viewBox="0 0 880 16" role="presentation">
  <line x1="0" y1="8" x2="426" y2="8" stroke="{t['border']}" stroke-width="1"/>
  <polygon points="440,3 445,8 440,13 435,8" fill="none" stroke="{t['accent']}" stroke-width="1.3"/>
  <line x1="454" y1="8" x2="880" y2="8" stroke="{t['border']}" stroke-width="1"/>
</svg>
'''


def main() -> None:
    for mode, tokens in THEMES.items():
        write_svg(f"hero-{mode}.svg", make_hero(mode, tokens))
        write_svg(f"honors-{mode}.svg", make_honors(mode, tokens))
        write_svg(f"divider-{mode}.svg", make_divider(mode, tokens))


if __name__ == "__main__":
    main()
