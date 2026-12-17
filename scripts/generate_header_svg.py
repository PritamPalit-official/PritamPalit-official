"""Generate an animated 3D Isometric Command Hero Banner (header.svg) for GitHub profile."""

from __future__ import annotations

import math
from pathlib import Path

OUT_SVG = Path(__file__).resolve().parent.parent / "header.svg"


def _iso_cube_polygons(cx: float, cy: float, r: float, h_scale: float = 0.56) -> tuple[str, str, str]:
    """Compute (top, left, right) isometric diamond/cube face polygon point strings."""
    dx = r * 0.8660254
    dy = r * h_scale
    # Vertices around center (cx, cy): top_apex, top_right, mid_center, top_left, bot_left, bot_apex, bot_right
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
    outer_top, outer_left, outer_right = _iso_cube_polygons(90, 128, 38)
    inner_top, inner_left, inner_right = _iso_cube_polygons(90, 128, 19)

    # Smooth elliptical orbit path around the 3D cube
    orbit_rx, orbit_ry = 56, 22
    orbit_path = (
        f"M {90 - orbit_rx},122 "
        f"A {orbit_rx},{orbit_ry} 0 1,0 {90 + orbit_rx},122 "
        f"A {orbit_rx},{orbit_ry} 0 1,0 {90 - orbit_rx},122 Z"
    )

    pills = [
        ("MS PL-300 BI", "#f59e0b", 168, 96),
        ("64/64 LIVE APPS", "#2ee59d", 272, 112),
        ("BIGQUERY · DBT · DUCKDB", "#00f5d4", 392, 152),
    ]
    pills_svg: list[str] = []
    for text, col, px, pw in pills:
        pills_svg.append(
            f'<rect x="{px}" y="176" width="{pw}" height="24" rx="6" fill="#0d1420" stroke="{col}" stroke-opacity="0.55"/>'
            f'<circle cx="{px + 10}" cy="188" r="2.5" fill="{col}"/>'
            f'<text x="{px + 19}" y="191.5" class="pill-txt" fill="#e2e8f0">{text}</text>'
        )

    # Subtle sparkline wave inside terminal card (box y=128..172, text at y=164)
    spark_pts = " ".join(
        f"{20 + i * 7},{142 - int(round(6 * math.sin(i * 0.7) + 2.5 * math.cos(i * 1.4)))}"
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
      <stop offset="0%" stop-color="#00f5d4" stop-opacity="0.22"/>
      <stop offset="55%" stop-color="#38bdf8" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#05080f" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowRight" cx="84%" cy="32%" r="38%">
      <stop offset="0%" stop-color="#9333ea" stop-opacity="0.18"/>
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
      <stop offset="50%" stop-color="#00f5d4" stop-opacity="0.12"/>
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
    .pill-txt {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 8.8px; font-weight: 700; }}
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
    .spark {{ stroke-dasharray: 8 4; animation: dashFlow 2.6s linear infinite; }}
  </style>

  <!-- Background & Ambient Glow -->
  <rect x="0" y="0" width="800" height="240" rx="14" fill="url(#heroBg)" stroke="#1f2937" stroke-width="1.3"/>
  <rect x="0" y="0" width="800" height="240" rx="14" fill="url(#heroGrid)"/>
  <rect x="0" y="0" width="800" height="240" rx="14" fill="url(#glowLeft)"/>
  <rect x="0" y="0" width="800" height="240" rx="14" fill="url(#glowRight)"/>

  <!-- Sweeping Shimmer Wave -->
  <g clip-path="url(#heroClip)">
    <polygon points="-160,0 -40,0 60,240 -60,240" fill="url(#shimmerGrad)">
      <animateTransform attributeName="transform" type="translate" from="-80 0" to="1040 0" dur="7s" repeatCount="indefinite"/>
    </polygon>
  </g>

  <!-- Tech Corner Brackets -->
  <path d="M 14 28 L 14 14 L 28 14" fill="none" stroke="#00f5d4" stroke-width="1.6" stroke-opacity="0.75"/>
  <path d="M 772 14 L 786 14 L 786 28" fill="none" stroke="#c084fc" stroke-width="1.6" stroke-opacity="0.75"/>
  <path d="M 14 212 L 14 226 L 28 226" fill="none" stroke="#2ee59d" stroke-width="1.6" stroke-opacity="0.75"/>
  <path d="M 772 226 L 786 226 L 786 212" fill="none" stroke="#38bdf8" stroke-width="1.6" stroke-opacity="0.75"/>

  <!-- LEFT: 3D Animated Isometric Hologram Cube + Orbital Telemetry Rings -->
  <circle cx="90" cy="120" r="64" fill="none" stroke="#1e293b" stroke-width="1"/>
  <circle cx="90" cy="120" r="56" fill="none" stroke="#00f5d4" stroke-width="1.1" stroke-dasharray="10 8" opacity="0.4">
    <animateTransform attributeName="transform" type="rotate" from="0 90 120" to="360 90 120" dur="22s" repeatCount="indefinite"/>
  </circle>

  <g class="cube-float">
    <!-- Outer Translucent Glass Cube -->
    <polygon points="{outer_left}" fill="#0284c7" fill-opacity="0.28" stroke="#38bdf8" stroke-width="1.1" stroke-opacity="0.75"/>
    <polygon points="{outer_right}" fill="#6d28d9" fill-opacity="0.28" stroke="#c084fc" stroke-width="1.1" stroke-opacity="0.75"/>
    <polygon points="{outer_top}" fill="#00f5d4" fill-opacity="0.32" stroke="#5eead4" stroke-width="1.2" stroke-opacity="0.9"/>
    <!-- Glowing Inner Core Cube -->
    <polygon points="{inner_left}" fill="#10b981" fill-opacity="0.75" stroke="#6ee7b7" stroke-width="0.9"/>
    <polygon points="{inner_right}" fill="#7c3aed" fill-opacity="0.8" stroke="#d8b4fe" stroke-width="0.9"/>
    <polygon points="{inner_top}" fill="#00f5d4" fill-opacity="0.92" stroke="#ffffff" stroke-width="0.9"/>
  </g>

  <!-- Tilted Orbital Track & Streaming Data Satellites -->
  <g transform="rotate(-16 90 122)">
    <path id="satOrbit" d="{orbit_path}" fill="none" stroke="#38bdf8" stroke-width="0.9" stroke-opacity="0.45" stroke-dasharray="3 3"/>
    <circle r="3.2" fill="#2ee59d">
      <animateMotion dur="4.8s" repeatCount="indefinite"><mpath href="#satOrbit"/></animateMotion>
    </circle>
    <circle r="2.8" fill="#f59e0b">
      <animateMotion dur="4.8s" begin="2.4s" repeatCount="indefinite"><mpath href="#satOrbit"/></animateMotion>
    </circle>
  </g>

  <text x="90" y="206" text-anchor="middle" class="mono" font-size="8.8" font-weight="700" fill="#38bdf8" letter-spacing="1.2">[ ANALYTICS CORE ]</text>

  <!-- CENTER: Identity & Value Proposition -->
  <circle cx="174" cy="44" r="3.8" fill="#2ee59d" class="beacon"/>
  <text x="185" y="47.5" class="mono" font-size="9.5" font-weight="700" fill="#2ee59d" letter-spacing="0.8">DATA ANALYST · ANALYTICS ENGINEER · BI ARCHITECT</text>

  <text x="168" y="94" class="sans" font-size="38" font-weight="900" fill="url(#nameGrad)" letter-spacing="2.2">PRITAM PALIT</text>
  <rect x="168" y="106" width="386" height="2.2" rx="1.1" fill="url(#ruleGrad)" opacity="0.8"/>

  <text x="168" y="128" class="sans" font-size="11.8" font-weight="600" fill="#e2e8f0">Cloud SQL Warehouses · Causal Experimentation · Enterprise BI &amp; MIS</text>
  <text x="168" y="148" class="mono" font-size="9.6" fill="#94a3b8">Ex-HDFC Life &amp; Coding Ninjas · 1+ Yrs Experience · Production CI Portfolio</text>

  {"".join(pills_svg)}

  <!-- RIGHT: Live Command Telemetry Terminal -->
  <g transform="translate(578, 28)">
    <rect x="0" y="0" width="196" height="184" rx="10" fill="#090e17" fill-opacity="0.92" stroke="#243044" stroke-width="1.2"/>
    <rect x="12" y="1" width="172" height="2.4" rx="1.2" fill="#00f5d4"/>
    <circle cx="16" cy="18" r="3" fill="#2ee59d" class="beacon"/>
    <text x="25" y="21.5" class="mono" font-size="8.8" font-weight="800" fill="#e2e8f0">SYS_TELEMETRY</text>
    <text x="184" y="21.5" text-anchor="end" class="mono" font-size="8.2" font-weight="700" fill="#2ee59d">ONLINE</text>
    <line x1="12" y1="30" x2="184" y2="30" stroke="#1e293b"/>

    <text x="12" y="48" class="mono" font-size="8.8" fill="#64748b">LOC  :</text>
    <text x="52" y="48" class="mono" font-size="8.8" font-weight="700" fill="#cbd5e1">BENGALURU, IN</text>

    <text x="12" y="65" class="mono" font-size="8.8" fill="#64748b">FOCUS:</text>
    <text x="52" y="65" class="mono" font-size="8.8" font-weight="700" fill="#00f5d4">DA / BA / MIS</text>

    <text x="12" y="82" class="mono" font-size="8.8" fill="#64748b">CLOUD:</text>
    <text x="52" y="82" class="mono" font-size="8.8" font-weight="700" fill="#2ee59d">64 LIVE PORTALS</text>

    <text x="12" y="99" class="mono" font-size="8.8" fill="#64748b">CERT :</text>
    <text x="52" y="99" class="mono" font-size="8.8" font-weight="700" fill="#fbbf24">MS PL-300 PASSED</text>

    <text x="12" y="116" class="mono" font-size="8.8" fill="#64748b">STAT :</text>
    <text x="52" y="116" class="mono" font-size="8.8" font-weight="700" fill="#c084fc">OPEN TO HIRE</text>

    <!-- Live animated wave pulse -->
    <rect x="12" y="128" width="172" height="44" rx="6" fill="#060911" stroke="#1e293b"/>
    <polyline points="{spark_pts}" fill="none" stroke="#00f5d4" stroke-width="1.5" class="spark"/>
    <text x="98" y="164" text-anchor="middle" class="mono" font-size="7.8" font-weight="700" fill="#64748b">65 REPOS · 439 CONTRIBS</text>
  </g>
</svg>
"""


def main() -> None:
    svg = build_header_svg()
    OUT_SVG.write_text(svg, encoding="utf-8")
    print(f"Generated {OUT_SVG} ({OUT_SVG.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
