#!/usr/bin/env python3
"""Generate animated dual-theme static SVGs matching D:\\Projects\\portfolio\\app\\globals.css.

Uses pure SMIL <animate>/<animateTransform> so animations run smoothly inside
GitHub's <img> camo proxy with zero JavaScript and zero external dependencies.
"""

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
        "sheen": "#f5f5dc",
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
        "sheen": "#ffffff",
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
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="202" viewBox="0 0 880 202" role="img" aria-label="Alaa Zaitoon">
  <defs>
    <linearGradient id="bg-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_start']}"/>
      <stop offset="100%" stop-color="{t['bg_end']}"/>
    </linearGradient>
    <radialGradient id="glow-a-{mode}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow-b-{mode}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['gold']}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{t['gold']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="sheen-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['sheen']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['sheen']}" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="{t['sheen']}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="grid-{mode}" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="{t['grid']}" stroke-width="0.6" opacity="0.5"/>
    </pattern>
    <clipPath id="hero-clip-{mode}">
      <rect x="1" y="1" width="878" height="200" rx="15.5"/>
    </clipPath>
    <clipPath id="gold-pill-clip-{mode}">
      <rect x="0" y="0" width="218" height="44" rx="10"/>
    </clipPath>
  </defs>

  <rect x="0.75" y="0.75" width="878.5" height="200.5" rx="16" fill="url(#bg-{mode})" stroke="{t['border']}" stroke-width="1.2"/>

  <g clip-path="url(#hero-clip-{mode})">
    <rect x="1" y="1" width="878" height="200" fill="url(#grid-{mode})" opacity="0.65"/>

    <!-- Breathing & slowly drifting ambient glow orbs -->
    <circle cx="760" cy="40" r="210" fill="url(#glow-a-{mode})">
      <animate attributeName="cx" values="760;720;790;760" dur="14s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="40;75;30;40" dur="14s" repeatCount="indefinite"/>
      <animate attributeName="r" values="200;235;200" dur="9s" repeatCount="indefinite"/>
    </circle>
    <circle cx="140" cy="175" r="185" fill="url(#glow-b-{mode})">
      <animate attributeName="cx" values="140;210;120;140" dur="16s" repeatCount="indefinite"/>
      <animate attributeName="r" values="175;210;175" dur="11s" repeatCount="indefinite"/>
    </circle>

    <!-- Diagonal glass light sheen gliding across banner -->
    <g transform="rotate(18 440 100)">
      <rect x="-260" y="-120" width="170" height="460" fill="url(#sheen-{mode})">
        <animate attributeName="x" values="-280;1120;1120" keyTimes="0;0.42;1" dur="8.5s" repeatCount="indefinite"/>
      </rect>
    </g>

    <!-- Subtle drifting constellation particles -->
    <circle cx="520" cy="48" r="2" fill="{t['accent']}" opacity="0.45">
      <animate attributeName="cy" values="48;36;48" dur="5.5s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.2;0.65;0.2" dur="5.5s" repeatCount="indefinite"/>
    </circle>
    <circle cx="576" cy="134" r="1.6" fill="{t['gold']}" opacity="0.4">
      <animate attributeName="cy" values="134;120;134" dur="6.8s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.15;0.55;0.15" dur="6.8s" repeatCount="indefinite"/>
    </circle>
    <circle cx="496" cy="152" r="1.8" fill="{t['sage']}" opacity="0.35">
      <animate attributeName="cy" values="152;140;152" dur="4.9s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.15;0.5;0.15" dur="4.9s" repeatCount="indefinite"/>
    </circle>
  </g>

  <!-- Live pulsing status dot + kicker -->
  <circle cx="42" cy="35" r="3.5" fill="{t['accent']}">
    <animate attributeName="opacity" values="1;0.45;1" dur="2.6s" repeatCount="indefinite"/>
  </circle>
  <circle cx="42" cy="35" r="3.5" fill="none" stroke="{t['accent']}" stroke-width="1.2">
    <animate attributeName="r" values="3.5;10;10" keyTimes="0;0.75;1" dur="2.6s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.7;0;0" keyTimes="0;0.75;1" dur="2.6s" repeatCount="indefinite"/>
  </circle>
  <text x="58" y="39" fill="{t['accent']}" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="2">HORUS UNIVERSITY &#xB7; EGYPT</text>

  <!-- Left column text (max width ~540px, clear of metric cards at x=626) -->
  <text x="36" y="92" fill="{t['text']}" font-family="{FONT_SANS}" font-size="42" font-weight="700" letter-spacing="-0.6">Alaa Zaitoon</text>
  <text x="36" y="122" fill="{t['secondary']}" font-family="{FONT_SANS}" font-size="16" font-weight="500">AI &amp; Intelligent Systems student</text>
  <!-- Blinking cursor -->
  <rect x="275" y="109" width="2.2" height="16" rx="1" fill="{t['accent']}">
    <animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.48;0.5;1" dur="1.15s" repeatCount="indefinite"/>
  </rect>
  <text x="36" y="146" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="12">Python &#xB7; FastAPI &#xB7; PostgreSQL &#xB7; Next.js &#xB7; Flutter</text>

  <!-- Right metric cards with honor-gold shimmer -->
  <g transform="translate(626, 36)">
    <g clip-path="url(#gold-pill-clip-{mode})">
      <rect x="0" y="0" width="218" height="44" rx="10" fill="{t['gold_bg']}"/>
      <rect x="-80" y="0" width="60" height="44" fill="url(#sheen-{mode})">
        <animate attributeName="x" values="-80;260;260" keyTimes="0;0.38;1" dur="5.2s" repeatCount="indefinite"/>
      </rect>
    </g>
    <rect x="0" y="0" width="218" height="44" rx="10" fill="none" stroke="{t['border_gold']}" stroke-width="1"/>
    <text x="16" y="27" fill="{t['gold']}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700">2x #1 IN DEPT</text>
    <text x="202" y="27" text-anchor="end" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="11">2025, 2026</text>

    <rect x="0" y="56" width="103" height="52" rx="10" fill="{t['card']}" stroke="{t['border']}" stroke-width="1">
      <animate attributeName="stroke-opacity" values="0.7;1;0.7" dur="4.2s" repeatCount="indefinite"/>
    </rect>
    <text x="51.5" y="80" text-anchor="middle" fill="{t['text']}" font-family="{FONT_SANS}" font-size="19" font-weight="700">3.78</text>
    <text x="51.5" y="98" text-anchor="middle" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10">GPA</text>

    <rect x="115" y="56" width="103" height="52" rx="10" fill="{t['card']}" stroke="{t['border']}" stroke-width="1">
      <animate attributeName="stroke-opacity" values="0.7;1;0.7" dur="4.2s" begin="1.1s" repeatCount="indefinite"/>
    </rect>
    <text x="166.5" y="80" text-anchor="middle" fill="{t['accent']}" font-family="{FONT_SANS}" font-size="19" font-weight="700">7</text>
    <text x="166.5" y="98" text-anchor="middle" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10">LIVE APPS</text>
  </g>

  <line x1="36" y1="168" x2="844" y2="168" stroke="{t['border']}" stroke-width="1"/>
  <!-- Travelling dot along bottom hairline -->
  <circle cx="36" cy="168" r="2.2" fill="{t['accent']}" opacity="0.85">
    <animate attributeName="cx" values="36;844;36" dur="9s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0;0.9;0.9;0;0.9;0" keyTimes="0;0.1;0.45;0.5;0.6;1" dur="9s" repeatCount="indefinite"/>
  </circle>
  <text x="36" y="187" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10.5">contact.alaazaitoon@gmail.com</text>
  <text x="844" y="187" text-anchor="end" fill="{t['secondary']}" font-family="{FONT_MONO}" font-size="10.5">alaa-zaitoon.vercel.app</text>
