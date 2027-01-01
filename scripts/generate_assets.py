#!/usr/bin/env python3
"""Generate static dual-theme editorial SVGs matching D:\\Projects\\portfolio\\app\\globals.css."""

from pathlib import Path
from xml.etree import ElementTree as ET

OUT_DIR = Path(__file__).resolve().parent.parent / "assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": {
        "bg_start": "#22201e",
        "bg_end": "#2a2724",
        "card": "#2e2a26",
        "card_alt": "#342f2a",
        "text": "#f5f5dc",
        "secondary": "#d2b48c",
        "muted": "#b5a695",
        "accent": "#84a98c",
        "accent_fg": "#141815",
        "sage": "#a2ad91",
        "clay": "#c89c8c",
        "gold": "#dfc08a",
        "gold_bg": "#362f23",
        "border": "#3f463d",
        "border_gold": "#5e5035",
        "grid": "#312d29",
    },
    "light": {
        "bg_start": "#f3ebd9",
        "bg_end": "#e5dac9",
        "card": "#faf6ee",
        "card_alt": "#ebe2ce",
        "text": "#3d2314",
        "secondary": "#6f4e37",
        "muted": "#6b5747",
        "accent": "#3e6249",
        "accent_fg": "#ffffff",
        "sage": "#5b7352",
        "clay": "#a97968",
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
    ET.fromstring(content)  # validate well-formed XML
    path = OUT_DIR / name
    path.write_text(content, encoding="utf-8", newline="\n")
    print(f"OK: {path.name} ({len(content)} bytes)")


def make_hero(mode: str, t: dict) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="226" viewBox="0 0 880 226" role="img" aria-label="Alaa Zaitoon - AI and Intelligent Systems Student">
  <defs>
    <linearGradient id="bg-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_start']}"/>
      <stop offset="100%" stop-color="{t['bg_end']}"/>
    </linearGradient>
    <radialGradient id="glow-{mode}" cx="85%" cy="18%" r="48%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow2-{mode}" cx="15%" cy="85%" r="42%">
      <stop offset="0%" stop-color="{t['gold']}" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="{t['gold']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid-{mode}" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="{t['grid']}" stroke-width="0.7" opacity="0.55"/>
    </pattern>
  </defs>

  <rect x="0.75" y="0.75" width="878.5" height="224.5" rx="16" fill="url(#bg-{mode})" stroke="{t['border']}" stroke-width="1.2"/>
  <rect x="1" y="1" width="878" height="224" rx="16" fill="url(#grid-{mode})" opacity="0.7"/>
  <rect x="1" y="1" width="878" height="224" rx="16" fill="url(#glow-{mode})"/>
  <rect x="1" y="1" width="878" height="224" rx="16" fill="url(#glow2-{mode})"/>

  <!-- Top sage accent hairline -->
  <rect x="36" y="30" width="28" height="2.5" rx="1.25" fill="{t['accent']}"/>
  <text x="74" y="35" fill="{t['accent']}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" letter-spacing="2.2">HORUS UNIVERSITY &#xB7; EGYPT &#xB7; PORTFOLIO</text>

  <!-- Main identity -->
  <text x="36" y="88" fill="{t['text']}" font-family="{FONT_SANS}" font-size="42" font-weight="700" letter-spacing="-0.8">Alaa Zaitoon</text>
  <text x="36" y="116" fill="{t['secondary']}" font-family="{FONT_SANS}" font-size="16" font-weight="500">AI &amp; Intelligent Systems Student &#x2014; ML Benchmarks, Algorithms &amp; Full-Stack APIs</text>
  <text x="36" y="140" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="12">Alaa Abdelmagid Mohamed Zaitoon &#xB7; Python &#xB7; FastAPI &#xB7; PostgreSQL &#xB7; Next.js &#xB7; Flutter</text>

  <!-- Right-side compact metric cards -->
  <g transform="translate(620, 42)">
    <rect x="0" y="0" width="224" height="44" rx="10" fill="{t['gold_bg']}" stroke="{t['border_gold']}" stroke-width="1"/>
    <text x="16" y="27" fill="{t['gold']}" font-family="{FONT_MONO}" font-size="13" font-weight="700">2&#xD7; #1 IN DEPT</text>
    <text x="208" y="27" text-anchor="end" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="11">2025 &amp; 2026</text>

    <rect x="0" y="56" width="106" height="48" rx="10" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="53" y="79" text-anchor="middle" fill="{t['text']}" font-family="{FONT_SANS}" font-size="18" font-weight="700">3.78</text>
    <text x="53" y="96" text-anchor="middle" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10">GPA / 4.00</text>

    <rect x="118" y="56" width="106" height="48" rx="10" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="171" y="79" text-anchor="middle" fill="{t['accent']}" font-family="{FONT_SANS}" font-size="18" font-weight="700">7+</text>
    <text x="171" y="96" text-anchor="middle" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10">SHIPPED APPS</text>
  </g>

  <!-- Bottom rule & chapter ticker -->
  <line x1="36" y1="176" x2="844" y2="176" stroke="{t['border']}" stroke-width="1"/>
  <circle cx="42" cy="197" r="3.5" fill="{t['accent']}"/>
  <text x="54" y="201" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="11" letter-spacing="1.2">01 ABOUT &#xB7; 02 PROJECTS &#xB7; 03 HONORS &#xB7; 04 SKILLS &#xB7; 05 EDUCATION &#xB7; 06 ACTIVITY</text>
  <text x="844" y="201" text-anchor="end" fill="{t['secondary']}" font-family="{FONT_MONO}" font-size="11">alaa-zaitoon.vercel.app</text>
</svg>
'''


def make_honors(mode: str, t: dict) -> str:
    items = [
        ("JUL 2026", "#1 in Department &#x2014; Year 2", "Horus University &#xB7; Intelligent Systems", t["gold"], t["border_gold"]),
        ("AUG 2026", "ITI Summer Training", "Flutter, Dart, Firebase &amp; GenAI", t["accent"], t["border"]),
        ("JUL 2025", "#1 in Department &#x2014; Year 1", "Horus University &#xB7; Intelligent Systems", t["gold"], t["border_gold"]),
        ("OCT 2024", "BEDO Technical Visit", "Robotics &amp; Modern Tech Readiness", t["sage"], t["border"]),
    ]
    cards = []
    for idx, (date, title, sub, accent_c, border_c) in enumerate(items):
        x = 18 + idx * 213
        cards.append(f'''  <g transform="translate({x}, 18)">
    <rect x="0" y="0" width="201" height="86" rx="11" fill="{t['card']}" stroke="{border_c}" stroke-width="1"/>
    <rect x="0" y="14" width="3" height="58" rx="1.5" fill="{accent_c}"/>
    <text x="14" y="26" fill="{accent_c}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.1">{date}</text>
    <text x="14" y="48" fill="{t['text']}" font-family="{FONT_SANS}" font-size="12.5" font-weight="700">{title}</text>
    <text x="14" y="68" fill="{t['muted']}" font-family="{FONT_SANS}" font-size="10.8">{sub}</text>
  </g>''')
    body = "\n".join(cards)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="122" viewBox="0 0 880 122" role="img" aria-label="Honors and Training Highlights">
  <rect x="0.75" y="0.75" width="878.5" height="120.5" rx="14" fill="{t['bg_start']}" stroke="{t['border']}" stroke-width="1"/>
{body}
</svg>
'''


def make_divider(mode: str, t: dict) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="18" viewBox="0 0 880 18" role="presentation">
  <line x1="0" y1="9" x2="424" y2="9" stroke="{t['border']}" stroke-width="1"/>
  <polygon points="440,3 446,9 440,15 434,9" fill="none" stroke="{t['accent']}" stroke-width="1.4"/>
  <line x1="456" y1="9" x2="880" y2="9" stroke="{t['border']}" stroke-width="1"/>
</svg>
'''


def make_footer(mode: str, t: dict) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="54" viewBox="0 0 880 54" role="img" aria-label="Alaa Zaitoon Portfolio Footer">
  <rect x="0.75" y="0.75" width="878.5" height="52.5" rx="12" fill="{t['bg_start']}" stroke="{t['border']}" stroke-width="1"/>
  <circle cx="28" cy="27" r="3.5" fill="{t['accent']}"/>
  <text x="42" y="31" fill="{t['secondary']}" font-family="{FONT_MONO}" font-size="11.5">Alaa Zaitoon &#xB7; AI &amp; Intelligent Systems &#xB7; Egypt</text>
  <text x="852" y="31" text-anchor="end" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="11.5">contact.alaazaitoon@gmail.com &#xB7; alaa-zaitoon.vercel.app</text>
</svg>
'''


def main() -> None:
    for mode, tokens in THEMES.items():
        write_svg(f"hero-{mode}.svg", make_hero(mode, tokens))
        write_svg(f"honors-{mode}.svg", make_honors(mode, tokens))
        write_svg(f"divider-{mode}.svg", make_divider(mode, tokens))
        write_svg(f"footer-{mode}.svg", make_footer(mode, tokens))


if __name__ == "__main__":
    main()
