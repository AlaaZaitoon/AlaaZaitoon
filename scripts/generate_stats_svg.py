#!/usr/bin/env python3
"""Generate animated self-hosted dual-theme GitHub stats SVGs via GitHub API."""

from __future__ import annotations

import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from xml.etree import ElementTree as ET

USERNAME = os.environ.get("GITHUB_PROFILE_USER", "AlaaZaitoon")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN", "")
OUT_DIR = Path(__file__).resolve().parent.parent / "assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": {
        "bg": "#22201e",
        "bg_end": "#2a2724",
        "card": "#2e2a26",
        "text": "#f5f5dc",
        "secondary": "#d2b48c",
        "muted": "#b5a695",
        "accent": "#84a98c",
        "gold": "#dfc08a",
        "border": "#3f463d",
        "track": "#3a352f",
        "sheen": "#ffffff",
        "palette": ["#84a98c", "#d2b48c", "#dfc08a", "#c89c8c", "#a2ad91", "#b58a6f"],
    },
    "light": {
        "bg": "#f3ebd9",
        "bg_end": "#e5dac9",
        "card": "#faf6ee",
        "text": "#3d2314",
        "secondary": "#6f4e37",
        "muted": "#6b5747",
        "accent": "#3e6249",
        "gold": "#8c6422",
        "border": "#c9cfc0",
        "track": "#dfd5c3",
        "sheen": "#ffffff",
        "palette": ["#3e6249", "#6f4e37", "#8c6422", "#a97968", "#5b7352", "#8a5a3c"],
    },
}

FONT_SANS = "'Segoe UI', 'Inter', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', 'Cascadia Code', Consolas, 'Courier New', monospace"


def api_get(url: str) -> dict | list:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "alaazaitoon-profile-stats"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def graphql(query: str, variables: dict) -> dict | None:
    if not TOKEN:
        return None
    payload = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": "alaazaitoon-profile-stats",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8")).get("data")


def fetch_metrics() -> dict:
    repos = api_get(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner")
    own_repos = [r for r in repos if not r.get("fork")]
    project_repos = [r for r in own_repos if r.get("name") != USERNAME]
    live_demos = sum(1 for r in project_repos if r.get("homepage"))

    lang_bytes: dict[str, int] = {}
    for r in project_repos:
        try:
            langs = api_get(f"https://api.github.com/repos/{USERNAME}/{r['name']}/languages")
            if isinstance(langs, dict):
                for lang, size in langs.items():
                    lang_bytes[lang] = lang_bytes.get(lang, 0) + int(size)
        except Exception:
            pass

    contributions = None
    commits = None
    gql = graphql(
        """
        query($login: String!) {
          user(login: $login) {
            contributionsCollection {
              totalCommitContributions
              contributionCalendar { totalContributions }
            }
          }
        }
        """,
        {"login": USERNAME},
    )
    if gql and gql.get("user"):
        cc = gql["user"]["contributionsCollection"]
        contributions = int(cc["contributionCalendar"]["totalContributions"])
        commits = int(cc["totalCommitContributions"])

    total_bytes = sum(lang_bytes.values()) or 1
    top_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)[:6]
    langs_pct = [(name, (size / total_bytes) * 100.0) for name, size in top_langs]

    return {
        "project_repos": len(project_repos),
        "live_demos": live_demos,
        "contributions": contributions,
        "commits": commits,
        "langs": langs_pct,
        "updated": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
    }


