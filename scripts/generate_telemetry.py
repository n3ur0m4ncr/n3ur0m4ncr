#!/usr/bin/env python3
"""Generate self-hosted Tech Dark engineering telemetry SVG from live GitHub API data."""

from __future__ import annotations

import datetime as dt
import json
import os
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "n3ur0m4ncr")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUTPUT_PATH = Path(__file__).resolve().parent.parent / "assets" / "telemetry.svg"

LANG_COLORS = {
    "Kotlin": "#7F52FF",
    "JavaScript": "#F7DF1E",
    "TypeScript": "#3178C6",
    "PowerShell": "#38BDF8",
    "Python": "#34D399",
    "C#": "#22C55E",
    "C++": "#F43F5E",
    "Rust": "#FB923C",
    "Go": "#00ADD8",
    "HTML": "#F97316",
    "CSS": "#A855F7",
    "Shell": "#10B981",
}
FALLBACK_COLOR = "#F472B6"


def gh_get(path: str):
    url = f"https://api.github.com/{path.lstrip('/')}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-profile-telemetry",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def format_size(byte_count: int) -> str:
    if byte_count >= 1_000_000:
        return f"{byte_count / 1_000_000:.2f} MB"
    return f"{byte_count / 1_000:.0f} KB"


def collect_metrics() -> dict:
    repos = gh_get(f"users/{USERNAME}/repos?type=owner&per_page=100&sort=updated")
    public_repos = [
        r for r in repos
        if not r.get("private") and not r.get("fork") and r.get("name") != USERNAME
    ]

    lang_totals: dict[str, int] = {}
    total_releases = 0
    mit_licensed = 0

    for repo in public_repos:
        name = repo["name"]
        if (repo.get("license") or {}).get("spdx_id") not in (None, "NOASSERTION"):
            mit_licensed += 1

        langs = gh_get(f"repos/{USERNAME}/{name}/languages")
        for lang, size in langs.items():
            lang_totals[lang] = lang_totals.get(lang, 0) + int(size)

        releases = gh_get(f"repos/{USERNAME}/{name}/releases?per_page=100")
        total_releases += len(releases)

    total_bytes = sum(lang_totals.values()) or 1
    sorted_langs = sorted(lang_totals.items(), key=lambda kv: kv[1], reverse=True)

    # Top 4 languages + grouped "Other"
    display_langs: list[tuple[str, int, str]] = []
    other_bytes = 0
    for idx, (lang, size) in enumerate(sorted_langs):
        if idx < 4:
            display_langs.append((lang, size, LANG_COLORS.get(lang, FALLBACK_COLOR)))
        else:
            other_bytes += size
    if other_bytes > 0:
        display_langs.append(("Web / Shell", other_bytes, FALLBACK_COLOR))

    licensed_pct = round((mit_licensed / len(public_repos)) * 100) if public_repos else 100

    return {
        "repo_count": len(public_repos),
        "total_releases": total_releases,
        "total_bytes": total_bytes,
        "licensed_pct": licensed_pct,
        "display_langs": display_langs,
        "updated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d UTC"),
    }


