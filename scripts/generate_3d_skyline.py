"""Generate an animated 3D isometric contribution skyline SVG from live GitHub GraphQL telemetry."""

from __future__ import annotations

import json
import math
import subprocess
from pathlib import Path
from xml.sax.saxutils import escape

USERNAME = "PritamPalit-official"
OUT_SVG = Path(__file__).resolve().parent.parent / "assets" / "contribution_3d_skyline.svg"


def fetch_github_telemetry(username: str) -> dict:
    query = (
        f'query {{ user(login: "{username}") {{ '
        "contributionsCollection { totalCommitContributions totalRepositoryContributions "
        "contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } } } "
        "repositories(first: 100, privacy: PUBLIC) { totalCount } } }"
    )
    raw = subprocess.check_output(["gh", "api", "graphql", "-f", f"query={query}"], text=True)
    return json.loads(raw)["data"]["user"]


def tower_palette(count: int) -> tuple[str, str, str, str]:
    """Return (top_color, left_color, right_color, glow_color) based on intensity."""
    if count <= 0:
        return ("#131b26", "#0d131c", "#090d14", "")
    if count <= 4:
        return ("#2ee59d", "#159a67", "#0b5f41", "#2ee59d")
    if count <= 15:
        return ("#00f5d4", "#00a896", "#026761", "#00f5d4")
    if count <= 45:
        return ("#38bdf8", "#0284c7", "#075985", "#38bdf8")
    return ("#c084fc", "#7e22ce", "#4c1d95", "#d8b4fe")


def tower_height(count: int) -> float:
    """Smooth perceptual + linear height curve so small commits shine and mega-sprints tower."""
    if count <= 0:
        return 3.2
    return min(124.0, 12.0 + 14.5 * math.log1p(count) + 0.36 * count)


