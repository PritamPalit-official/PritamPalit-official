"""Generate the Executive Hiring & Recruiter Evaluation Command Deck SVG."""

from __future__ import annotations

from pathlib import Path

OUT_SVG = Path(__file__).resolve().parent.parent / "assets" / "recruiter_command_deck.svg"


def build_recruiter_deck_svg() -> str:
    tracks = [
        ("DATA ANALYST", "SQL + Python + Excel MIS", "-30% TAT · +12% Lead Qual", "#38bdf8", 74),
        ("ANALYTICS ENGINEER", "BigQuery + dbt + DuckDB", "92.4% Pruned · 16/16 Tests", "#2ee59d", 118),
        ("BI &amp; MIS ARCHITECT", "MS PL-300 DAX + Tableau", "Calc Groups · Rules R1–R6", "#f59e0b", 162),
        ("RISK &amp; CAUSAL AI", "mSPRT + CUPED + Credit/XVA", "187.8 Qini · PR-AUC 0.956", "#c084fc", 206),
    ]
    tracks_svg: list[str] = []
    for role, stack, proof, col, y in tracks:
        tracks_svg.append(
            f'<rect x="28" y="{y}" width="352" height="36" rx="7" fill="#0d1420" stroke="#1e293b"/>'
            f'<rect x="28" y="{y + 6}" width="3" height="24" rx="1.5" fill="{col}"/>'
            f'<text x="38" y="{y + 15.5}" class="r-role" fill="{col}">{role}</text>'
            f'<text x="38" y="{y + 29}" class="r-stack">{stack}</text>'
            f'<text x="370" y="{y + 22}" text-anchor="end" class="r-proof">{proof}</text>'
        )

    slas = [
        ("Portfolio Scale", "10,000 Realms · 2 × 500K Sites", "#00f5d4"),
        ("Live Deployments", "64 / 64 Streamlit + Tableau", "#2ee59d"),
        ("Test Discipline", "90–95% Pytest Cov + Docker", "#38bdf8"),
        ("Notice / Status", "Bengaluru · Immediate Joiner", "#fde047"),
    ]
    slas_svg: list[str] = []
    for idx, (k, v, col) in enumerate(slas):
        y = 74 + idx * 44
        slas_svg.append(
            f'<rect x="420" y="{y}" width="352" height="36" rx="7" fill="#0d1420" stroke="#1e293b"/>'
            f'<circle cx="432" cy="{y + 18}" r="3" fill="{col}"/>'
            f'<text x="442" y="{y + 21.5}" class="s-k">{k}</text>'
            f'<text x="762" y="{y + 21.5}" text-anchor="end" class="s-v" fill="{col}">{v}</text>'
        )

    return f"""<svg viewBox="0 0 800 258" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="rcBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05080f"/>
      <stop offset="55%" stop-color="#09101c"/>
      <stop offset="100%" stop-color="#060911"/>
    </linearGradient>
    <linearGradient id="rcRule" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="50%" stop-color="#2ee59d"/>
      <stop offset="100%" stop-color="#f59e0b"/>
    </linearGradient>
  </defs>

  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    .r-role {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 9px; font-weight: 800; }}
    .r-stack {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 8.8px; fill: #94a3b8; }}
    .r-proof {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 8.6px; font-weight: 700; fill: #e2e8f0; }}
    .s-k {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 9.8px; font-weight: 700; fill: #cbd5e1; }}
    .s-v {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 9.2px; font-weight: 800; }}
    @keyframes dotPulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
    .pulse {{ animation: dotPulse 1.8s ease-in-out infinite; }}
  </style>

  <rect x="0" y="0" width="800" height="258" rx="14" fill="url(#rcBg)" stroke="#1f2937" stroke-width="1.2"/>

  <!-- Left Box -->
  <rect x="16" y="14" width="376" height="230" rx="11" fill="#090e17" stroke="#243044" stroke-width="1.3"/>
  <rect x="28" y="15" width="352" height="2.6" rx="1.3" fill="url(#rcRule)"/>
  <text x="28" y="38" class="sans" font-size="12.5" font-weight="800" fill="#f8fafc">RECRUITER ROLE READINESS</text>
  <text x="380" y="37.5" text-anchor="end" class="mono" font-size="8.4" font-weight="700" fill="#38bdf8">4 TRACKS READY</text>
  <line x1="28" y1="48" x2="380" y2="48" stroke="#1e293b"/>
  {"".join(tracks_svg)}

  <!-- Right Box -->
  <rect x="408" y="14" width="376" height="230" rx="11" fill="#090e17" stroke="#243044" stroke-width="1.3"/>
  <rect x="420" y="15" width="352" height="2.6" rx="1.3" fill="#2ee59d"/>
  <circle cx="430" cy="34" r="3.2" fill="#2ee59d" class="pulse"/>
  <text x="441" y="38" class="sans" font-size="12.5" font-weight="800" fill="#f8fafc">VERIFIED SLA &amp; DISPATCH</text>
  <text x="772" y="37.5" text-anchor="end" class="mono" font-size="8.4" font-weight="700" fill="#2ee59d">OPEN TO HIRE</text>
  <line x1="420" y1="48" x2="772" y2="48" stroke="#1e293b"/>
  {"".join(slas_svg)}
</svg>
"""


def main() -> None:
    OUT_SVG.write_text(build_recruiter_deck_svg(), encoding="utf-8")
    print(f"Generated {OUT_SVG} ({OUT_SVG.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
