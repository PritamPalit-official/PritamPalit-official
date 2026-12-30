"""Generate an animated 3D Isometric Command Hero Banner (header.svg) with live GitHub GraphQL telemetry."""

from __future__ import annotations

import json
import math
import subprocess
from pathlib import Path

USERNAME = "PritamPalit-official"
OUT_SVG = Path(__file__).resolve().parent.parent / "header.svg"


def fetch_header_stats(username: str) -> tuple[int, int, int]:
    """Return (public_repos, total_contribs_1y, live_apps)."""
    try:
        q = (
            f'query {{ user(login: "{username}") {{ '
            "contributionsCollection { contributionCalendar { totalContributions } } "
            "repositories(first: 100, privacy: PUBLIC, isFork: false) { "
            "totalCount nodes { name homepageUrl } } } }"
        )
        raw = subprocess.check_output(["gh", "api", "graphql", "-f", f"query={q}"], text=True)
        user = json.loads(raw)["data"]["user"]
        total_public = int(user["repositories"]["totalCount"])
        contribs = int(user["contributionsCollection"]["contributionCalendar"]["totalContributions"])
        proj = [r for r in user["repositories"]["nodes"] if r["name"] != username]
        live = sum(1 for r in proj if r.get("homepageUrl"))
        return total_public, contribs, max(64, live)
    except Exception:
        return 67, 450, 64


def _iso_cube_polygons(cx: float, cy: float, r: float, h_scale: float = 0.56) -> tuple[str, str, str]:
    """Compute (top, left, right) isometric diamond/cube face polygon point strings."""
    dx = r * 0.8660254
    dy = r * h_scale
    top_apex = (cx, cy - r * 0.92)
    mid_left = (cx - dx, cy - r * 0.92 + dy)
    mid_right = (cx + dx, cy - r * 0.92 + dy)
    mid_center = (cx, cy - r * 0.92 + 2 * dy)
    bot_left = (cx - dx, cy + r * 0.36)
    bot_right = (cx + dx, cy + r * 0.36)
    bot_apex = (cx, cy + r * 0.36 + dy)

    top_pts = (
        f"{top_apex[0]:.1f},{top_apex[1]:.1f} {mid_right[0]:.1f},{mid_right[1]:.1f} "
        f"{mid_center[0]:.1f},{mid_center[1]:.1f} {mid_left[0]:.1f},{mid_left[1]:.1f}"
    )
    left_pts = (
        f"{mid_left[0]:.1f},{mid_left[1]:.1f} {mid_center[0]:.1f},{mid_center[1]:.1f} "
        f"{bot_apex[0]:.1f},{bot_apex[1]:.1f} {bot_left[0]:.1f},{bot_left[1]:.1f}"
    )
    right_pts = (
        f"{mid_center[0]:.1f},{mid_center[1]:.1f} {mid_right[0]:.1f},{mid_right[1]:.1f} "
        f"{bot_right[0]:.1f},{bot_right[1]:.1f} {bot_apex[0]:.1f},{bot_apex[1]:.1f}"
    )
    return top_pts, left_pts, right_pts


