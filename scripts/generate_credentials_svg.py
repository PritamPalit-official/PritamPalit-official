"""Generate an animated holographic Credentials & Education Vault SVG for GitHub profile."""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

OUT_SVG = Path(__file__).resolve().parent.parent / "assets" / "credentials_vault.svg"


def build_credentials_svg() -> str:
    certs = [
        ("Google Data Analytics", "Coursera · Professional Cert", "#38bdf8", 336, 204),
        ("Data Science & ML", "Scaler · SQL / Python / EDA", "#2ee59d", 558, 204),
        ("SQL for Data Science", "DataCamp · Relational Querying", "#00f5d4", 336, 256),
        ("Excel for Data Analysis", "Udemy · Pivot & Modeling", "#f59e0b", 558, 256),
    ]
    certs_svg: list[str] = []
    for title, sub, col, cx, cy in certs:
        certs_svg.append(
            f'<rect x="{cx}" y="{cy}" width="212" height="44" rx="7" fill="#0d1420" stroke="#243044"/>'
            f'<rect x="{cx}" y="{cy + 8}" width="2.8" height="28" rx="1.4" fill="{col}"/>'
            f'<text x="{cx + 12}" y="{cy + 19}" class="cert-title">{escape(title)}</text>'
            f'<text x="{cx + 12}" y="{cy + 34}" class="cert-sub">{escape(sub)}</text>'
        )

    pills = [
        ("DAX Calc Groups", 142, 108),
        ("Tabular TOM", 252, 92),
        ("Dynamic RLS", 352, 92),
        ("Power Query (M)", 452, 114),
    ]
    pills_svg: list[str] = []
    for label, px, pw in pills:
        pills_svg.append(
            f'<rect x="{px}" y="102" width="{pw}" height="22" rx="5" fill="#131b26" stroke="#334155"/>'
            f'<text x="{px + pw / 2:.1f}" y="116.5" text-anchor="middle" class="pill-txt">{escape(label)}</text>'
        )

    return f"""<svg viewBox="0 0 800 326" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bgVault" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05080f"/>
      <stop offset="55%" stop-color="#09101c"/>
      <stop offset="100%" stop-color="#060911"/>
    </linearGradient>
    <linearGradient id="goldBorder" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#f59e0b"/>
      <stop offset="50%" stop-color="#fde047"/>
      <stop offset="100%" stop-color="#f59e0b"/>
    </linearGradient>
    <linearGradient id="holoBeam" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f59e0b" stop-opacity="0"/>
      <stop offset="45%" stop-color="#fde047" stop-opacity="0.08"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.12"/>
      <stop offset="55%" stop-color="#fde047" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#f59e0b" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="flagshipClip">
      <rect x="16" y="14" width="768" height="128" rx="11"/>
    </clipPath>
  </defs>

  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    .pill-txt {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 9.2px; font-weight: 700; fill: #fde68a; }}
    .sec-tag {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 9px; font-weight: 800; letter-spacing: 0.7px; }}
    .cert-title {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 11px; font-weight: 700; fill: #f8fafc; }}
    .cert-sub {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 8.8px; fill: #94a3b8; }}
    @keyframes pulseVerified {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.3; }}
    }}
    .dot-ok {{ animation: pulseVerified 2s ease-in-out infinite; }}
  </style>

  <!-- Outer Frame -->
  <rect x="0" y="0" width="800" height="326" rx="14" fill="url(#bgVault)" stroke="#1f2937" stroke-width="1.2"/>

  <!-- TOP TIER: Holographic Microsoft PL-300 Flagship Card -->
  <rect x="16" y="14" width="768" height="128" rx="11" fill="#090e17" stroke="url(#goldBorder)" stroke-opacity="0.7" stroke-width="1.4"/>
  <rect x="30" y="15" width="740" height="2.8" rx="1.4" fill="url(#goldBorder)"/>

  <!-- Sweeping Holographic Shimmer Beam -->
  <g clip-path="url(#flagshipClip)">
    <polygon points="-180,14 -70,14 20,142 -90,142" fill="url(#holoBeam)">
      <animateTransform attributeName="transform" type="translate" from="-80 0" to="1040 0" dur="6.5s" repeatCount="indefinite"/>
    </polygon>
  </g>

  <!-- Rotating Golden Certification Crest (Vector Power BI Bars) -->
  <g transform="translate(78, 78)">
    <circle cx="0" cy="0" r="42" fill="#0d1420" stroke="#f59e0b" stroke-opacity="0.35" stroke-width="1.2"/>
    <circle cx="0" cy="0" r="36" fill="none" stroke="#fde047" stroke-width="1.4" stroke-dasharray="10 6" opacity="0.65">
      <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="20s" repeatCount="indefinite"/>
    </circle>
    <circle cx="0" cy="0" r="29" fill="none" stroke="#f59e0b" stroke-width="1.8" stroke-dasharray="48 16" opacity="0.85">
      <animateTransform attributeName="transform" type="rotate" from="360 0 0" to="0 0 0" dur="14s" repeatCount="indefinite"/>
    </circle>
    <!-- Crisp Power BI bar emblem -->
    <rect x="-12" y="2" width="6.5" height="14" rx="2" fill="#d97706"/>
    <rect x="-3.2" y="-6" width="6.5" height="22" rx="2" fill="#f59e0b"/>
    <rect x="5.6" y="-14" width="6.5" height="30" rx="2" fill="#fde047"/>
  </g>

  <!-- Flagship Credential Copy -->
  <text x="142" y="42" class="mono" font-size="9.5" font-weight="700" fill="#fbbf24" letter-spacing="0.6">MICROSOFT CERTIFIED ASSOCIATE · ENTERPRISE BI GOVERNANCE</text>
  <text x="142" y="66" class="sans" font-size="16.5" font-weight="800" fill="#f8fafc">Power BI Data Analyst Associate (Exam PL-300)</text>
  <text x="142" y="86" class="sans" font-size="11" font-weight="500" fill="#94a3b8">Issued by Microsoft · Star Schema Modeling, Tabular DAX &amp; Enterprise Security</text>
  {"".join(pills_svg)}

  <!-- Right Verified Status Seal -->
  <g transform="translate(612, 34)">
    <rect x="0" y="0" width="154" height="88" rx="9" fill="#0d1420" stroke="#2ee59d" stroke-opacity="0.45"/>
    <circle cx="24" cy="24" r="4" fill="#2ee59d" class="dot-ok"/>
    <text x="35" y="27.5" class="mono" font-size="9.5" font-weight="800" fill="#2ee59d">VERIFIED STATUS</text>
    <line x1="14" y1="38" x2="140" y2="38" stroke="#1e293b"/>
    <text x="77" y="57" text-anchor="middle" class="sans" font-size="13" font-weight="800" fill="#f8fafc">PL-300 PASSED</text>
    <text x="77" y="74" text-anchor="middle" class="mono" font-size="8.8" fill="#94a3b8">MICROSOFT ASSOCIATE</text>
  </g>

  <!-- BOTTOM LEFT: Academic Foundation -->
  <g transform="translate(16, 156)">
    <rect x="0" y="0" width="292" height="156" rx="11" fill="#090e17" stroke="#243044" stroke-width="1.3"/>
    <rect x="14" y="1" width="264" height="2.8" rx="1.4" fill="#38bdf8"/>
    <text x="14" y="24" class="sec-tag" fill="#38bdf8">ACADEMIC DEGREE</text>
    <text x="278" y="24" text-anchor="end" class="mono" font-size="9" font-weight="700" fill="#94a3b8">2020 – 2024</text>
    <line x1="14" y1="34" x2="278" y2="34" stroke="#1e293b"/>

    <text x="14" y="56" class="sans" font-size="12.5" font-weight="800" fill="#f8fafc">B.Tech in Electronics &amp;</text>
    <text x="14" y="73" class="sans" font-size="12.5" font-weight="800" fill="#f8fafc">Communication Engineering</text>
    <text x="14" y="95" class="sans" font-size="10.2" font-weight="600" fill="#cbd5e1">JIS College of Engineering</text>
    <text x="14" y="110" class="mono" font-size="9" fill="#94a3b8">Kalyani, West Bengal, India</text>

    <rect x="14" y="123" width="264" height="22" rx="6" fill="#0d1420" stroke="#1e293b"/>
    <text x="146" y="137.5" text-anchor="middle" class="mono" font-size="8.6" font-weight="700" fill="#38bdf8">QUANTITATIVE &amp; SYSTEMS FOUNDATION</text>
  </g>

  <!-- BOTTOM RIGHT: Specialized Certifications Grid -->
  <g transform="translate(322, 156)">
    <rect x="0" y="0" width="462" height="156" rx="11" fill="#090e17" stroke="#243044" stroke-width="1.3"/>
    <rect x="14" y="1" width="434" height="2.8" rx="1.4" fill="#c084fc"/>
    <text x="14" y="24" class="sec-tag" fill="#c084fc">SPECIALIZED CERTIFICATIONS</text>
    <text x="448" y="24" text-anchor="end" class="mono" font-size="9" font-weight="700" fill="#94a3b8">4 TRACKS + SCALER MASTERY</text>
    <line x1="14" y1="34" x2="448" y2="34" stroke="#1e293b"/>
  </g>
  {"".join(certs_svg)}
</svg>
"""


def main() -> None:
    svg_text = build_credentials_svg()
    OUT_SVG.parent.mkdir(parents=True, exist_ok=True)
    OUT_SVG.write_text(svg_text, encoding="utf-8")
    print(f"Generated {OUT_SVG} ({OUT_SVG.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
