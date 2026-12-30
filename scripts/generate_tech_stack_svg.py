"""Generate the 4-Pillar Tier-30 Technical Stack & Verified Proof Matrix SVG."""

from __future__ import annotations

from pathlib import Path

OUT_SVG = Path(__file__).resolve().parent.parent / "assets" / "tech_stack_matrix.svg"


def build_tech_stack_svg() -> str:
    return """<svg viewBox="0 0 800 374" xmlns="http://www.w3.org/2000/svg">
  <style>
    .pillar-bg { transition: stroke 0.25s ease, fill 0.25s ease; }
    .title { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-weight: 800; font-size: 13px; fill: #f0f6fc; }
    .tag { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-weight: 700; font-size: 9px; letter-spacing: 0.6px; }
    .sub { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-weight: 500; font-size: 10.2px; fill: #8b949e; }
    .pill-bg { fill: #131b26; stroke: #2a3444; stroke-width: 1; }
    .pill-txt { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-weight: 600; font-size: 9.6px; fill: #e6edf3; }
    .proof-bg { fill: #0d1420; stroke: #1e293b; stroke-width: 1; }
    .proof-txt { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-weight: 600; font-size: 8.8px; fill: #cbd5e1; }
  </style>

  <rect x="0" y="0" width="800" height="374" rx="14" fill="#060911" stroke="#1f2937" stroke-width="1.2"/>

  <!-- PILLAR 1: SQL, Cloud Lakehouse & Compression -->
  <g transform="translate(16, 14)">
    <rect x="0" y="0" width="376" height="166" rx="11" fill="#090e17" stroke="#243044" stroke-width="1.3"/>
    <rect x="16" y="1" width="344" height="2.8" rx="1.4" fill="#2ee59d"/>
    <text x="16" y="27" class="title">SQL, Cloud Lakehouse &amp; ZSTD Storage</text>
    <text x="360" y="26" text-anchor="end" class="tag" fill="#2ee59d">WAREHOUSE</text>
    <text x="16" y="44" class="sub">Partitioned marts, incremental dbt tests &amp; out-of-core engines</text>

    <rect class="pill-bg" x="16" y="56" width="112" height="24" rx="6"/><text x="72" y="72" text-anchor="middle" class="pill-txt">Google BigQuery</text>
    <rect class="pill-bg" x="136" y="56" width="82" height="24" rx="6"/><text x="177" y="72" text-anchor="middle" class="pill-txt">DuckDB SQL</text>
    <rect class="pill-bg" x="226" y="56" width="70" height="24" rx="6"/><text x="261" y="72" text-anchor="middle" class="pill-txt">dbt-core</text>
    <rect class="pill-bg" x="304" y="56" width="56" height="24" rx="6"/><text x="332" y="72" text-anchor="middle" class="pill-txt">Polars</text>

    <rect class="pill-bg" x="16" y="88" width="88" height="24" rx="6"/><text x="60" y="104" text-anchor="middle" class="pill-txt">Iceberg / Ray</text>
    <rect class="pill-bg" x="112" y="88" width="72" height="24" rx="6"/><text x="148" y="104" text-anchor="middle" class="pill-txt">Arrow IPC</text>
    <rect class="pill-bg" x="192" y="88" width="86" height="24" rx="6"/><text x="235" y="104" text-anchor="middle" class="pill-txt">Star Schema</text>
    <rect class="pill-bg" x="286" y="88" width="74" height="24" rx="6"/><text x="323" y="104" text-anchor="middle" class="pill-txt">SCD-2 / AQE</text>

    <rect class="proof-bg" x="16" y="124" width="344" height="26" rx="6"/>
    <circle cx="28" cy="137" r="3.2" fill="#2ee59d"/>
    <text x="38" y="140.5" class="proof-txt">92.4% BigQuery pruning · 16/16 dbt tests · 302.9k rows/s</text>
  </g>

  <!-- PILLAR 2: Enterprise BI, Excel & SOX Governance -->
  <g transform="translate(408, 14)">
    <rect x="0" y="0" width="376" height="166" rx="11" fill="#090e17" stroke="#243044" stroke-width="1.3"/>
    <rect x="16" y="1" width="344" height="2.8" rx="1.4" fill="#f59e0b"/>
    <text x="16" y="27" class="title">Enterprise BI, Excel MIS &amp; SOX Audit</text>
    <text x="360" y="26" text-anchor="end" class="tag" fill="#f59e0b">PL-300 BI</text>
    <text x="16" y="44" class="sub">DAX calc groups, RLS security, MUS sampling &amp; parity contracts</text>

    <rect class="pill-bg" x="16" y="56" width="120" height="24" rx="6"/><text x="76" y="72" text-anchor="middle" class="pill-txt">Power BI (PL-300)</text>
    <rect class="pill-bg" x="144" y="56" width="104" height="24" rx="6"/><text x="196" y="72" text-anchor="middle" class="pill-txt">Tableau LODs</text>
    <rect class="pill-bg" x="256" y="56" width="104" height="24" rx="6"/><text x="308" y="72" text-anchor="middle" class="pill-txt">Power Query M</text>

    <rect class="pill-bg" x="16" y="88" width="96" height="24" rx="6"/><text x="64" y="104" text-anchor="middle" class="pill-txt">DAX / TOM RLS</text>
    <rect class="pill-bg" x="120" y="88" width="84" height="24" rx="6"/><text x="162" y="104" text-anchor="middle" class="pill-txt">OpenPyXL</text>
    <rect class="pill-bg" x="212" y="88" width="76" height="24" rx="6"/><text x="250" y="104" text-anchor="middle" class="pill-txt">SOX / MUS</text>
    <rect class="pill-bg" x="296" y="88" width="64" height="24" rx="6"/><text x="328" y="104" text-anchor="middle" class="pill-txt">DPDP k≥5</text>

    <rect class="proof-bg" x="16" y="124" width="344" height="26" rx="6"/>
    <circle cx="28" cy="137" r="3.2" fill="#f59e0b"/>
    <text x="38" y="140.5" class="proof-txt">SQL == DAX == Python 0.00 drift · 3-way ERP close · 18/18 drops</text>
  </g>

  <!-- PILLAR 3: Causal Inference, Quant Risk & XVA -->
  <g transform="translate(16, 194)">
    <rect x="0" y="0" width="376" height="166" rx="11" fill="#090e17" stroke="#243044" stroke-width="1.3"/>
    <rect x="16" y="1" width="344" height="2.8" rx="1.4" fill="#c084fc"/>
    <text x="16" y="27" class="title">Causal AI, Bandits &amp; Quant XVA Risk</text>
    <text x="360" y="26" text-anchor="end" class="tag" fill="#c084fc">CAUSAL &amp; RISK</text>
    <text x="16" y="44" class="sub">Doubly-robust policies, sequential tests, Basel ALM &amp; credit copulas</text>

    <rect class="pill-bg" x="16" y="56" width="94" height="24" rx="6"/><text x="63" y="72" text-anchor="middle" class="pill-txt">mSPRT / CUPED</text>
    <rect class="pill-bg" x="118" y="56" width="114" height="24" rx="6"/><text x="175" y="72" text-anchor="middle" class="pill-txt">DR-IPS &amp; UCB1</text>
    <rect class="pill-bg" x="240" y="56" width="120" height="24" rx="6"/><text x="300" y="72" text-anchor="middle" class="pill-txt">Rosenbaum Γ</text>

    <rect class="pill-bg" x="16" y="88" width="90" height="24" rx="6"/><text x="61" y="104" text-anchor="middle" class="pill-txt">CVA/DVA/FVA</text>
    <rect class="pill-bg" x="114" y="88" width="82" height="24" rx="6"/><text x="155" y="104" text-anchor="middle" class="pill-txt">r-g &amp; CIP FX</text>
    <rect class="pill-bg" x="204" y="88" width="76" height="24" rx="6"/><text x="242" y="104" text-anchor="middle" class="pill-txt">WoE / IV</text>
    <rect class="pill-bg" x="288" y="88" width="72" height="24" rx="6"/><text x="324" y="104" text-anchor="middle" class="pill-txt">PSI Drift</text>

    <rect class="proof-bg" x="16" y="124" width="344" height="26" rx="6"/>
    <circle cx="28" cy="137" r="3.2" fill="#c084fc"/>
    <text x="38" y="140.5" class="proof-txt">187.77 Qini AUC · -48.8% CUPED var · 61% KS · PR-AUC 0.956</text>
  </g>

  <!-- PILLAR 4: Production APIs, Web Portals & CI -->
  <g transform="translate(408, 194)">
    <rect x="0" y="0" width="376" height="166" rx="11" fill="#090e17" stroke="#243044" stroke-width="1.3"/>
    <rect x="16" y="1" width="344" height="2.8" rx="1.4" fill="#00f5d4"/>
    <text x="16" y="27" class="title">Production APIs, 500K Portals &amp; CI</text>
    <text x="360" y="26" text-anchor="end" class="tag" fill="#00f5d4">SYSTEMS</text>
    <text x="16" y="44" class="sub">Zero-eval CSP portals, containerized REST APIs &amp; Playwright gates</text>

    <rect class="pill-bg" x="16" y="56" width="84" height="24" rx="6"/><text x="58" y="72" text-anchor="middle" class="pill-txt">FastAPI</text>
    <rect class="pill-bg" x="108" y="56" width="96" height="24" rx="6"/><text x="156" y="72" text-anchor="middle" class="pill-txt">Pydantic v2</text>
    <rect class="pill-bg" x="212" y="56" width="76" height="24" rx="6"/><text x="250" y="72" text-anchor="middle" class="pill-txt">Streamlit</text>
    <rect class="pill-bg" x="296" y="56" width="64" height="24" rx="6"/><text x="328" y="72" text-anchor="middle" class="pill-txt">Docker</text>

    <rect class="pill-bg" x="16" y="88" width="96" height="24" rx="6"/><text x="64" y="104" text-anchor="middle" class="pill-txt">Pytest / CI</text>
    <rect class="pill-bg" x="120" y="88" width="96" height="24" rx="6"/><text x="168" y="104" text-anchor="middle" class="pill-txt">Strict CSP</text>
    <rect class="pill-bg" x="224" y="88" width="136" height="24" rx="6"/><text x="292" y="104" text-anchor="middle" class="pill-txt">10,000-Realm SW</text>

    <rect class="proof-bg" x="16" y="124" width="344" height="26" rx="6"/>
    <circle cx="28" cy="137" r="3.2" fill="#00f5d4"/>
    <text x="38" y="140.5" class="proof-txt">64/64 live apps · 2×500K static portals · 95% pytest cov</text>
  </g>
</svg>
"""


def main() -> None:
    OUT_SVG.write_text(build_tech_stack_svg(), encoding="utf-8")
    print(f"Generated {OUT_SVG} ({OUT_SVG.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