def build_svg(m: dict) -> str:
    bar_x = 32
    bar_y = 66
    bar_w = 626
    bar_h = 14

    segments_svg = []
    cur_x = float(bar_x)
    total = float(m["total_bytes"])
    for idx, (_, size, color) in enumerate(m["display_langs"]):
        seg_w = (size / total) * bar_w
        if idx == len(m["display_langs"]) - 1:
            seg_w = (bar_x + bar_w) - cur_x
        segments_svg.append(
            f'      <rect x="{cur_x:.2f}" y="{bar_y}" width="{max(seg_w, 2.0):.2f}" height="{bar_h}" fill="{color}" />'
        )
        cur_x += seg_w

    legend_svg = []
    for idx, (lang, size, color) in enumerate(m["display_langs"]):
        col = idx % 3
        row = idx // 3
        lx = 32 + col * 212
        ly = 112 + row * 38
        pct = (size / total) * 100.0
        kb = size / 1000.0
        legend_svg.append(
            f'    <circle cx="{lx + 6}" cy="{ly - 4}" r="5" fill="{color}" />\n'
            f'    <text x="{lx + 19}" y="{ly}" class="sans" font-size="13.5" font-weight="600" fill="#E2E8F0">{lang}</text>\n'
            f'    <text x="{lx + 19}" y="{ly + 17}" class="mono" font-size="11.5" fill="#94A3B8">{pct:.1f}%  ·  {kb:.1f} KB</text>'
        )

    size_label = format_size(m["total_bytes"])

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="224" viewBox="0 0 1200 224" role="img" aria-label="Live Engineering Telemetry for {USERNAME}">
  <defs>
    <linearGradient id="tBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070B14" />
      <stop offset="100%" stop-color="#0D1424" />
    </linearGradient>
    <clipPath id="barClip">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="7" ry="7" />
    </clipPath>
  </defs>

  <style>
    .sans {{ font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: 'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
  </style>

  <!-- Outer Card -->
  <rect x="0.75" y="0.75" width="1198.5" height="222.5" rx="14" fill="url(#tBg)" stroke="#1E293B" stroke-width="1.5" />

  <!-- Left Section: Language Distribution -->
  <text x="32" y="38" class="mono" font-size="12" font-weight="600" fill="#38BDF8" letter-spacing="1.4">PUBLIC CODEBASE TELEMETRY</text>
  <text x="658" y="38" text-anchor="end" class="mono" font-size="11" fill="#64748B">VERIFIED VIA GITHUB API</text>

  <!-- Stacked Language Bar -->
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="7" fill="#1E293B" />
  <g clip-path="url(#barClip)">
{chr(10).join(segments_svg)}
  </g>

  <!-- Legend Grid -->
{chr(10).join(legend_svg)}

  <!-- Vertical Divider -->
  <line x1="696" y1="24" x2="696" y2="200" stroke="#1E293B" stroke-width="1.2" />

  <!-- Right Section: 2x2 Engineering Snapshot Tiles -->
  <text x="728" y="38" class="mono" font-size="12" font-weight="600" fill="#A5B4FC" letter-spacing="1.4">ENGINEERING SNAPSHOT</text>
  <text x="1168" y="38" text-anchor="end" class="mono" font-size="10.5" fill="#64748B">SYNC: {m["updated_utc"]}</text>

  <!-- Tile 1: Public Repos -->
  <rect x="728" y="56" width="210" height="66" rx="10" fill="#0B1221" stroke="#1E293B" stroke-width="1" />
  <text x="746" y="88" class="sans" font-size="24" font-weight="800" fill="#38BDF8">{m["repo_count"]}</text>
  <text x="746" y="109" class="mono" font-size="11" fill="#94A3B8">Flagship Public Repos</text>

  <!-- Tile 2: Shipped Releases -->
  <rect x="954" y="56" width="214" height="66" rx="10" fill="#0B1221" stroke="#1E293B" stroke-width="1" />
  <text x="972" y="88" class="sans" font-size="24" font-weight="800" fill="#A5B4FC">{m["total_releases"]}</text>
  <text x="972" y="109" class="mono" font-size="11" fill="#94A3B8">Shipped Releases</text>

  <!-- Tile 3: Public Source -->
  <rect x="728" y="134" width="210" height="66" rx="10" fill="#0B1221" stroke="#1E293B" stroke-width="1" />
  <text x="746" y="166" class="sans" font-size="24" font-weight="800" fill="#34D399">{size_label}</text>
  <text x="746" y="187" class="mono" font-size="11" fill="#94A3B8">Public Source Code</text>

  <!-- Tile 4: Open Source Hygiene -->
  <rect x="954" y="134" width="214" height="66" rx="10" fill="#0B1221" stroke="#1E293B" stroke-width="1" />
  <text x="972" y="166" class="sans" font-size="24" font-weight="800" fill="#FBBF24">{m["licensed_pct"]}%</text>
  <text x="972" y="187" class="mono" font-size="11" fill="#94A3B8">OSS Licensed (MIT)</text>
</svg>
'''


def main() -> None:
    metrics = collect_metrics()
    svg = build_svg(metrics)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(svg, encoding="utf-8")
    print(f"Wrote {OUTPUT_PATH} ({metrics['repo_count']} repos, {metrics['total_releases']} releases, {metrics['total_bytes']} bytes)")


if __name__ == "__main__":
    main()