</svg>
'''


def make_honors(mode: str, t: dict) -> str:
    items = [
        ("JUL 2026", "#1 in Department", "Year 2 &#xB7; Horus Univ.", t["gold"], t["border_gold"]),
        ("AUG 2026", "ITI Training", "Flutter, Firebase &amp; GenAI", t["accent"], t["border"]),
        ("JUL 2025", "#1 in Department", "Year 1 &#xB7; Horus Univ.", t["gold"], t["border_gold"]),
        ("OCT 2024", "BEDO Tech Visit", "Robotics &amp; industry", t["sage"], t["border"]),
    ]
    cards = []
    for idx, (date, title, sub, accent_c, border_c) in enumerate(items):
        x = 18 + idx * 213
        delay = idx * 1.1
        cards.append(f'''  <g transform="translate({x}, 16)">
    <rect x="0" y="0" width="201" height="82" rx="11" fill="{t['card']}" stroke="{border_c}" stroke-width="1">
      <animate attributeName="stroke-opacity" values="0.65;1;0.65" dur="4.4s" begin="{delay:.1f}s" repeatCount="indefinite"/>
    </rect>
    <rect x="0" y="14" width="3" height="54" rx="1.5" fill="{accent_c}">
      <animate attributeName="opacity" values="0.5;1;0.5" dur="4.4s" begin="{delay:.1f}s" repeatCount="indefinite"/>
    </rect>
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
  <polygon points="440,3 445,8 440,13 435,8" fill="none" stroke="{t['accent']}" stroke-width="1.3">
    <animateTransform attributeName="transform" type="rotate" values="0 440 8;90 440 8;180 440 8;270 440 8;360 440 8" dur="10s" repeatCount="indefinite"/>
  </polygon>
  <line x1="454" y1="8" x2="880" y2="8" stroke="{t['border']}" stroke-width="1"/>
  <circle cx="0" cy="8" r="2" fill="{t['accent']}" opacity="0.8">
    <animate attributeName="cx" values="0;426;454;880" keyTimes="0;0.48;0.52;1" dur="7s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0;0.85;0;0.85;0" keyTimes="0;0.25;0.5;0.75;1" dur="7s" repeatCount="indefinite"/>
  </circle>
</svg>
'''


def main() -> None:
    for mode, tokens in THEMES.items():
        write_svg(f"hero-{mode}.svg", make_hero(mode, tokens))
        write_svg(f"honors-{mode}.svg", make_honors(mode, tokens))
        write_svg(f"divider-{mode}.svg", make_divider(mode, tokens))


if __name__ == "__main__":
    main()
