"""Generate the Interactive 64-App Domain Atlas & Case Study Sandbox Showcase SVG."""

from __future__ import annotations

from pathlib import Path

OUT_SVG = Path(__file__).resolve().parent.parent / "assets" / "case_study_atlas.svg"


def build_case_study_atlas_svg() -> str:
    cases = [
        ("NETFLIX EDA", "Genre &amp; Geo Content Matrix", "Interactive Donut &amp; Cohort Filter", "#e50914", 16, 48),
        ("WALMART CLT", "Spend Confidence Intervals", "Live Central Limit Theorem Engine", "#38bdf8", 210, 48),
        ("AEROFIT PROFILER", "Treadmill Buyer Marginal Fit", "Conditional Bayes Probability Sim", "#2ee59d", 404, 48),
        ("YULU DEMAND", "Hourly Micro-Mobility Stats", "Live ANOVA / T-Test / Chi-Sq Lab", "#f59e0b", 598, 48),
    ]
    cases_svg: list[str] = []
    for title, sub, badge, col, x, y in cases:
        cases_svg.append(
            f'<g transform="translate({x}, {y})">'
            f'<rect x="0" y="0" width="186" height="92" rx="9" fill="#090e17" stroke="#243044" stroke-width="1.2"/>'
            f'<rect x="10" y="1" width="166" height="2.6" rx="1.3" fill="{col}"/>'
            f'<text x="12" y="24" class="cs-t" fill="{col}">{title}</text>'
            f'<text x="12" y="42" class="cs-s">{sub}</text>'
            f'<rect x="12" y="54" width="162" height="24" rx="5" fill="#0d1420" stroke="#1e293b"/>'
            f'<text x="93" y="69.5" text-anchor="middle" class="cs-b">{badge}</text>'
            f"</g>"
        )

    clusters = [
        ("Top-5 Docker + CI Flagships", 5, 64, "#2ee59d"),
        ("SaaS, Retail Merchandising &amp; Ops", 14, 64, "#f59e0b"),
        ("SQL, DuckDB &amp; Behavioral Warehouses", 9, 64, "#00f5d4"),
        ("Risk, Credit, Fraud &amp; SEC NLP", 6, 64, "#fb7185"),
        ("Healthcare Clinical &amp; Port BI", 6, 64, "#38bdf8"),
        ("Causal, Geo-Lift &amp; Bandits", 4, 64, "#c084fc"),
        ("Excel Power Query, Core DQ &amp; ML Cases", 20, 64, "#94a3b8"),
    ]
    bars_svg: list[str] = []
    for idx, (label, cnt, tot, col) in enumerate(clusters):
        col_i = idx % 2
        row_i = idx // 2
        bx = 18 + col_i * 384
        by = 166 + row_i * 36
        bar_w = round((cnt / 22.0) * 165.0, 1)
        bars_svg.append(
            f'<text x="{bx}" y="{by + 11}" class="cl-l">{label}</text>'
            f'<text x="{bx + 362}" y="{by + 11}" text-anchor="end" class="cl-v" fill="{col}">{cnt}/64 LIVE</text>'
            f'<rect x="{bx}" y="{by + 17}" width="362" height="6" rx="3" fill="#131b26"/>'
            f'<rect x="{bx}" y="{by + 17}" width="{round((cnt / 20.0) * 362.0, 1):.1f}" height="6" rx="3" fill="{col}" fill-opacity="0.88"/>'
        )
    _ = bar_w

    return f"""<svg viewBox="0 0 800 322" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="caBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05080f"/>
      <stop offset="55%" stop-color="#09101c"/>
      <stop offset="100%" stop-color="#060911"/>
    </linearGradient>
  </defs>

  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    .cs-t {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 10px; font-weight: 800; letter-spacing: 0.5px; }}
    .cs-s {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 9.8px; font-weight: 700; fill: #f8fafc; }}
    .cs-b {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 7.8px; font-weight: 700; fill: #cbd5e1; }}
    .cl-l {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 9.4px; font-weight: 600; fill: #cbd5e1; }}
    .cl-v {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 8.6px; font-weight: 800; }}
    @keyframes dotPulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
    .pulse {{ animation: dotPulse 1.9s ease-in-out infinite; }}
  </style>

  <rect x="0" y="0" width="800" height="322" rx="14" fill="url(#caBg)" stroke="#1f2937" stroke-width="1.2"/>
  <circle cx="28" cy="22" r="3.4" fill="#ff4b4b" class="pulse"/>
  <text x="40" y="26" class="sans" font-size="13" font-weight="800" fill="#f8fafc">64/64 STREAMLIT CLOUD APPS &amp; CASE STUDY SANDBOXES</text>
  <text x="784" y="25.5" text-anchor="end" class="mono" font-size="8.6" font-weight="700" fill="#2ee59d">100% REPO COVERAGE DEPLOYED</text>
  <line x1="16" y1="36" x2="784" y2="36" stroke="#1e293b"/>

  {"".join(cases_svg)}
  <text x="18" y="156" class="mono" font-size="8.8" font-weight="800" fill="#38bdf8">DOMAIN DEPLOYMENT BREAKDOWN (64 PRODUCTION APPS ACROSS 7 TRACKS)</text>
  {"".join(bars_svg)}
</svg>
"""


def main() -> None:
    OUT_SVG.write_text(build_case_study_atlas_svg(), encoding="utf-8")
    print(f"Generated {OUT_SVG} ({OUT_SVG.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
