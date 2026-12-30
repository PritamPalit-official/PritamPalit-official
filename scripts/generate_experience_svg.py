"""Generate an Obsidian-Glass Professional Experience Timeline SVG with Verified Impact Metrics."""

from __future__ import annotations

from pathlib import Path

OUT_SVG = Path(__file__).resolve().parent.parent / "assets" / "experience.svg"


def build_experience_svg() -> str:
    return """<svg viewBox="0 0 800 342" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="expBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05080f"/>
      <stop offset="55%" stop-color="#09101c"/>
      <stop offset="100%" stop-color="#060911"/>
    </linearGradient>
    <linearGradient id="expSweep" x1="0%" y1="0%" x2="30%" y2="100%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="48%" stop-color="#00f5d4" stop-opacity="0.06"/>
      <stop offset="52%" stop-color="#ffffff" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="expClip">
      <rect x="0" y="0" width="800" height="342" rx="14"/>
    </clipPath>
  </defs>

  <style>
    .sans { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }
    .mono { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }
    .c-title { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-weight: 800; font-size: 14.5px; fill: #f8fafc; }
    .c-sub { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-weight: 700; font-size: 11px; }
    .c-txt { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 10.6px; fill: #cbd5e1; }
    .kpi-v { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 8.6px; font-weight: 800; }
    @keyframes dotPulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.3; } }
    .pulse { animation: dotPulse 1.9s ease-in-out infinite; }
  </style>

  <rect x="0" y="0" width="800" height="342" rx="14" fill="url(#expBg)" stroke="#1f2937" stroke-width="1.2"/>

  <!-- Top Header -->
  <circle cx="28" cy="24" r="3.5" fill="#38bdf8" class="pulse"/>
  <text x="40" y="28" class="sans" font-size="13" font-weight="800" fill="#f8fafc" letter-spacing="0.4">PROFESSIONAL ANALYTICS EXPERIENCE · VERIFIED DELIVERY</text>
  <text x="784" y="27.5" text-anchor="end" class="mono" font-size="8.8" font-weight="700" fill="#2ee59d">BFSI + EDTECH PRODUCTION IMPACT</text>
  <line x1="16" y1="38" x2="784" y2="38" stroke="#1e293b" stroke-width="1"/>

  <!-- LEFT CARD: HDFC Life -->
  <g transform="translate(16, 50)">
    <rect x="0" y="0" width="374" height="238" rx="11" fill="#090e17" stroke="#243044" stroke-width="1.3"/>
    <rect x="12" y="1" width="350" height="2.8" rx="1.4" fill="#38bdf8"/>

    <text x="16" y="27" class="c-title">Sales &amp; Data Analyst</text>
    <text x="16" y="43" class="c-sub" fill="#38bdf8">HDFC Life Insurance · Jan 2024 – Oct 2024</text>

    <rect x="16" y="54" width="110" height="19" rx="5" fill="#0d1420" stroke="#2ee59d" stroke-opacity="0.55"/>
    <text x="71" y="67" text-anchor="middle" class="kpi-v" fill="#2ee59d">-30% KPI TAT</text>
    <rect x="134" y="54" width="112" height="19" rx="5" fill="#0d1420" stroke="#38bdf8" stroke-opacity="0.55"/>
    <text x="190" y="67" text-anchor="middle" class="kpi-v" fill="#38bdf8">+12% LEAD QUAL</text>
    <rect x="254" y="54" width="104" height="19" rx="5" fill="#0d1420" stroke="#f59e0b" stroke-opacity="0.55"/>
    <text x="306" y="67" text-anchor="middle" class="kpi-v" fill="#f59e0b">10K+ RECORDS</text>

    <circle cx="22" cy="98" r="2.8" fill="#38bdf8"/>
    <text x="32" y="101.5" class="c-txt">Automated Excel MIS &amp; Power Query packs across 4 regional</text>
    <text x="32" y="116.5" class="c-txt">sales teams, saving <tspan fill="#2ee59d" font-weight="700">5+ hrs/week</tspan> and cutting TAT by <tspan fill="#2ee59d" font-weight="700">30%</tspan>.</text>

    <circle cx="22" cy="144" r="2.8" fill="#38bdf8"/>
    <text x="32" y="147.5" class="c-txt">Segmented <tspan fill="#38bdf8" font-weight="700">10,000+</tspan> customer policy &amp; sales transactions in</text>
    <text x="32" y="162.5" class="c-txt">SQL to isolate 3 high-value cohorts (<tspan fill="#38bdf8" font-weight="700">+12%</tspan> qualification lift).</text>

    <circle cx="22" cy="190" r="2.8" fill="#38bdf8"/>
    <text x="32" y="193.5" class="c-txt">Shipped self-service KPI workbooks for <tspan fill="#f59e0b" font-weight="700">20+ stakeholders</tspan>,</text>
    <text x="32" y="208.5" class="c-txt">reducing manual ad-hoc reporting escalations by <tspan fill="#f59e0b" font-weight="700">40%</tspan>.</text>
  </g>

  <!-- RIGHT CARD: Coding Ninjas -->
  <g transform="translate(410, 50)">
    <rect x="0" y="0" width="374" height="238" rx="11" fill="#090e17" stroke="#243044" stroke-width="1.3"/>
    <rect x="12" y="1" width="350" height="2.8" rx="1.4" fill="#c084fc"/>

    <text x="16" y="27" class="c-title">Social Media &amp; Data Analyst Intern</text>
    <text x="16" y="43" class="c-sub" fill="#c084fc">Coding Ninjas · Jun 2022 – Dec 2022</text>

    <rect x="16" y="54" width="110" height="19" rx="5" fill="#0d1420" stroke="#c084fc" stroke-opacity="0.55"/>
    <text x="71" y="67" text-anchor="middle" class="kpi-v" fill="#c084fc">+20% ENGAGE</text>
    <rect x="134" y="54" width="104" height="19" rx="5" fill="#0d1420" stroke="#00f5d4" stroke-opacity="0.55"/>
    <text x="186" y="67" text-anchor="middle" class="kpi-v" fill="#00f5d4">+15% CTR</text>
    <rect x="246" y="54" width="112" height="19" rx="5" fill="#0d1420" stroke="#fb7185" stroke-opacity="0.55"/>
    <text x="302" y="67" text-anchor="middle" class="kpi-v" fill="#fb7185">-10% CPA COST</text>

    <circle cx="22" cy="98" r="2.8" fill="#c084fc"/>
    <text x="32" y="101.5" class="c-txt">Executed funnel telemetry and multi-variant A/B testing</text>
    <text x="32" y="116.5" class="c-txt">across <tspan fill="#c084fc" font-weight="700">12+ acquisition campaigns</tspan> in EdTech cohorts.</text>

    <circle cx="22" cy="144" r="2.8" fill="#c084fc"/>
    <text x="32" y="147.5" class="c-txt">Improved campaign engagement by <tspan fill="#00f5d4" font-weight="700">+20%</tspan> and lifted creative</text>
    <text x="32" y="162.5" class="c-txt">click-through conversion (<tspan fill="#00f5d4" font-weight="700">CTR</tspan>) by <tspan fill="#00f5d4" font-weight="700">+15%</tspan> via segment tuning.</text>

    <circle cx="22" cy="190" r="2.8" fill="#c084fc"/>
    <text x="32" y="193.5" class="c-txt">Reallocated audience targeting budgets using statistical</text>
    <text x="32" y="208.5" class="c-txt">attribution, trimming Cost Per Acquisition (<tspan fill="#fb7185" font-weight="700">CPA</tspan>) by <tspan fill="#fb7185" font-weight="700">10%</tspan>.</text>
  </g>

  <!-- Animated connector across cards -->
  <path id="expLink" d="M 390,168 L 410,168" fill="none" stroke="#00f5d4" stroke-width="1.6"/>
  <circle r="2.6" fill="#00f5d4"><animateMotion dur="1.4s" repeatCount="indefinite"><mpath href="#expLink"/></animateMotion></circle>

  <!-- Bottom Unified Outcomes Strip -->
  <rect x="16" y="300" width="768" height="28" rx="7" fill="#0b1220" stroke="#1e293b"/>
  <text x="28" y="317.5" class="mono" font-size="8.6" font-weight="700" fill="#94a3b8">COMBINED IMPACT:</text>
  <text x="772" y="317.5" text-anchor="end" class="mono" font-size="8.6" font-weight="700" fill="#00f5d4">1+ YR PRODUCTION EXPERIENCE · -40% AD-HOC LOAD · +15% CTR · -10% CPA · ZERO-DRIFT SQL/BI</text>

  <g clip-path="url(#expClip)">
    <rect x="-800" y="0" width="800" height="342" fill="url(#expSweep)" pointer-events="none">
      <animate attributeName="x" from="-800" to="800" dur="8.5s" repeatCount="indefinite"/>
    </rect>
  </g>
</svg>
"""


def main() -> None:
    OUT_SVG.write_text(build_experience_svg(), encoding="utf-8")
    print(f"Generated {OUT_SVG} ({OUT_SVG.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
