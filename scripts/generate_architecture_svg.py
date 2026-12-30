"""Generate an animated 4-Stage Analytics & Decision Architecture SVG for GitHub profile."""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

OUT_SVG = Path(__file__).resolve().parent.parent / "assets" / "architecture_topology.svg"


def build_architecture_svg() -> str:
    stages = [
        {
            "num": "01",
            "title": "INGESTION & QA",
            "color": "#2ee59d",
            "glow": "rgba(46,229,157,0.18)",
            "x": 20,
            "w": 164,
            "nodes": [
                ("GA4 Nested JSONL", "90 Shards · Event Params"),
                ("EHR / FDIC / POS", "Multi-Layout CSV & XLSX"),
                ("Pydantic & Power M", "Rules R1–R6 · Contracts"),
            ],
            "footer": "0.00 Residual Integrity",
        },
        {
            "num": "02",
            "title": "CLOUD LAKEHOUSE",
            "color": "#00f5d4",
            "glow": "rgba(0,245,212,0.18)",
            "x": 218,
            "w": 164,
            "nodes": [
                ("Google BigQuery", "_TABLE_SUFFIX · UNNEST"),
                ("dbt-core Marts", "16/16 Schema Tests"),
                ("DuckDB / Polars", "302.9k rows/s · SCD-2"),
            ],
            "footer": "92.4% Byte Pruning",
        },
        {
            "num": "03",
            "title": "CAUSAL & RISK AI",
            "color": "#c084fc",
            "glow": "rgba(192,132,252,0.18)",
            "x": 416,
            "w": 164,
            "nodes": [
                ("A/B & Sequential", "mSPRT · CUPED · Holm/BH"),
                ("Causal & Uplift", "AIPW · DiD · Qini 187.8"),
                ("Credit & SIU Risk", "WoE/IV · KS 61.0% · Benford"),
            ],
            "footer": "-48.8% Variance Cut",
        },
        {
            "num": "04",
            "title": "DECISION PORTALS",
            "color": "#f59e0b",
            "glow": "rgba(245,158,11,0.18)",
            "x": 614,
            "w": 166,
            "nodes": [
                ("Power BI & Tableau", "DAX Calc Groups · LODs"),
                ("64 Streamlit & FastAPI", "Pydantic v2 · Excel MIS"),
                ("2×500K Sovereign Sites", "124 Engines + 498 Pavilions"),
            ],
            "footer": "10,000 Realms · 64 Apps",
        },
    ]

    stage_svg: list[str] = []
    for s in stages:
        x, w, col = s["x"], s["w"], s["color"]
        cx = x + w / 2
        nodes_svg: list[str] = []
        for idx, (n_title, n_sub) in enumerate(s["nodes"]):
            ny = 106 + idx * 58
            nodes_svg.append(
                f'<g class="node">'
                f'<rect x="{x + 10}" y="{ny}" width="{w - 20}" height="48" rx="7" fill="#0d1420" stroke="#243044" stroke-width="1"/>'
                f'<rect x="{x + 10}" y="{ny + 8}" width="2.8" height="32" rx="1.4" fill="{col}" opacity="0.9"/>'
                f'<text x="{x + 20}" y="{ny + 20}" class="node-title">{escape(n_title)}</text>'
                f'<text x="{x + 20}" y="{ny + 36}" class="node-sub">{escape(n_sub)}</text>'
                f"</g>"
            )

        stage_svg.append(
            f'<g class="stage">'
            f'<rect x="{x}" y="68" width="{w}" height="250" rx="11" fill="#090e17" stroke="#243044" stroke-width="1.3"/>'
            f'<rect x="{x + 12}" y="69" width="{w - 24}" height="2.8" rx="1.4" fill="{col}"/>'
            f'<rect x="{x + 10}" y="75" width="22" height="15" rx="4" fill="{col}" fill-opacity="0.16" stroke="{col}" stroke-opacity="0.55" stroke-width="0.8"/>'
            f'<text x="{x + 21}" y="85.5" text-anchor="middle" class="stage-num" fill="{col}">{s["num"]}</text>'
            f'<text x="{x + w - 10}" y="86" text-anchor="end" class="stage-title">{escape(s["title"])}</text>'
            f'<line x1="{x + 10}" y1="95" x2="{x + w - 10}" y2="95" stroke="#1e293b" stroke-width="1"/>'
            f'{"".join(nodes_svg)}'
            f'<rect x="{x + 10}" y="284" width="{w - 20}" height="24" rx="6" fill="#0f172a" stroke="{col}" stroke-opacity="0.45"/>'
            f'<text x="{cx:.1f}" y="299.5" text-anchor="middle" class="footer-txt" fill="{col}">{s["footer"]}</text>'
            f"</g>"
        )

    # Animated Bezier conduits connecting stages across the 3 horizontal gaps
    conduit_defs: list[str] = []
    conduit_paths: list[str] = []
    gaps = [
        (184, 218, "#2ee59d", "#00f5d4", "g1"),
        (382, 416, "#00f5d4", "#c084fc", "g2"),
        (580, 614, "#c084fc", "#f59e0b", "g3"),
    ]
    lane_ys = [130, 188, 246]
    for x1, x2, c1, c2, g_id in gaps:
        mx = (x1 + x2) / 2
        conduit_defs.append(
            f'<linearGradient id="grad_{g_id}" x1="0%" y1="0%" x2="100%" y2="0%">'
            f'<stop offset="0%" stop-color="{c1}"/>'
            f'<stop offset="100%" stop-color="{c2}"/>'
            f"</linearGradient>"
        )
        for l_idx, ly in enumerate(lane_ys):
            p_id = f"p_{g_id}_{l_idx}"
            # Subtle wave curves across gap
            dy_off = -8 if l_idx == 0 else (0 if l_idx == 1 else 8)
            d_path = f"M {x1},{ly} C {mx},{ly + dy_off} {mx},{ly - dy_off} {x2},{ly}"
            dur = round(1.8 + l_idx * 0.45, 2)
            begin = round((l_idx * 0.4) + (0.25 if g_id == "g2" else (0.5 if g_id == "g3" else 0)), 2)
            conduit_paths.append(
                f'<path id="{p_id}" d="{d_path}" fill="none" stroke="url(#grad_{g_id})" stroke-width="1.6" stroke-opacity="0.55"/>'
                f'<circle r="2.7" fill="#ffffff">'
                f'<animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite">'
                f'<mpath href="#{p_id}"/>'
                f"</animateMotion>"
                f"</circle>"
                f'<circle r="5" fill="{c2}" opacity="0.35">'
                f'<animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite">'
                f'<mpath href="#{p_id}"/>'
                f"</animateMotion>"
                f"</circle>"
            )

    # Bottom closed-loop audit bus from Stage 4 bottom back to Stage 1 bottom
    loop_path = "M 697,318 L 697,354 Q 697,366 685,366 L 114,366 Q 102,366 102,354 L 102,318"

    return f"""<svg viewBox="0 0 800 398" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bgMain" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05080f"/>
      <stop offset="50%" stop-color="#09101c"/>
      <stop offset="100%" stop-color="#060911"/>
    </linearGradient>
    <linearGradient id="topRule" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#2ee59d"/>
      <stop offset="35%" stop-color="#00f5d4"/>
      <stop offset="70%" stop-color="#c084fc"/>
      <stop offset="100%" stop-color="#f59e0b"/>
    </linearGradient>
    <linearGradient id="loopGrad" x1="100%" y1="0%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#f59e0b"/>
      <stop offset="50%" stop-color="#c084fc"/>
      <stop offset="100%" stop-color="#2ee59d"/>
    </linearGradient>
    <pattern id="gridDots" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="0.9" fill="#1e293b" opacity="0.65"/>
    </pattern>
    {"".join(conduit_defs)}
  </defs>

  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    .stage-num {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 9px; font-weight: 800; letter-spacing: 0.7px; }}
    .stage-title {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 9.2px; font-weight: 800; fill: #e2e8f0; letter-spacing: 0.35px; }}
    .node-title {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 11px; font-weight: 700; fill: #f8fafc; }}
    .node-sub {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 8.8px; font-weight: 500; fill: #94a3b8; }}
    .footer-txt {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 9.2px; font-weight: 700; }}
    @keyframes blink {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    .live-dot {{ animation: blink 1.8s ease-in-out infinite; }}
  </style>

  <!-- Canvas Background & Blueprint Matrix Dots -->
  <rect x="0" y="0" width="800" height="398" rx="14" fill="url(#bgMain)" stroke="#1f2937" stroke-width="1.2"/>
  <rect x="8" y="8" width="784" height="382" rx="10" fill="url(#gridDots)"/>

  <!-- HUD Header -->
  <circle cx="30" cy="31" r="4" fill="#2ee59d" class="live-dot"/>
  <text x="42" y="35" class="sans" font-size="14" font-weight="800" fill="#f8fafc" letter-spacing="0.4">ANALYTICS &amp; DECISION ARCHITECTURE</text>
  <text x="42" y="50" class="mono" font-size="9.5" font-weight="600" fill="#94a3b8">END-TO-END PRODUCTION DATAFLOW · INGESTION TO EXECUTIVE IMPACT</text>

  <rect x="596" y="18" width="184" height="28" rx="7" fill="#0d1420" stroke="#2ee59d" stroke-opacity="0.55"/>
  <circle cx="611" cy="32" r="3" fill="#2ee59d" class="live-dot"/>
  <text x="622" y="35.5" class="mono" font-size="9.5" font-weight="700" fill="#e2e8f0">64 REPOS · 100% LIVE</text>

  <rect x="20" y="58" width="760" height="1.6" rx="0.8" fill="url(#topRule)" opacity="0.65"/>

  <!-- Animated Conduit Connections -->
  {"".join(conduit_paths)}

  <!-- 4 Production Stages -->
  {"".join(stage_svg)}

  <!-- Closed-Loop Governance & Telemetry Feedback Bus -->
  <path id="auditLoop" d="{loop_path}" fill="none" stroke="url(#loopGrad)" stroke-width="1.8" stroke-dasharray="5 4" stroke-opacity="0.7"/>
  <polygon points="102,318 98,325 106,325" fill="#2ee59d"/>

  <circle r="3" fill="#f59e0b">
    <animateMotion dur="5.5s" repeatCount="indefinite">
      <mpath href="#auditLoop"/>
    </animateMotion>
  </circle>
  <circle r="3" fill="#c084fc">
    <animateMotion dur="5.5s" begin="2.75s" repeatCount="indefinite">
      <mpath href="#auditLoop"/>
    </animateMotion>
  </circle>

  <rect x="196" y="353" width="408" height="24" rx="12" fill="#090e17" stroke="#334155" stroke-width="1.1"/>
  <text x="400" y="368.5" text-anchor="middle" class="mono" font-size="9.2" font-weight="700" fill="#cbd5e1">CLOSED-LOOP QA: PSI DRIFT · CONTROL-TOTAL GATE · 90–95%+ PYTEST CI</text>
</svg>
"""


def main() -> None:
    svg_text = build_architecture_svg()
    OUT_SVG.parent.mkdir(parents=True, exist_ok=True)
    OUT_SVG.write_text(svg_text, encoding="utf-8")
    print(f"Generated {OUT_SVG} ({OUT_SVG.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
