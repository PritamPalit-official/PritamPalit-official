"""Generate the Dual-Portal 5,00,000x2 Tier-30 Interactive Convergence Showcase SVG."""

from __future__ import annotations

from pathlib import Path

OUT_SVG = Path(__file__).resolve().parent.parent / "assets" / "dual_portal_showcase.svg"


def build_dual_portal_svg() -> str:
    return """<svg viewBox="0 0 800 264" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="dpBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05080f"/>
      <stop offset="50%" stop-color="#091120"/>
      <stop offset="100%" stop-color="#060911"/>
    </linearGradient>
    <linearGradient id="dpRule" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00f5d4"/>
      <stop offset="50%" stop-color="#c084fc"/>
      <stop offset="100%" stop-color="#e7dfd1"/>
    </linearGradient>
    <linearGradient id="bridgeGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00f5d4"/>
      <stop offset="50%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#f59e0b"/>
    </linearGradient>
  </defs>

  <style>
    .sans { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }
    .mono { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }
    .t-title { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 13.5px; font-weight: 800; fill: #f8fafc; }
    .t-sub { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 8.8px; fill: #94a3b8; }
    .row-lbl { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 9.8px; font-weight: 600; fill: #cbd5e1; }
    .row-val { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 9.3px; font-weight: 700; }
    @keyframes pulseOrb { 0%, 100% { opacity: 1; } 50% { opacity: 0.35; } }
    .orb-dot { animation: pulseOrb 1.9s ease-in-out infinite; }
  </style>

  <rect x="0" y="0" width="800" height="264" rx="14" fill="url(#dpBg)" stroke="#1f2937" stroke-width="1.2"/>

  <!-- Top Header -->
  <circle cx="28" cy="24" r="3.6" fill="#00f5d4" class="orb-dot"/>
  <text x="40" y="28" class="sans" font-size="13.2" font-weight="800" fill="#f8fafc" letter-spacing="0.4">DUAL TIER-30 INTERACTIVE PORTFOLIO ECOSYSTEM (10,000 REALMS · 10,00,000 PTS)</text>
  <text x="784" y="27.5" text-anchor="end" class="mono" font-size="8.8" font-weight="700" fill="#2ee59d">BOTH SITES LIVE ON GITHUB PAGES</text>
  <rect x="16" y="38" width="768" height="1.6" rx="0.8" fill="url(#dpRule)" opacity="0.72"/>

  <!-- LEFT CARD: Celestial Observatory 1.0 -->
  <g transform="translate(16, 52)">
    <rect x="0" y="0" width="356" height="196" rx="11" fill="#090e17" stroke="#1e293b" stroke-width="1.3"/>
    <rect x="12" y="1" width="332" height="2.8" rx="1.4" fill="#00f5d4"/>
    <rect x="14" y="14" width="74" height="16" rx="4" fill="#00f5d4" fill-opacity="0.14" stroke="#00f5d4" stroke-opacity="0.5"/>
    <text x="51" y="25" text-anchor="middle" class="mono" font-size="8.4" font-weight="700" fill="#00f5d4">PORTAL 1.0</text>
    <text x="342" y="25" text-anchor="end" class="mono" font-size="8.8" font-weight="700" fill="#38bdf8">5,00,000 POINTS · TIER-30 ∞</text>

    <text x="14" y="49" class="t-title">Celestial Observatory (Interactive Lab)</text>
    <text x="14" y="64" class="t-sub">pritampalit-official.github.io/ · EN / HI / BN HUD</text>

    <rect x="14" y="74" width="328" height="26" rx="6" fill="#0d1420" stroke="#1e293b"/>
    <text x="24" y="90.5" class="row-lbl">Interactive War-Room Simulators</text>
    <text x="332" y="90.5" text-anchor="end" class="row-val" fill="#00f5d4">124 Engines (Tabs 01–124)</text>

    <rect x="14" y="106" width="328" height="26" rx="6" fill="#0d1420" stroke="#1e293b"/>
    <text x="24" y="122.5" class="row-lbl">Lazy-Sharded Acts &amp; Realms</text>
    <text x="332" y="122.5" text-anchor="end" class="row-val" fill="#2ee59d">500 Acts · 5,000 Realms</text>

    <rect x="14" y="138" width="328" height="26" rx="6" fill="#0d1420" stroke="#1e293b"/>
    <text x="24" y="154.5" class="row-lbl">Tier-30 Modules &amp; Ctrl+K Codex</text>
    <text x="332" y="154.5" text-anchor="end" class="row-val" fill="#c084fc">QFT · BCS · PBFT · ActiveInf</text>

    <text x="14" y="182" class="mono" font-size="8.2" fill="#64748b">SW v500 · Lemniscate ∞ Crown · Zero-Drift Audited</text>
  </g>

  <!-- CENTER ANIMATED PHOTON BRIDGE (x=372..428) -->
  <path id="bridgeTop" d="M 372,118 Q 400,98 428,118" fill="none" stroke="url(#bridgeGrad)" stroke-width="1.8" stroke-dasharray="4 4"/>
  <path id="bridgeBot" d="M 428,182 Q 400,202 372,182" fill="none" stroke="url(#bridgeGrad)" stroke-width="1.8" stroke-dasharray="4 4"/>
  <circle r="3" fill="#00f5d4">
    <animateMotion dur="2.1s" repeatCount="indefinite"><mpath href="#bridgeTop"/></animateMotion>
  </circle>
  <circle r="3" fill="#f59e0b">
    <animateMotion dur="2.1s" repeatCount="indefinite"><mpath href="#bridgeBot"/></animateMotion>
  </circle>
  <rect x="378" y="136" width="44" height="28" rx="6" fill="#0b1220" stroke="#c084fc" stroke-width="1.2"/>
  <text x="400" y="149" text-anchor="middle" class="mono" font-size="8" font-weight="800" fill="#fde047">10,000</text>
  <text x="400" y="159" text-anchor="middle" class="mono" font-size="7" font-weight="700" fill="#94a3b8">REALMS</text>

  <!-- RIGHT CARD: Sovereign Data Atelier 2.0 -->
  <g transform="translate(428, 52)">
    <rect x="0" y="0" width="356" height="196" rx="11" fill="#090e17" stroke="#2a241b" stroke-width="1.3"/>
    <rect x="12" y="1" width="332" height="2.8" rx="1.4" fill="#e7dfd1"/>
    <rect x="14" y="14" width="84" height="16" rx="4" fill="#e7dfd1" fill-opacity="0.14" stroke="#e7dfd1" stroke-opacity="0.5"/>
    <text x="56" y="25" text-anchor="middle" class="mono" font-size="8.4" font-weight="700" fill="#e7dfd1">ATELIER 2.0</text>
    <text x="342" y="25" text-anchor="end" class="mono" font-size="8.8" font-weight="700" fill="#f59e0b">v500.0 INFINITE HORIZON</text>

    <text x="14" y="49" class="t-title">Sovereign Data Atelier (Editorial)</text>
    <text x="14" y="64" class="t-sub">pritampalit-official.github.io/portfolio-2.0/ · Strict CSP</text>

    <rect x="14" y="74" width="328" height="26" rx="6" fill="#0d1420" stroke="#1e293b"/>
    <text x="24" y="90.5" class="row-lbl">Studios &amp; 2-Level Pillar Matrix</text>
    <text x="332" y="90.5" text-anchor="end" class="row-val" fill="#e7dfd1">6 Pillars · Studios A–V (41 Labs)</text>

    <rect x="14" y="106" width="328" height="26" rx="6" fill="#0d1420" stroke="#1e293b"/>
    <text x="24" y="122.5" class="row-lbl">Sharded Sovereign Atlas</text>
    <text x="332" y="122.5" text-anchor="end" class="row-val" fill="#2ee59d">498 Pavilions · 5,000 Realms</text>

    <rect x="14" y="138" width="328" height="26" rx="6" fill="#0d1420" stroke="#1e293b"/>
    <text x="24" y="154.5" class="row-lbl">500K Executive Studios (Q–V)</text>
    <text x="332" y="154.5" text-anchor="end" class="row-val" fill="#f59e0b">r-g FX · XVA · ZSTD · DR · SOX</text>

    <text x="14" y="182" class="mono" font-size="8.2" fill="#64748b">SW v5000 · script-src 'self' · 500x BigInt 0.00 Drift</text>
  </g>
</svg>
"""


def main() -> None:
    svg = build_dual_portal_svg()
    OUT_SVG.parent.mkdir(parents=True, exist_ok=True)
    OUT_SVG.write_text(svg, encoding="utf-8")
    print(f"Generated {OUT_SVG} ({OUT_SVG.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