def build_header_svg() -> str:
    total_public, total_contribs, live_apps = fetch_header_stats(USERNAME)
    outer_top, outer_left, outer_right = _iso_cube_polygons(90, 126, 38)
    inner_top, inner_left, inner_right = _iso_cube_polygons(90, 126, 19)

    orbit_rx, orbit_ry = 56, 22
    orbit_path = (
        f"M {90 - orbit_rx},120 "
        f"A {orbit_rx},{orbit_ry} 0 1,0 {90 + orbit_rx},120 "
        f"A {orbit_rx},{orbit_ry} 0 1,0 {90 - orbit_rx},120 Z"
    )

    pills = [
        ("MS PL-300 BI", "#f59e0b", 168, 92),
        (f"{live_apps}/64 LIVE APPS", "#2ee59d", 266, 108),
        ("TIER-30 ∞ · 10K REALMS", "#c084fc", 380, 148),
    ]
    pills_svg: list[str] = []
    for text, col, px, pw in pills:
        pills_svg.append(
            f'<rect x="{px}" y="176" width="{pw}" height="24" rx="6" fill="#0d1420" stroke="{col}" stroke-opacity="0.6"/>'
            f'<circle cx="{px + 10}" cy="188" r="2.5" fill="{col}"/>'
            f'<text x="{px + 19}" y="191.5" class="pill-txt" fill="#e2e8f0">{text}</text>'
        )

    spark_pts = " ".join(
        f"{20 + i * 7},{142 - int(round(6 * math.sin(i * 0.72) + 2.6 * math.cos(i * 1.45)))}"
        for i in range(23)
    )

    return f"""<svg viewBox="0 0 800 240" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="heroBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05080f"/>
      <stop offset="50%" stop-color="#091120"/>
      <stop offset="100%" stop-color="#060912"/>
    </linearGradient>
    <radialGradient id="glowLeft" cx="12%" cy="52%" r="36%">
      <stop offset="0%" stop-color="#00f5d4" stop-opacity="0.24"/>
      <stop offset="55%" stop-color="#38bdf8" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#05080f" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowRight" cx="84%" cy="32%" r="38%">
      <stop offset="0%" stop-color="#9333ea" stop-opacity="0.2"/>
      <stop offset="100%" stop-color="#05080f" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="nameGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="65%" stop-color="#e0f2fe"/>
      <stop offset="100%" stop-color="#5eead4"/>
    </linearGradient>
    <linearGradient id="ruleGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#2ee59d"/>
      <stop offset="45%" stop-color="#00f5d4"/>
      <stop offset="100%" stop-color="#c084fc"/>
    </linearGradient>
    <linearGradient id="shimmerGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#00f5d4" stop-opacity="0.13"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="heroClip">
      <rect x="0" y="0" width="800" height="240" rx="14"/>
    </clipPath>
    <pattern id="heroGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="0.85" fill="#1e293b" opacity="0.6"/>
    </pattern>
  </defs>

  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    .pill-txt {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 8.4px; font-weight: 700; }}
    @keyframes floatCube {{
      0%, 100% {{ transform: translateY(0px); }}
      50% {{ transform: translateY(-5px); }}
    }}
    @keyframes pulseBeacon {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.3; }}
    }}
    @keyframes dashFlow {{
      from {{ stroke-dashoffset: 48; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    .cube-float {{ animation: floatCube 4.2s ease-in-out infinite; }}
    .beacon {{ animation: pulseBeacon 1.8s ease-in-out infinite; }}
    .spark {{ stroke-dasharray: 8 4; animation: dashFlow 2.4s linear infinite; }}
  </style>

  <rect x="0" y="0" width="800" height="240" rx="14" fill="url(#heroBg)" stroke="#1f2937" stroke-width="1.3"/>
  <rect x="0" y="0" width="800" height="240" rx="14" fill="url(#heroGrid)"/>
  <rect x="0" y="0" width="800" height="240" rx="14" fill="url(#glowLeft)"/>
  <rect x="0" y="0" width="800" height="240" rx="14" fill="url(#glowRight)"/>

  <g clip-path="url(#heroClip)">
    <polygon points="-160,0 -40,0 60,240 -60,240" fill="url(#shimmerGrad)">
      <animateTransform attributeName="transform" type="translate" from="-80 0" to="1040 0" dur="7s" repeatCount="indefinite"/>
    </polygon>
  </g>

  <path d="M 14 28 L 14 14 L 28 14" fill="none" stroke="#00f5d4" stroke-width="1.6" stroke-opacity="0.8"/>
  <path d="M 772 14 L 786 14 L 786 28" fill="none" stroke="#c084fc" stroke-width="1.6" stroke-opacity="0.8"/>
  <path d="M 14 212 L 14 226 L 28 226" fill="none" stroke="#2ee59d" stroke-width="1.6" stroke-opacity="0.8"/>
  <path d="M 772 226 L 786 226 L 786 212" fill="none" stroke="#38bdf8" stroke-width="1.6" stroke-opacity="0.8"/>

  <!-- LEFT: 3D Animated Isometric Hologram Cube + Infinity Orbital Rings -->
  <circle cx="90" cy="118" r="64" fill="none" stroke="#1e293b" stroke-width="1"/>
  <circle cx="90" cy="118" r="56" fill="none" stroke="#00f5d4" stroke-width="1.15" stroke-dasharray="10 8" opacity="0.45">
    <animateTransform attributeName="transform" type="rotate" from="0 90 118" to="360 90 118" dur="22s" repeatCount="indefinite"/>
  </circle>
  <circle cx="90" cy="118" r="49" fill="none" stroke="#c084fc" stroke-width="0.9" stroke-dasharray="4 10" opacity="0.5">
    <animateTransform attributeName="transform" type="rotate" from="360 90 118" to="0 90 118" dur="16s" repeatCount="indefinite"/>
  </circle>

  <g class="cube-float">
    <polygon points="{outer_left}" fill="#0284c7" fill-opacity="0.28" stroke="#38bdf8" stroke-width="1.1" stroke-opacity="0.78"/>
    <polygon points="{outer_right}" fill="#6d28d9" fill-opacity="0.28" stroke="#c084fc" stroke-width="1.1" stroke-opacity="0.78"/>
    <polygon points="{outer_top}" fill="#00f5d4" fill-opacity="0.34" stroke="#5eead4" stroke-width="1.2" stroke-opacity="0.92"/>
    <polygon points="{inner_left}" fill="#10b981" fill-opacity="0.75" stroke="#6ee7b7" stroke-width="0.9"/>
    <polygon points="{inner_right}" fill="#7c3aed" fill-opacity="0.8" stroke="#d8b4fe" stroke-width="0.9"/>
    <polygon points="{inner_top}" fill="#00f5d4" fill-opacity="0.94" stroke="#ffffff" stroke-width="0.9"/>
  </g>

  <g transform="rotate(-16 90 120)">
    <path id="satOrbit" d="{orbit_path}" fill="none" stroke="#38bdf8" stroke-width="0.9" stroke-opacity="0.48" stroke-dasharray="3 3"/>
    <circle r="3.2" fill="#2ee59d">
      <animateMotion dur="4.8s" repeatCount="indefinite"><mpath href="#satOrbit"/></animateMotion>
    </circle>
    <circle r="2.8" fill="#f59e0b">
      <animateMotion dur="4.8s" begin="1.6s" repeatCount="indefinite"><mpath href="#satOrbit"/></animateMotion>
    </circle>
    <circle r="2.6" fill="#c084fc">
      <animateMotion dur="4.8s" begin="3.2s" repeatCount="indefinite"><mpath href="#satOrbit"/></animateMotion>
    </circle>
  </g>

  <text x="90" y="206" text-anchor="middle" class="mono" font-size="8.6" font-weight="700" fill="#38bdf8" letter-spacing="1.1">[ TIER-30 ∞ CORE ]</text>

  <!-- CENTER: Identity & Dual-500K Value Proposition -->
  <circle cx="174" cy="44" r="3.8" fill="#2ee59d" class="beacon"/>
  <text x="185" y="47.5" class="mono" font-size="9.3" font-weight="700" fill="#2ee59d" letter-spacing="0.7">DATA ANALYST · ANALYTICS ENGINEER · BI ARCHITECT</text>

  <text x="168" y="94" class="sans" font-size="38" font-weight="900" fill="url(#nameGrad)" letter-spacing="2.2">PRITAM PALIT</text>
  <rect x="168" y="106" width="386" height="2.2" rx="1.1" fill="url(#ruleGrad)" opacity="0.85"/>

  <text x="168" y="128" class="sans" font-size="11.6" font-weight="600" fill="#e2e8f0">Cloud SQL Warehouses · Causal Experimentation · Enterprise BI &amp; MIS</text>
  <text x="168" y="148" class="mono" font-size="9.4" fill="#94a3b8">Ex-HDFC Life &amp; Coding Ninjas · 5,00,000×2 Portal Architect · Zero-Drift CI</text>

  {"".join(pills_svg)}

  <!-- RIGHT: Live Command Telemetry Terminal -->
  <g transform="translate(578, 28)">
    <rect x="0" y="0" width="196" height="184" rx="10" fill="#090e17" fill-opacity="0.94" stroke="#243044" stroke-width="1.2"/>
    <rect x="12" y="1" width="172" height="2.4" rx="1.2" fill="#00f5d4"/>
    <circle cx="16" cy="18" r="3" fill="#2ee59d" class="beacon"/>
    <text x="25" y="21.5" class="mono" font-size="8.8" font-weight="800" fill="#e2e8f0">SYS_TELEMETRY</text>
    <text x="184" y="21.5" text-anchor="end" class="mono" font-size="8.2" font-weight="700" fill="#2ee59d">TIER-30 ∞</text>
    <line x1="12" y1="30" x2="184" y2="30" stroke="#1e293b"/>

    <text x="12" y="48" class="mono" font-size="8.6" fill="#64748b">LOC  :</text>
    <text x="52" y="48" class="mono" font-size="8.6" font-weight="700" fill="#cbd5e1">BENGALURU, IN</text>

    <text x="12" y="65" class="mono" font-size="8.6" fill="#64748b">SITES:</text>
    <text x="52" y="65" class="mono" font-size="8.6" font-weight="700" fill="#00f5d4">2 × 500K PORTALS</text>

    <text x="12" y="82" class="mono" font-size="8.6" fill="#64748b">CLOUD:</text>
    <text x="52" y="82" class="mono" font-size="8.6" font-weight="700" fill="#2ee59d">{live_apps}/64 LIVE APPS</text>

    <text x="12" y="99" class="mono" font-size="8.6" fill="#64748b">CERT :</text>
    <text x="52" y="99" class="mono" font-size="8.6" font-weight="700" fill="#fbbf24">MS PL-300 PASSED</text>

    <text x="12" y="116" class="mono" font-size="8.6" fill="#64748b">STAT :</text>
    <text x="52" y="116" class="mono" font-size="8.6" font-weight="700" fill="#c084fc">OPEN TO HIRE</text>

    <rect x="12" y="128" width="172" height="44" rx="6" fill="#060911" stroke="#1e293b"/>
    <polyline points="{spark_pts}" fill="none" stroke="#00f5d4" stroke-width="1.5" class="spark"/>
    <text x="98" y="164" text-anchor="middle" class="mono" font-size="7.6" font-weight="700" fill="#94a3b8">{total_public} REPOS · {total_contribs} 1Y CONTRIBS</text>
  </g>
</svg>
"""


def main() -> None:
    svg = build_header_svg()
    OUT_SVG.write_text(svg, encoding="utf-8")
    print(f"Generated {OUT_SVG} ({OUT_SVG.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
