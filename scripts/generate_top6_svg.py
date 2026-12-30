"""Generate a 3x2 Pinned Top-6 Production Flagships Matrix SVG for GitHub profile."""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

OUT_SVG = Path(__file__).resolve().parent.parent / "assets" / "pinned_top6_matrix.svg"


def build_top6_svg() -> str:
    cards = [
        {
            "pin": "PIN 01",
            "tag": "DATA ENG",
            "color": "#2ee59d",
            "title": "GA4 Clickstream Warehouse",
            "sub": "60k events · 90 shards · UNNEST",
            "metric": "92.4% Pruning",
            "metric_sub": "16/16 dbt tests · $0.00 tie-out",
            "stack": ["BigQuery", "dbt-core", "DuckDB", "Docker"],
        },
        {
            "pin": "PIN 02",
            "tag": "CLINICAL BI",
            "color": "#00f5d4",
            "title": "Synthea Care-Gap Cockpit",
            "sub": "60k EHR encounters · 6.5k patients",
            "metric": "$4.76M Saved",
            "metric_sub": "+18.56 pp bias exposed via LODs",
            "stack": ["Tableau LOD", "DuckDB", "Pydantic", "FastAPI"],
        },
        {
            "pin": "PIN 03",
            "tag": "TREASURY BI",
            "color": "#f59e0b",
            "title": "Banking NIM & ALM Cockpit",
            "sub": "80-bank Star Schema · Live FDIC",
            "metric": "+59.45 bps",
            "metric_sub": "DAX Calc Groups · 302.9k rows/s",
            "stack": ["Power BI", "DAX / TOM", "RLS", "FastAPI"],
        },
        {
            "pin": "PIN 04",
            "tag": "CAUSAL ML",
            "color": "#c084fc",
            "title": "A/B, CUPED & Uplift Engine",
            "sub": "64k Hillstrom users · mSPRT stop",
            "metric": "187.77 Qini",
            "metric_sub": "-48.8% variance · 44 pytest (90%)",
            "stack": ["SciPy", "CUPED", "Sklearn", "FastAPI"],
        },
        {
            "pin": "PIN 05",
            "tag": "FINANCE CLOSE",
            "color": "#38bdf8",
            "title": "Automated 3-Way MIS Close",
            "sub": "15.6k orders ERP–Gateway–Bank",
            "metric": "0.0 Residual",
            "metric_sub": "112 breaks · 214.6k orders/s",
            "stack": ["DuckDB SQL", "OpenPyXL", "Pydantic", "Docker"],
        },
        {
            "pin": "PIN 06",
            "tag": "EXCEL & M",
            "color": "#fb7185",
            "title": "PowerQuery Control-Total Pack",
            "sub": "18 CSV/SAP/GBP'000 regional drops",
            "metric": "18/18 PASS",
            "metric_sub": "Rules R1–R6 · 8-tab formula pack",
            "stack": ["Power Query", "OpenPyXL", "Tableau", "Pytest"],
        },
    ]

    # 3x2 grid on 800x366 canvas
    card_w, card_h = 246, 148
    xs = [16, 277, 538]
    ys = [48, 206]

    cards_svg: list[str] = []
    for idx, c in enumerate(cards):
        col_i = idx % 3
        row_i = idx // 3
        x, y = xs[col_i], ys[row_i]
        accent = c["color"]

        pills_svg: list[str] = []
        px = x + 12
        for tag in c["stack"]:
            pw = max(44, len(tag) * 5.6 + 11)
            if px + pw > x + card_w - 8:
                break
            pills_svg.append(
                f'<rect x="{px:.1f}" y="{y + 118}" width="{pw:.1f}" height="18" rx="4.5" fill="#131b26" stroke="#243044"/>'
                f'<text x="{px + pw / 2:.1f}" y="{y + 130}" text-anchor="middle" class="chip-txt">{escape(tag)}</text>'
            )
            px += pw + 5

        cards_svg.append(
            f'<g class="pin-card">'
            f'<rect x="{x}" y="{y}" width="{card_w}" height="{card_h}" rx="10" fill="#090e17" stroke="#243044" stroke-width="1.2"/>'
            f'<rect x="{x + 12}" y="{y + 1}" width="{card_w - 24}" height="2.6" rx="1.3" fill="{accent}"/>'
            # Top meta row
            f'<rect x="{x + 12}" y="{y + 12}" width="44" height="15" rx="4" fill="{accent}" fill-opacity="0.16" stroke="{accent}" stroke-opacity="0.5"/>'
            f'<text x="{x + 34}" y="{y + 22.5}" text-anchor="middle" class="pin-id" fill="{accent}">{escape(c["pin"])}</text>'
            f'<text x="{x + card_w - 12}" y="{y + 22.5}" text-anchor="end" class="pin-tag" fill="#94a3b8">{escape(c["tag"])}</text>'
            # Title & sub
            f'<text x="{x + 12}" y="{y + 44}" class="card-title">{escape(c["title"])}</text>'
            f'<text x="{x + 12}" y="{y + 58}" class="card-sub">{escape(c["sub"])}</text>'
            # Metric highlight box
            f'<rect x="{x + 12}" y="{y + 68}" width="{card_w - 24}" height="40" rx="6" fill="#0d1420" stroke="#1e293b"/>'
            f'<circle cx="{x + 23}" cy="{y + 82}" r="3" fill="{accent}" class="pulse"/>'
            f'<text x="{x + 32}" y="{y + 86}" class="metric-val" fill="{accent}">{escape(c["metric"])}</text>'
            f'<text x="{x + 20}" y="{y + 100.5}" class="metric-sub">{escape(c["metric_sub"])}</text>'
            # Stack pills
            f'{"".join(pills_svg)}'
            f"</g>"
        )

    return f"""<svg viewBox="0 0 800 368" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bgTop6" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05080f"/>
      <stop offset="55%" stop-color="#09101c"/>
      <stop offset="100%" stop-color="#060911"/>
    </linearGradient>
    <linearGradient id="hdrBar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#2ee59d"/>
      <stop offset="35%" stop-color="#00f5d4"/>
      <stop offset="70%" stop-color="#c084fc"/>
      <stop offset="100%" stop-color="#fb7185"/>
    </linearGradient>
  </defs>

  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    .pin-id {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 8.2px; font-weight: 800; }}
    .pin-tag {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 8.4px; font-weight: 700; letter-spacing: 0.5px; }}
    .card-title {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 12.2px; font-weight: 800; fill: #f8fafc; }}
    .card-sub {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 8.6px; fill: #94a3b8; }}
    .metric-val {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 13px; font-weight: 800; }}
    .metric-sub {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 8.4px; fill: #cbd5e1; }}
    .chip-txt {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 8.2px; font-weight: 700; fill: #cbd5e1; }}
    @keyframes blinkDot {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.3; }}
    }}
    .pulse {{ animation: blinkDot 2.1s ease-in-out infinite; }}
  </style>

  <rect x="0" y="0" width="800" height="368" rx="14" fill="url(#bgTop6)" stroke="#1f2937" stroke-width="1.2"/>

  <!-- Top Header -->
  <circle cx="28" cy="24" r="3.6" fill="#2ee59d" class="pulse"/>
  <text x="40" y="28" class="sans" font-size="13.2" font-weight="800" fill="#f8fafc" letter-spacing="0.4">PINNED TOP-6 PRODUCTION FLAGSHIPS · LEVEL-10 CI</text>
  <text x="784" y="27.5" text-anchor="end" class="mono" font-size="8.6" font-weight="700" fill="#2ee59d">6/6 LIVE STREAMLIT · TABLEAU · PORTALS</text>
  <rect x="16" y="38" width="768" height="1.6" rx="0.8" fill="url(#hdrBar)" opacity="0.65"/>

  {"".join(cards_svg)}
</svg>
"""


def main() -> None:
    svg_text = build_top6_svg()
    OUT_SVG.parent.mkdir(parents=True, exist_ok=True)
    OUT_SVG.write_text(svg_text, encoding="utf-8")
    print(f"Generated {OUT_SVG} ({OUT_SVG.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
