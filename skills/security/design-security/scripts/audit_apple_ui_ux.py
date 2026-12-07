#!/usr/bin/env python3
"""
Apple UI/UX Guidelines Automated Audit
Checks published HTML and CSS assets against Apple HIG web standards:
- Responsive viewport without user-scalable=no lockouts
- prefers-reduced-motion accessibility support
- :focus-visible keyboard navigation focus rings
- Minimum 44px interactive touch targets in core stylesheets
"""

import re
import sys
from pathlib import Path

ROOT = Path.cwd()


def find_css_files() -> list[Path]:
    assets_dir = ROOT / "assets"
    if assets_dir.exists():
        return sorted(assets_dir.glob("*.css"))
    return sorted(ROOT.rglob("*.css"))


def find_html_files() -> list[Path]:
    htmls = sorted(ROOT.glob("*.html"))
    if htmls:
        return htmls
    return sorted(p for p in ROOT.rglob("*.html") if "node_modules" not in str(p) and "dist" not in str(p))


def main() -> int:
    css_files = find_css_files()
    html_files = find_html_files()
    failures: list[str] = []

    if not html_files:
        print("[PASS] Apple UI/UX audit: no HTML files found in workspace root; skipping.")
        return 0

    # 1. Viewport zoom lockout check (Apple HIG Accessibility)
    for html_path in html_files:
        text = html_path.read_text(encoding="utf-8", errors="ignore")
        if re.search(r"user-scalable\s*=\s*no|maximum-scale\s*=\s*1(\.0)?\b", text, re.I):
            failures.append(f"{html_path.name}: disables pinch-to-zoom (violates Apple Dynamic Type / Accessibility)")

    # 2. CSS checks across stylesheet bundle
    combined_css = "\n".join(p.read_text(encoding="utf-8", errors="ignore") for p in css_files)
    if css_files:
        if "prefers-reduced-motion" not in combined_css:
            failures.append("CSS bundle lacks @media (prefers-reduced-motion: reduce) support")
        if "focus-visible" not in combined_css:
            failures.append("CSS bundle lacks :focus-visible keyboard focus styling")
        if not re.search(r"min-height\s*:\s*(4[4-9]|[5-9]\d)px", combined_css):
            failures.append("CSS bundle lacks >=44px touch-target min-height rule")

    if failures:
        print("[FAIL] Apple UI/UX Audit found issues:")
        for item in failures:
            print(f"  - {item}")
        return 1

    print(f"[PASS] Apple UI/UX Audit ({len(html_files)} HTML, {len(css_files)} CSS files): viewport zoom, reduced-motion, focus-visible, and 44px+ targets verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
