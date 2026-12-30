"""Regenerate every SVG visual card in the GitHub Profile Overview repository."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
GENERATORS = [
    "generate_header_svg.py",
    "generate_dual_portal_svg.py",
    "generate_experience_svg.py",
    "generate_tech_stack_svg.py",
    "generate_skill_constellation_svg.py",
    "generate_architecture_svg.py",
    "generate_methodologies_svg.py",
    "generate_case_study_atlas_svg.py",
    "generate_credentials_svg.py",
    "generate_telemetry_svg.py",
    "generate_3d_skyline.py",
    "generate_top6_svg.py",
    "generate_recruiter_deck_svg.py",
    "generate_footer_svg.py",
]


def main() -> int:
    for name in GENERATORS:
        path = SCRIPTS_DIR / name
        res = subprocess.run([sys.executable, str(path)], check=False)
        if res.returncode != 0:
            print(f"FAILED: {name} (exit {res.returncode})")
            return res.returncode
    print(f"ALL {len(GENERATORS)} SVG GENERATORS COMPLETED SUCCESSFULLY")
    return 0


if __name__ == "__main__":
    sys.exit(main())