def build_svg(user_data: dict) -> str:
    cc = user_data["contributionsCollection"]
    cal = cc["contributionCalendar"]
    total_contribs = int(cal["totalContributions"])
    total_commits = int(cc["totalCommitContributions"])
    total_repos = int(user_data["repositories"]["totalCount"])
    weeks = cal["weeks"]

    all_days = [d for w in weeks for d in w["contributionDays"]]
    peak_day = max(all_days, key=lambda d: d["contributionCount"])
    peak_count = int(peak_day["contributionCount"])
    peak_date = str(peak_day["date"])
    active_days = sum(1 for d in all_days if d["contributionCount"] > 0)

    # Isometric 2:1-wide camera geometry for 800x390 canvas
    width, height = 800, 390
    half_w, half_h = 11.8, 3.85
    tile_w, tile_h = 9.7, 3.15
    origin_x, origin_y = 132.0, 108.0

    # Painter's order: ascending (col + row), then col ascending
    cells: list[tuple[int, int, str, int]] = []
    for c_idx, week in enumerate(weeks):
        for r_idx, day in enumerate(week["contributionDays"]):
            cells.append((c_idx, r_idx, str(day["date"]), int(day["contributionCount"])))
    cells.sort(key=lambda item: (item[0] + item[1], item[0]))

    voxel_elements: list[str] = []
    beacon_elements: list[str] = []
    scanner_points: list[str] = []

    for col, row, date_str, count in cells:
        cx = origin_x + (col - row) * half_w
        cy = origin_y + (col + row) * half_h
        h = tower_height(count)
        top_c, left_c, right_c, glow_c = tower_palette(count)

        # Base diamond vertices
        bx_top, by_top = cx, cy - tile_h
        bx_right, by_right = cx + tile_w, cy
        bx_bot, by_bot = cx, cy + tile_h
        bx_left, by_left = cx - tile_w, cy

        # Top extruded diamond vertices
        tx_top, ty_top = bx_top, by_top - h
        tx_right, ty_right = bx_right, by_right - h
        tx_bot, ty_bot = bx_bot, by_bot - h
        tx_left, ty_left = bx_left, by_left - h

        stroke = "#1c2738" if count == 0 else "#06090f"
        stroke_op = "0.75" if count == 0 else "0.55"

        left_pts = f"{tx_left:.1f},{ty_left:.1f} {tx_bot:.1f},{ty_bot:.1f} {bx_bot:.1f},{by_bot:.1f} {bx_left:.1f},{by_left:.1f}"
        right_pts = f"{tx_bot:.1f},{ty_bot:.1f} {tx_right:.1f},{ty_right:.1f} {bx_right:.1f},{by_right:.1f} {bx_bot:.1f},{by_bot:.1f}"
        top_pts = f"{tx_top:.1f},{ty_top:.1f} {tx_right:.1f},{ty_right:.1f} {tx_bot:.1f},{ty_bot:.1f} {tx_left:.1f},{ty_left:.1f}"

        if count == 0:
            # Subtle wave pulse on empty grid pads synchronized across week index
            delay = round(col * 0.085, 2)
            voxel_elements.append(
                f'<g class="pad" style="--d:{delay}s">'
                f'<polygon points="{left_pts}" fill="{left_c}" stroke="{stroke}" stroke-opacity="{stroke_op}" stroke-width="0.45"/>'
                f'<polygon points="{right_pts}" fill="{right_c}" stroke="{stroke}" stroke-opacity="{stroke_op}" stroke-width="0.45"/>'
                f'<polygon points="{top_pts}" fill="{top_c}" stroke="{stroke}" stroke-opacity="{stroke_op}" stroke-width="0.45"/>'
                f"</g>"
            )
        else:
            delay = round((col % 17) * 0.14, 2)
            voxel_elements.append(
                f'<g class="tower" style="--d:{delay}s">'
                f'<title>{escape(date_str)}: {count} contributions</title>'
                f'<polygon points="{left_pts}" fill="{left_c}" stroke="{stroke}" stroke-opacity="{stroke_op}" stroke-width="0.55"/>'
                f'<polygon points="{right_pts}" fill="{right_c}" stroke="{stroke}" stroke-opacity="{stroke_op}" stroke-width="0.55"/>'
                f'<polygon points="{top_pts}" fill="{top_c}" stroke="#ffffff" stroke-opacity="0.35" stroke-width="0.55"/>'
                f"</g>"
            )
            # Energy crown + rising data packet for high-activity towers
            if count >= 5:
                cap_cy = cy - h
                pulse_dur = round(2.2 + (col % 5) * 0.35, 2)
                beacon_elements.append(
                    f'<ellipse cx="{cx:.1f}" cy="{cap_cy:.1f}" rx="8.5" ry="3.1" fill="{glow_c}" opacity="0.22">'
                    f'<animate attributeName="rx" values="6.5;13.5;6.5" dur="{pulse_dur}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="opacity" values="0.35;0.05;0.35" dur="{pulse_dur}s" repeatCount="indefinite"/>'
                    f"</ellipse>"
                )
            if count >= 20:
                cap_cy = cy - h - 4
                rise_dur = round(2.4 + (row % 4) * 0.4, 2)
                beacon_elements.append(
                    f'<line x1="{cx:.1f}" y1="{cap_cy + 4:.1f}" x2="{cx:.1f}" y2="{cap_cy - 28:.1f}" '
                    f'stroke="{glow_c}" stroke-width="1.1" stroke-opacity="0.45" stroke-dasharray="2 2"/>'
                    f'<circle cx="{cx:.1f}" cy="{cap_cy:.1f}" r="2.2" fill="#ffffff">'
                    f'<animate attributeName="cy" values="{cap_cy:.1f};{cap_cy - 34:.1f}" dur="{rise_dur}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="opacity" values="1;0" dur="{rise_dur}s" repeatCount="indefinite"/>'
                    f"</circle>"
                )

        if row == 3 and col % 4 == 0:
            scanner_points.append(f"{cx:.1f},{cy:.1f}")

    # Isometric bounding platform edges
    p00 = (origin_x, origin_y - 6)
    p52_0 = (origin_x + 52 * half_w + 14, origin_y + 52 * half_h)
    p52_6 = (origin_x + 46 * half_w, origin_y + 58 * half_h + 10)
    p0_6 = (origin_x - 6 * half_w - 14, origin_y + 6 * half_h)
    deck_pts = (
        f"{p00[0]:.1f},{p00[1]:.1f} {p52_0[0]:.1f},{p52_0[1]:.1f} "
        f"{p52_6[0]:.1f},{p52_6[1]:.1f} {p0_6[0]:.1f},{p0_6[1]:.1f}"
    )

    # Diagonal animated laser scanner line spanning rows 0..6 moving from col 0 -> 52
    sx0, sy0 = origin_x, origin_y - 6
    sx1, sy1 = origin_x - 6 * half_w, origin_y + 6 * half_h + 6
    scan_dx = 52 * half_w
    scan_dy = 52 * half_h

    return f"""<svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05080f"/>
      <stop offset="55%" stop-color="#0a101d"/>
      <stop offset="100%" stop-color="#070a12"/>
    </linearGradient>
    <radialGradient id="nebulaRight" cx="82%" cy="62%" r="42%">
      <stop offset="0%" stop-color="#9333ea" stop-opacity="0.22"/>
      <stop offset="45%" stop-color="#06b6d4" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#05080f" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="nebulaLeft" cx="22%" cy="34%" r="36%">
      <stop offset="0%" stop-color="#10b981" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="#05080f" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="scanGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00f5d4" stop-opacity="0"/>
      <stop offset="50%" stop-color="#00f5d4" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="hudLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#2ee59d"/>
      <stop offset="50%" stop-color="#00f5d4"/>
      <stop offset="100%" stop-color="#c084fc"/>
    </linearGradient>
  </defs>

  <style>
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }}
    @keyframes padWave {{
      0%, 82%, 100% {{ opacity: 0.92; }}
      90% {{ opacity: 1.0; }}
    }}
    @keyframes towerBreathe {{
      0%, 100% {{ transform: translateY(0px); }}
      50% {{ transform: translateY(-2.4px); }}
    }}
    @keyframes livePulse {{
      0%, 100% {{ opacity: 1; r: 4; }}
      50% {{ opacity: 0.35; r: 5.5; }}
    }}
    .pad {{ animation: padWave 5.5s ease-in-out var(--d) infinite; }}
    .tower {{ animation: towerBreathe 3.8s ease-in-out var(--d) infinite; cursor: pointer; }}
    .live-dot {{ animation: livePulse 2s ease-in-out infinite; }}
  </style>

  <!-- Deep Obsidian Canvas + Atmospheric Glow -->
  <rect x="0" y="0" width="{width}" height="{height}" rx="14" fill="url(#bgGrad)" stroke="#1f2937" stroke-width="1.2"/>
  <rect x="0" y="0" width="{width}" height="{height}" rx="14" fill="url(#nebulaRight)"/>
  <rect x="0" y="0" width="{width}" height="{height}" rx="14" fill="url(#nebulaLeft)"/>

  <!-- Blueprint Corner Brackets -->
  <path d="M 14 26 L 14 14 L 26 14" fill="none" stroke="#00f5d4" stroke-width="1.6" stroke-opacity="0.7"/>
  <path d="M 774 14 L 786 14 L 786 26" fill="none" stroke="#c084fc" stroke-width="1.6" stroke-opacity="0.7"/>
  <path d="M 14 364 L 14 376 L 26 376" fill="none" stroke="#2ee59d" stroke-width="1.6" stroke-opacity="0.7"/>
  <path d="M 774 376 L 786 376 L 786 364" fill="none" stroke="#38bdf8" stroke-width="1.6" stroke-opacity="0.7"/>

  <!-- Top Telemetry HUD Header -->
  <circle cx="34" cy="36" r="4" fill="#2ee59d" class="live-dot"/>
  <text x="46" y="40" class="sans" font-size="14.5" font-weight="800" fill="#f8fafc" letter-spacing="0.4">3D ISOMETRIC CONTRIBUTION SKYLINE</text>
  <text x="46" y="56" class="mono" font-size="10" font-weight="600" fill="#94a3b8">53-WEEK TELEMETRY GRID · LOG-EXTRUSION HEIGHTS · {active_days} ACTIVE SPRINT DAYS</text>
  <rect x="28" y="65" width="320" height="1.8" rx="1" fill="url(#hudLine)" opacity="0.7"/>

  <!-- Top-Right 4 KPI Telemetry Chips -->
  <g transform="translate(412, 20)">
    <rect x="0" y="0" width="88" height="44" rx="8" fill="#0d1420" fill-opacity="0.9" stroke="#243044"/>
    <text x="10" y="16" class="mono" font-size="8.5" font-weight="700" fill="#94a3b8">1Y TOTAL</text>
    <text x="10" y="34" class="sans" font-size="15.5" font-weight="800" fill="#2ee59d">{total_contribs:,}</text>

    <rect x="94" y="0" width="88" height="44" rx="8" fill="#0d1420" fill-opacity="0.9" stroke="#243044"/>
    <text x="104" y="16" class="mono" font-size="8.5" font-weight="700" fill="#94a3b8">COMMITS</text>
    <text x="104" y="34" class="sans" font-size="15.5" font-weight="800" fill="#00f5d4">{total_commits:,}</text>

    <rect x="188" y="0" width="82" height="44" rx="8" fill="#0d1420" fill-opacity="0.9" stroke="#243044"/>
    <text x="198" y="16" class="mono" font-size="8.5" font-weight="700" fill="#94a3b8">PUBLIC REPOS</text>
    <text x="198" y="34" class="sans" font-size="15.5" font-weight="800" fill="#38bdf8">{total_repos}</text>

    <rect x="276" y="0" width="96" height="44" rx="8" fill="#160f26" fill-opacity="0.95" stroke="#7e22ce"/>
    <text x="286" y="16" class="mono" font-size="8.5" font-weight="700" fill="#d8b4fe">PEAK ({peak_date[5:]})</text>
    <text x="286" y="34" class="sans" font-size="15.5" font-weight="800" fill="#e9d5ff">{peak_count}/day</text>
  </g>

  <!-- Isometric Base Holographic Deck -->
  <polygon points="{deck_pts}" fill="#090e17" fill-opacity="0.88" stroke="#1e293b" stroke-width="1.2"/>

  <!-- 53x7 3D Isometric Voxels (Back-to-Front Painter Order) -->
  {"".join(voxel_elements)}

  <!-- Animated Holographic Laser Scanner Sweeping Across Weeks -->
  <g opacity="0.75">
    <line x1="{sx0:.1f}" y1="{sy0:.1f}" x2="{sx1:.1f}" y2="{sy1:.1f}" stroke="url(#scanGrad)" stroke-width="2.6">
      <animateTransform attributeName="transform" type="translate" values="0,0; {scan_dx:.1f},{scan_dy:.1f}; 0,0" dur="8s" repeatCount="indefinite"/>
    </line>
  </g>

  <!-- Floating Energy Beacons & Commit Packets on Peak Towers -->
  {"".join(beacon_elements)}

  <!-- Bottom Intensity Spectrum & Legend -->
  <g transform="translate(28, 348)">
    <rect x="0" y="0" width="744" height="24" rx="6" fill="#0b111c" fill-opacity="0.92" stroke="#1e293b"/>
    <text x="14" y="15.5" class="mono" font-size="9.5" font-weight="700" fill="#94a3b8">VOXEL INTENSITY:</text>

    <rect x="128" y="7" width="12" height="10" rx="2" fill="#131b26" stroke="#293548"/>
    <text x="145" y="15.5" class="mono" font-size="9" fill="#94a3b8">0 Idle</text>

    <rect x="200" y="7" width="12" height="10" rx="2" fill="#2ee59d"/>
    <text x="217" y="15.5" class="mono" font-size="9" fill="#cbd5e1">1–4 Low</text>

    <rect x="282" y="7" width="12" height="10" rx="2" fill="#00f5d4"/>
    <text x="299" y="15.5" class="mono" font-size="9" fill="#cbd5e1">5–15 Mid</text>

    <rect x="372" y="7" width="12" height="10" rx="2" fill="#38bdf8"/>
    <text x="389" y="15.5" class="mono" font-size="9" fill="#cbd5e1">16–45 Surge</text>

    <rect x="478" y="7" width="12" height="10" rx="2" fill="#c084fc"/>
    <text x="495" y="15.5" class="mono" font-size="9" fill="#e9d5ff">46–{peak_count}+ Peak Spire</text>

    <text x="730" y="15.5" text-anchor="end" class="mono" font-size="9" fill="#64748b">Hover any tower for date &amp; count</text>
  </g>
</svg>
"""


def main() -> None:
    user_data = fetch_github_telemetry(USERNAME)
    svg_text = build_svg(user_data)
    OUT_SVG.parent.mkdir(parents=True, exist_ok=True)
    OUT_SVG.write_text(svg_text, encoding="utf-8")
    print(f"Generated {OUT_SVG} ({OUT_SVG.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
