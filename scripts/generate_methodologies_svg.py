"""Rebuild methodologies.svg into a 6-Stage Tier-30 Engineering Governance Standard Grid."""

from __future__ import annotations

from pathlib import Path

OUT_SVG = Path(__file__).resolve().parent.parent / "assets" / "methodologies.svg"


def build_methodologies_svg() -> str:
    cards = [
        ("01", "SCHEMA CONTRACTS", "Pydantic v2 + dbt 16/16 Tests", "Quarantines null keys &amp; negative rev", "#2ee59d"),
        ("02", "QUERY PRUNING", "BigQuery + Arrow + ZSTD", "92.4% byte cut · 302.9k rows/s", "#00f5d4"),
        ("03", "CAUSAL &amp; mSPRT", "CUPED + DR-IPS + Rosenbaum Γ", "-48.8% variance · unbiased uplift", "#c084fc"),
        ("04", "RECONCILIATION", "3-Way ERP Close + MUS Taint", "$0.00 / ₹0.00 parity tie-out proof", "#38bdf8"),
        ("05", "ENTERPRISE BI", "Power BI TOM RLS + Nested LOD", "Calc Groups · Rules R1–R6 guards", "#f59e0b"),
        ("06", "STRICT CSP &amp; CI", "Docker + Pytest 95% + Playwright", "script-src 'self' · zero eval drift", "#fb7185"),
    ]
    cw, ch = 246, 94
    xs = [16, 277, 538]
    ys = [48, 154]

    cards_svg: list[str] = []
    for idx, (num, title, sub, proof, col) in enumerate(cards):
        x = xs[idx % 3]
        y = ys[idx // 3]
        cards_svg.append(
            f'<g transform="translate({x}, {y})">'
            f'<rect x="0" y="0" width="{cw}" height="{ch}" rx="10" fill="#090e17" stroke="#243044" stroke-width="1.2"/>'
            f'<rect x="12" y="1" width="{cw - 24}" height="2.6" rx="1.3" fill="{col}"/>'
            f'<rect x="12" y="12" width="24" height="16" rx="4" fill="{col}" fill-opacity="0.16" stroke="{col}" stroke-opacity="0.5"/>'
            f'<text x="24" y="23" text-anchor="middle" class="c-num" fill="{col}">{num}</text>'
            f'<text x="44" y="23.5" class="c-title">{title}</text>'
            f'<text x="12" y="45" class="c-sub">{sub}</text>'
            f'<rect x="12" y="56" width="{cw - 24}" height="26" rx="6" fill="#0d1420" stroke="#1e293b"/>'
            f'<circle cx="22" cy="69" r="2.8" fill="{col}"/>'
            f'<text x="31" y="72.5" class="c-proof">{proof}</text>'
            f"</g>"
        )

    return f"""<svg viewBox="0 0 800 264" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="mBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05080f"/>
      <stop offset="55%" stop-color="#09101c"/>
      <stop offset="100%" stop-color="#060911"/>
    </linearGradient>
    <linearGradient id="mRule" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#2ee59d"/>
      <stop offset="50%" stop-color="#c084fc"/>
      <stop offset="100%" stop-color="#f59e0b"/>
    </linearGradient>
  </defs>

  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    .c-num {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 8.6px; font-weight: 800; }}
    .c-title {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 11.2px; font-weight: 800; fill: #f8fafc; }}
    .c-sub {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 8.6px; fill: #94a3b8; }}
    .c-proof {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 9px; font-weight: 600; fill: #e2e8f0; }}
    @keyframes dotPulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
    .pulse {{ animation: dotPulse 1.9s ease-in-out infinite; }}
  </style>

  <rect x="0" y="0" width="800" height="264" rx="14" fill="url(#mBg)" stroke="#1f2937" stroke-width="1.2"/>
  <circle cx="28" cy="22" r="3.4" fill="#2ee59d" class="pulse"/>
  <text x="40" y="26" class="sans" font-size="13" font-weight="800" fill="#f8fafc">6-STAGE PRODUCTION ANALYTICS ENGINEERING STANDARD</text>
  <text x="784" y="25.5" text-anchor="end" class="mono" font-size="8.6" font-weight="700" fill="#2ee59d">ENFORCED ACROSS 64 APPS</text>
  <rect x="16" y="36" width="768" height="1.5" rx="0.75" fill="url(#mRule)" opacity="0.68"/>

  {"".join(cards_svg)}
</svg>
"""


def main() -> None:
    OUT_SVG.write_text(build_methodologies_svg(), encoding="utf-8")
    print(f"Generated {OUT_SVG} ({OUT_SVG.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
