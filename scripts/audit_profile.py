"""Static Integrity, SVG Well-Formedness, ViewBox & Link Hygiene Audit for Profile Overview Repo."""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    errors: list[str] = []

    # 1. Verify all SVG files parse cleanly as valid XML, have valid viewBox, and zero duplicate internal IDs
    svg_files = sorted(list(ROOT.glob("*.svg")) + list((ROOT / "assets").glob("*.svg")))
    if not svg_files:
        errors.append("No SVG files found in profile repository.")
    for svg in svg_files:
        text = svg.read_text(encoding="utf-8")
        try:
            tree = ET.parse(svg)
            root = tree.getroot()
            if not root.tag.endswith("svg"):
                errors.append(f"{svg.name}: root element is not <svg>")
            if not root.attrib.get("viewBox"):
                errors.append(f"{svg.name}: missing viewBox attribute")
        except Exception as exc:
            errors.append(f"Invalid XML in {svg.relative_to(ROOT)}: {exc}")

        svg_ids = re.findall(r'\bid="([^"]+)"', text)
        dups = [k for k, v in Counter(svg_ids).items() if v > 1]
        if dups:
            errors.append(f"Duplicate SVG element IDs in {svg.name}: {dups}")

    # 2. Verify every local raw.githubusercontent image in README.md resolves on disk
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    raw_prefix = "https://raw.githubusercontent.com/PritamPalit-official/PritamPalit-official/main/"
    local_refs = re.findall(re.escape(raw_prefix) + r"([^\s\"')?]+)", readme)
    for rel in local_refs:
        target = ROOT / rel
        if not target.exists():
            errors.append(f"README image missing on disk: {rel}")

    # 3. Verify Recent Activity section is populated (not empty placeholder)
    act_m = re.search(r"<!--START_SECTION:activity-->(.*?)<!--END_SECTION:activity-->", readme, re.S)
    if not act_m or "No recent activity found" in act_m.group(1) or len(act_m.group(1).strip()) < 20:
        errors.append("Recent Activity section is empty or unpopulated.")

    # 4. Verify all 64 Streamlit apps and 6 Top Flagships are numbered sequentially
    apps = [int(m) for m in re.findall(r"^(\d+)\.\s+\*\*", readme, re.M)]
    if apps != list(range(1, 65)):
        errors.append(f"Expected 64 numbered Streamlit apps 1..64, found count={len(apps)}")

    pins = [int(m) for m in re.findall(r"<b><a\b[^>]*>(\d+)\.\s+", readme)]
    if pins != list(range(1, 7)):
        errors.append(f"Expected 6 pinned flagships 1..6, found {pins}")

    print(
        f"PROFILE_AUDIT: SVGS={len(svg_files)} LOCAL_IMG_REFS={len(local_refs)} "
        f"STREAMLIT_APPS={len(apps)} PINS={len(pins)} ERRORS={len(errors)}"
    )
    if errors:
        for e in errors:
            print("ERR:", e)
        return 1
    print("PROFILE OVERVIEW STATIC INTEGRITY AUDIT PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
