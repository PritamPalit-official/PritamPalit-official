"""Generate an animated 3D Multi-Year Career & Contribution Velocity Footer SVG (2022-2026)."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path
from xml.sax.saxutils import escape

USERNAME = "PritamPalit-official"
OUT_SVG = Path(__file__).resolve().parent.parent / "assets" / "multiyear_3d_footer.svg"


def fetch_yearly_totals(username: str) -> dict[int, tuple[int, int, int]]:
    totals: dict[int, tuple[int, int, int]] = {}
    for y in (2022, 2023, 2024, 2025, 2026):
        q = (
            f'query {{ user(login: "{username}") {{ '
            f'contributionsCollection(from: "{y}-01-01T00:00:00Z", to: "{y}-12-31T23:59:59Z") {{ '
            "totalCommitContributions totalRepositoryContributions "
            "contributionCalendar { totalContributions } } } }"
        )
        raw = subprocess.check_output(["gh", "api", "graphql", "-f", f"query={q}"], text=True)
        cc = json.loads(raw)["data"]["user"]["contributionsCollection"]
        totals[y] = (
            int(cc["contributionCalendar"]["totalContributions"]),
            int(cc["totalCommitContributions"]),
            int(cc["totalRepositoryContributions"]),
        )
    return totals


def _iso_pillar(cx: float, cy: float, h: float, w: float = 24.0, d: float = 10.0, top_c: str = "#00f5d4", left_c: str = "#00a896", right_c: str = "#026761") -> str:
    # Base diamond at (cx, cy)
    bx_t, by_t = cx, cy - d
    bx_r, by_r = cx + w, cy
    bx_b, by_b = cx, cy + d
    bx_l, by_l = cx - w, cy

    tx_t, ty_t = bx_t, by_t - h
    tx_r, ty_r = bx_r, by_r - h
    tx_b, ty_b = bx_b, by_b - h
    tx_l, ty_l = bx_l, by_l - h

    left_pts = f"{tx_l:.1f},{ty_l:.1f} {tx_b:.1f},{ty_b:.1f} {bx_b:.1f},{by_b:.1f} {bx_l:.1f},{by_l:.1f}"
    right_pts = f"{tx_b:.1f},{ty_b:.1f} {tx_r:.1f},{ty_r:.1f} {bx_r:.1f},{by_r:.1f} {bx_b:.1f},{by_b:.1f}"
    top_pts = f"{tx_t:.1f},{ty_t:.1f} {tx_r:.1f},{ty_r:.1f} {tx_b:.1f},{ty_b:.1f} {tx_l:.1f},{ty_l:.1f}"
    return (
        f'<polygon points="{left_pts}" fill="{left_c}" stroke="#06090f" stroke-width="0.6"/>'
        f'<polygon points="{right_pts}" fill="{right_c}" stroke="#06090f" stroke-width="0.6"/>'
        f'<polygon points="{top_pts}" fill="{top_c}" stroke="#ffffff" stroke-opacity="0.4" stroke-width="0.6"/>'
    )


def build_footer_svg(yearly: dict[int, tuple[int, int, int]]) -> str:
    c25, _, r25 = yearly[2025]
    c26, cm26, r26 = yearly[2026]
    yoy_mult = max(1, round(c26 / max(1, c25)))

    milestones = [
        (2022, 118, 204, 18.0, "Coding Ninjas", "+20% Eng · +15% CTR", "#38bdf8", "#0284c7", "#075985"),
        (2023, 258, 204, 26.0, "ECE & SQL Core", "ML & Stats Foundations", "#2ee59d", "#159a67", "#0b5f41"),
        (2024, 398, 204, 42.0, "HDFC Life Analyst", "-30% TAT · +12% Qual", "#00f5d4", "#00a896", "#026761"),
        (2025, 538, 204, 62.0, f"{c25} Contribs · {r25} Repos", "Portfolio Foundations", "#f59e0b", "#b45309", "#78350f"),
        (2026, 682, 204, 108.0, f"{c26} Contribs · {r26}+ Repos", f"{yoy_mult}x Velocity · 10K Realms · 64 Apps", "#c084fc", "#7e22ce", "#4c1d95"),
    ]

    pillars_svg: list[str] = []
    curve_pts: list[tuple[float, float]] = []
    for idx, (yr, cx, cy, h, m_title, m_sub, tc, lc, rc) in enumerate(milestones):
        delay = round(idx * 0.35, 2)
        pillars_svg.append(
            f'<g class="pillar" style="--d:{delay}s">'
            f'{_iso_pillar(cx, cy, h, top_c=tc, left_c=lc, right_c=rc)}'
            f'<text x="{cx}" y="{cy - h - 18:.1f}" text-anchor="middle" class="yr-val" fill="{tc}">{yr}</text>'
            f'<text x="{cx}" y="{cy + 24}" text-anchor="middle" class="m-title">{escape(m_title)}</text>'
            f'<text x="{cx}" y="{cy + 36.5}" text-anchor="middle" class="m-sub">{escape(m_sub)}</text>'
            f"</g>"
        )
        curve_pts.append((cx, cy - h - 6))

    path_d = (
        f"M {curve_pts[0][0]:.1f},{curve_pts[0][1]:.1f} "
        f"L {curve_pts[1][0]:.1f},{curve_pts[1][1]:.1f} "
        f"L {curve_pts[2][0]:.1f},{curve_pts[2][1]:.1f} "
        f"L {curve_pts[3][0]:.1f},{curve_pts[3][1]:.1f} "
        f"Q 610,{curve_pts[3][1] - 10:.1f} {curve_pts[4][0]:.1f},{curve_pts[4][1]:.1f}"
    )

    return f"""<svg viewBox="0 0 800 256" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bgFoot" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05080f"/>
      <stop offset="55%" stop-color="#09101c"/>
      <stop offset="100%" stop-color="#060911"/>
    </linearGradient>
    <linearGradient id="trajGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="50%" stop-color="#00f5d4"/>
      <stop offset="100%" stop-color="#c084fc"/>
    </linearGradient>
    <radialGradient id="peakAura" cx="85%" cy="48%" r="34%">
      <stop offset="0%" stop-color="#9333ea" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#05080f" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    .yr-val {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 11px; font-weight: 800; }}
    .m-title {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 10px; font-weight: 700; fill: #f8fafc; }}
    .m-sub {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 8px; fill: #94a3b8; }}
    @keyframes floatPillar {{
      0%, 100% {{ transform: translateY(0px); }}
      50% {{ transform: translateY(-2.5px); }}
    }}
    @keyframes pulseBeacon {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.3; }}
    }}
    .pillar {{ animation: floatPillar 4s ease-in-out var(--d) infinite; }}
    .live-dot {{ animation: pulseBeacon 2s ease-in-out infinite; }}
  </style>

  <rect x="0" y="0" width="800" height="256" rx="14" fill="url(#bgFoot)" stroke="#1f2937" stroke-width="1.2"/>
  <rect x="0" y="0" width="800" height="256" rx="14" fill="url(#peakAura)"/>

  <!-- Top Bar -->
  <circle cx="28" cy="24" r="3.6" fill="#c084fc" class="live-dot"/>
  <text x="40" y="28" class="sans" font-size="13.2" font-weight="800" fill="#f8fafc" letter-spacing="0.4">2022–2026 MULTI-YEAR 3D VELOCITY HORIZON</text>
  <text x="784" y="27.5" text-anchor="end" class="mono" font-size="9" font-weight="700" fill="#c084fc">{yoy_mult}× YOY GITHUB ACCELERATION · {cm26}+ COMMITS IN 2026</text>
  <rect x="16" y="38" width="768" height="1.5" rx="0.75" fill="url(#trajGrad)" opacity="0.65"/>

  <!-- Isometric Runway Platform -->
  <polygon points="48,196 742,196 774,218 26,218" fill="#0b111c" stroke="#1e293b" stroke-width="1.1"/>

  <!-- Animated Bezier Velocity Trajectory Arc -->
  <path id="velPath" d="{path_d}" fill="none" stroke="url(#trajGrad)" stroke-width="2" stroke-dasharray="5 4" stroke-opacity="0.75"/>
  <circle r="3.5" fill="#ffffff">
    <animateMotion dur="4.2s" repeatCount="indefinite"><mpath href="#velPath"/></animateMotion>
  </circle>
  <circle r="6" fill="#c084fc" opacity="0.35">
    <animateMotion dur="4.2s" repeatCount="indefinite"><mpath href="#velPath"/></animateMotion>
  </circle>

  <!-- 5 Isometric 3D Milestone Pillars -->
  {"".join(pillars_svg)}
</svg>
"""


def main() -> None:
    yearly = fetch_yearly_totals(USERNAME)
    svg = build_footer_svg(yearly)
    OUT_SVG.write_text(svg, encoding="utf-8")
    print(f"Generated {OUT_SVG} ({OUT_SVG.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