def render_svg(mode: str, t: dict, m: dict) -> str:
    contrib_label = str(m["contributions"]) if m["contributions"] is not None else "N/A"
    commits_label = str(m["commits"]) if m["commits"] is not None else "N/A"
    stats = [
        ("CONTRIBUTIONS (1Y)", contrib_label, t["accent"]),
        ("COMMITS (1Y)", commits_label, t["text"]),
        ("PROJECT REPOS", str(m["project_repos"]), t["gold"]),
        ("LIVE DEMOS", str(m["live_demos"]), t["secondary"]),
    ]

    stat_boxes = []
    for i, (label, val, color) in enumerate(stats):
        x = 24 + i * 211
        delay = i * 0.9
        stat_boxes.append(f'''  <g transform="translate({x}, 48)">
    <rect x="0" y="0" width="199" height="60" rx="10" fill="{t['card']}" stroke="{t['border']}" stroke-width="1">
      <animate attributeName="stroke-opacity" values="0.65;1;0.65" dur="4.2s" begin="{delay:.1f}s" repeatCount="indefinite"/>
    </rect>
    <text x="14" y="22" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="1.0">{label}</text>
    <text x="14" y="47" fill="{color}" font-family="{FONT_SANS}" font-size="22" font-weight="700">{val}</text>
  </g>''')

    bar_x = 24
    bar_w = 832
    cur_x = float(bar_x)
    segments = []
    legend = []
    palette = t["palette"]
    total_shown = sum(p for _, p in m["langs"]) or 1.0
    for idx, (lang, pct) in enumerate(m["langs"]):
        color = palette[idx % len(palette)]
        seg_w = (pct / total_shown) * bar_w
        if idx == len(m["langs"]) - 1:
            seg_w = (bar_x + bar_w) - cur_x
        segments.append(f'    <rect x="{cur_x:.1f}" y="0" width="{max(seg_w, 0):.1f}" height="11" fill="{color}"/>')
        cur_x += seg_w

        col = idx % 3
        row = idx // 3
        lx = 24 + col * 282
        ly = 166 + row * 22
        legend.append(
            f'  <circle cx="{lx + 5}" cy="{ly - 4}" r="4.5" fill="{color}">'
            f'<animate attributeName="opacity" values="0.65;1;0.65" dur="3.6s" begin="{idx * 0.45:.2f}s" repeatCount="indefinite"/>'
            f'</circle>'
            f'<text x="{lx + 16}" y="{ly}" fill="{t["text"]}" font-family="{FONT_SANS}" font-size="12" font-weight="600">{lang}</text>'
            f'<text x="{lx + 245}" y="{ly}" text-anchor="end" fill="{t["muted"]}" font-family="{FONT_MONO}" font-size="11">{pct:.1f}%</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="212" viewBox="0 0 880 212" role="img" aria-label="GitHub Activity for {USERNAME}">
  <defs>
    <linearGradient id="sbg-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg']}"/>
      <stop offset="100%" stop-color="{t['bg_end']}"/>
    </linearGradient>
    <linearGradient id="barsheen-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['sheen']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['sheen']}" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="{t['sheen']}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="bar-clip-{mode}">
      <rect x="{bar_x}" y="0" width="{bar_w}" height="11" rx="5.5"/>
    </clipPath>
  </defs>

  <rect x="0.75" y="0.75" width="878.5" height="210.5" rx="14" fill="url(#sbg-{mode})" stroke="{t['border']}" stroke-width="1"/>
  <circle cx="30" cy="22" r="3" fill="{t['accent']}">
    <animate attributeName="opacity" values="1;0.35;1" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <text x="42" y="26" fill="{t['accent']}" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.5">GITHUB &#xB7; @{USERNAME.upper()}</text>
  <text x="856" y="26" text-anchor="end" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10.5">{m['updated']}</text>

{chr(10).join(stat_boxes)}

  <text x="24" y="130" fill="{t['secondary']}" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="1.1">TOP LANGUAGES</text>
  <g transform="translate(0, 138)" clip-path="url(#bar-clip-{mode})">
    <rect x="{bar_x}" y="0" width="{bar_w}" height="11" rx="5.5" fill="{t['track']}"/>
{chr(10).join(segments)}
    <rect x="-120" y="0" width="120" height="11" fill="url(#barsheen-{mode})">
      <animate attributeName="x" values="-140;920;920" keyTimes="0;0.45;1" dur="5.8s" repeatCount="indefinite"/>
    </rect>
  </g>
{chr(10).join(legend)}
</svg>
'''


def main() -> None:
    metrics = fetch_metrics()
    for mode, tokens in THEMES.items():
        svg = render_svg(mode, tokens, metrics)
        ET.fromstring(svg)
        out = OUT_DIR / f"stats-{mode}.svg"
        out.write_text(svg, encoding="utf-8", newline="\n")
        print(f"OK: {out.name} ({len(svg)} bytes)")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise
