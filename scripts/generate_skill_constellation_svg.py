"""Generate an animated Dual-Panel Proficiency Radar & Analytics Constellation SVG."""

from __future__ import annotations

import math
from pathlib import Path

OUT_SVG = Path(__file__).resolve().parent.parent / "assets" / "skill_radar_constellation.svg"


def build_skill_constellation_svg() -> str:
    # Left panel hexagonal radar centered at (188, 174), max radius 92
    cx, cy, r_max = 188.0, 176.0, 88.0
    axes = [
        ("SQL &amp; Lakehouse", 0.97, "#2ee59d"),
        ("Power BI &amp; DAX", 0.96, "#f59e0b"),
        ("Python &amp; DuckDB", 0.96, "#00f5d4"),
        ("CI &amp; Strict CSP", 0.94, "#38bdf8"),
        ("Quant &amp; XVA Risk", 0.92, "#c084fc"),
        ("Causal &amp; A/B Tests", 0.95, "#fb7185"),
    ]

    rings_svg: list[str] = []
    for ring_pct in (0.25, 0.5, 0.75, 1.0):
        pts = []
        r = r_max * ring_pct
        for i in range(6):
            ang = math.radians(-90 + i * 60)
            pts.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
        rings_svg.append(
            f'<polygon points="{" ".join(pts)}" fill="none" stroke="#1e293b" stroke-width="{1.2 if ring_pct == 1.0 else 0.85}"/>'
        )

    spokes_svg: list[str] = []
    poly_pts: list[str] = []
    dots_svg: list[str] = []
    for i, (lbl, score, col) in enumerate(axes):
        ang = math.radians(-90 + i * 60)
        ox = cx + r_max * math.cos(ang)
        oy = cy + r_max * math.sin(ang)
        vx = cx + r_max * score * math.cos(ang)
        vy = cy + r_max * score * math.sin(ang)
        lx = cx + (r_max + 20) * math.cos(ang)
        ly = cy + (r_max + 17) * math.sin(ang)
        anchor = "middle"
        if math.cos(ang) > 0.35:
            anchor = "start"
            lx = cx + (r_max + 10) * math.cos(ang)
        elif math.cos(ang) < -0.35:
            anchor = "end"
            lx = cx + (r_max + 10) * math.cos(ang)
        spokes_svg.append(f'<line x1="{cx}" y1="{cy}" x2="{ox:.1f}" y2="{oy:.1f}" stroke="#243044" stroke-width="0.9"/>')
        poly_pts.append(f"{vx:.1f},{vy:.1f}")
        dots_svg.append(f'<circle cx="{vx:.1f}" cy="{vy:.1f}" r="3.6" fill="{col}" stroke="#090e17" stroke-width="1"/>')
        pct_i = int(round(score * 100))
        spokes_svg.append(
            f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}" class="rad-lbl">{lbl}</text>'
            f'<text x="{lx:.1f}" y="{ly + 11:.1f}" text-anchor="{anchor}" class="rad-pct" fill="{col}">{pct_i}%</text>'
        )

    # Right panel: Interactive Domain Constellation Force Graph (x=408..784)
    center_x, center_y = 596.0, 178.0
    satellites = [
        ("BigQuery &amp; dbt", "92.4% Pruned", 596, 86, "#2ee59d", 3.1),
        ("Power BI PL-300", "DAX &amp; RLS", 718, 122, "#f59e0b", 3.6),
        ("500K×2 Portals", "10,000 Realms", 718, 236, "#c084fc", 2.9),
        ("FastAPI &amp; Docker", "Pydantic v2", 596, 274, "#38bdf8", 3.4),
        ("Causal &amp; Uplift", "mSPRT / CUPED", 474, 236, "#fb7185", 3.8),
        ("DuckDB &amp; Arrow", "302.9k rows/s", 474, 122, "#00f5d4", 2.7),
    ]
    conns_svg: list[str] = []
    sat_nodes_svg: list[str] = []
    for idx, (st, sub, sx, sy, col, dur) in enumerate(satellites):
        pid = f"cpath_{idx}"
        conns_svg.append(
            f'<path id="{pid}" d="M {center_x},{center_y} L {sx},{sy}" fill="none" stroke="{col}" stroke-width="1.3" stroke-opacity="0.45"/>'
            f'<circle r="2.6" fill="#ffffff"><animateMotion dur="{dur}s" repeatCount="indefinite"><mpath href="#{pid}"/></animateMotion></circle>'
        )
        sat_nodes_svg.append(
            f'<g transform="translate({sx - 56}, {sy - 18})">'
            f'<rect x="0" y="0" width="112" height="36" rx="7" fill="#0d1420" stroke="{col}" stroke-opacity="0.55" stroke-width="1.1"/>'
            f'<text x="56" y="15" text-anchor="middle" class="sat-t">{st}</text>'
            f'<text x="56" y="27.5" text-anchor="middle" class="sat-s" fill="{col}">{sub}</text>'
            f"</g>"
        )

    return f"""<svg viewBox="0 0 800 326" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="radBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05080f"/>
      <stop offset="55%" stop-color="#09101c"/>
      <stop offset="100%" stop-color="#060911"/>
    </linearGradient>
    <linearGradient id="polyFill" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00f5d4" stop-opacity="0.34"/>
      <stop offset="50%" stop-color="#38bdf8" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="#c084fc" stop-opacity="0.34"/>
    </linearGradient>
  </defs>

  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    .rad-lbl {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 9px; font-weight: 700; fill: #cbd5e1; }}
    .rad-pct {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 8.2px; font-weight: 800; }}
    .sat-t {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 9.2px; font-weight: 800; fill: #f8fafc; }}
    .sat-s {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 7.8px; font-weight: 700; }}
    @keyframes dotPulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    .dot-p {{ animation: dotPulse 1.8s ease-in-out infinite; }}
  </style>

  <rect x="0" y="0" width="800" height="326" rx="14" fill="url(#radBg)" stroke="#1f2937" stroke-width="1.2"/>

  <!-- LEFT PANEL: 6-Axis Competency Radar -->
  <g>
    <rect x="16" y="14" width="376" height="298" rx="11" fill="#090e17" stroke="#243044" stroke-width="1.3"/>
    <rect x="28" y="15" width="352" height="2.8" rx="1.4" fill="#00f5d4"/>
    <text x="30" y="38" class="sans" font-size="12.5" font-weight="800" fill="#f8fafc">6-AXIS ENGINEERING RADAR</text>
    <text x="378" y="37.5" text-anchor="end" class="mono" font-size="8.6" font-weight="700" fill="#00f5d4">VERIFIED DEPTH</text>
    <line x1="28" y1="48" x2="380" y2="48" stroke="#1e293b"/>

    {"".join(rings_svg)}
    {"".join(spokes_svg)}
    <polygon points="{" ".join(poly_pts)}" fill="url(#polyFill)" stroke="#00f5d4" stroke-width="1.8"/>
    {"".join(dots_svg)}

    <!-- Rotating Radar Sweep Ray -->
    <line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r_max}" stroke="#00f5d4" stroke-width="1.5" stroke-opacity="0.55">
      <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="8s" repeatCount="indefinite"/>
    </line>
  </g>

  <!-- RIGHT PANEL: Knowledge Constellation Mesh -->
  <g>
    <rect x="408" y="14" width="376" height="298" rx="11" fill="#090e17" stroke="#243044" stroke-width="1.3"/>
    <rect x="420" y="15" width="352" height="2.8" rx="1.4" fill="#c084fc"/>
    <text x="422" y="38" class="sans" font-size="12.5" font-weight="800" fill="#f8fafc">PRODUCTION CONSTELLATION MESH</text>
    <circle cx="686" cy="34" r="3" fill="#c084fc" class="dot-p"/>
    <text x="770" y="37.5" text-anchor="end" class="mono" font-size="8.6" font-weight="700" fill="#c084fc">64 APPS SYNCED</text>
    <line x1="420" y1="48" x2="772" y2="48" stroke="#1e293b"/>

    <circle cx="{center_x}" cy="{center_y}" r="96" fill="none" stroke="#1e293b" stroke-dasharray="4 6"/>
    {"".join(conns_svg)}
    {"".join(sat_nodes_svg)}

    <!-- Center Core Hub -->
    <circle cx="{center_x}" cy="{center_y}" r="36" fill="#0b1220" stroke="#00f5d4" stroke-width="1.8"/>
    <circle cx="{center_x}" cy="{center_y}" r="42" fill="none" stroke="#c084fc" stroke-width="1" stroke-dasharray="6 6">
      <animateTransform attributeName="transform" type="rotate" from="0 {center_x} {center_y}" to="360 {center_x} {center_y}" dur="18s" repeatCount="indefinite"/>
    </circle>
    <text x="{center_x}" y="{center_y - 3}" text-anchor="middle" class="sans" font-size="11.5" font-weight="900" fill="#ffffff">PYTHON</text>
    <text x="{center_x}" y="{center_y + 11}" text-anchor="middle" class="mono" font-size="7.8" font-weight="700" fill="#00f5d4">+ SQL CORE</text>
  </g>
</svg>
"""


def main() -> None:
    OUT_SVG.write_text(build_skill_constellation_svg(), encoding="utf-8")
    print(f"Generated {OUT_SVG} ({OUT_SVG.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
