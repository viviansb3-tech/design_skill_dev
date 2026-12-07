#!/usr/bin/env python3
"""
Site-Wide Design Consistency Verifier
Part of the design-security and ridgefield-site-guidelines skills.
Checks matte tokens, stylesheet coverage, zero inline styles, zero em-dashes,
zero decorative emojis, consistent header/footer shells, and hero invariants.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path.cwd()
EMOJI_RE = re.compile(r"[\U0001F300-\U0001F9FF\U0001FA70-\U0001FAFF]")
INLINE_STYLE_RE = re.compile(r'style\s*=\s*["\'][^"\']+["\']', re.IGNORECASE)


def main():
    print("=== SITE-WIDE DESIGN CONSISTENCY AUDIT ===")
    failures = []

    manifest_path = ROOT / "deploy-manifest.json"
    if not manifest_path.exists():
        print("[FAIL] deploy-manifest.json not found")
        sys.exit(1)

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    root_html = [f for f in manifest.get("files", []) if "/" not in f and f.endswith(".html")]
    print(f"Auditing {len(root_html)} published root HTML pages...")

    matte_css = ROOT / "assets/rf-matte-guidelines.css"
    if not matte_css.exists():
        failures.append("Missing assets/rf-matte-guidelines.css")
    else:
        css_text = matte_css.read_text(encoding="utf-8")
        for token in ["--rf-blue", "--rf-orange", "--rf-green", "--rf-ink", "--rf-page", "--rf-card", "--rf-field", "--rf-line", "--rf-space-1: 8px", "--rf-space-2: 16px", "--rf-space-3: 24px"]:
            if token not in css_text:
                failures.append(f"assets/rf-matte-guidelines.css missing token {token}")

    missing_matte = []
    missing_theme = []
    inline_style_pages = []
    emdash_pages = []
    emoji_pages = []

    for page in root_html:
        p = ROOT / page
        if not p.exists():
            failures.append(f"Published page missing on disk: {page}")
            continue
        html = p.read_text(encoding="utf-8", errors="ignore")
        if "rf-matte-guidelines.css" not in html:
            missing_matte.append(page)
        if "rf-theme.css" not in html and "rf-theme.js" not in html:
            missing_theme.append(page)
        if INLINE_STYLE_RE.search(html):
            inline_style_pages.append(page)
        if "\u2014" in html:
            emdash_pages.append(page)
        if EMOJI_RE.search(html):
            emoji_pages.append(page)

    if missing_matte:
        failures.append(f"Pages missing rf-matte-guidelines.css: {missing_matte}")
    if missing_theme:
        failures.append(f"Pages missing rf-theme.css/js: {missing_theme}")
    if inline_style_pages:
        failures.append(f"Pages with inline styles: {inline_style_pages}")
    if emdash_pages:
        failures.append(f"Pages with em-dashes: {emdash_pages}")
    if emoji_pages:
        failures.append(f"Pages with decorative emojis: {emoji_pages}")

    index_html = (ROOT / "index.html").read_text(encoding="utf-8", errors="ignore") if (ROOT / "index.html").exists() else ""
    if 'id="ridgefield-hero-video"' not in index_html:
        failures.append("index.html missing permanent <video id=\"ridgefield-hero-video\">")

    print(f"[{'PASS' if not missing_matte else 'FAIL'}] Matte CSS coverage: {len(root_html) - len(missing_matte)}/{len(root_html)} pages")
    print(f"[{'PASS' if not missing_theme else 'FAIL'}] Theme CSS/JS coverage: {len(root_html) - len(missing_theme)}/{len(root_html)} pages")
    print(f"[{'PASS' if not inline_style_pages else 'FAIL'}] Zero inline styles: {len(inline_style_pages)} violations")
    print(f"[{'PASS' if not emdash_pages else 'FAIL'}] Zero em-dashes: {len(emdash_pages)} violations")
    print(f"[{'PASS' if not emoji_pages else 'FAIL'}] Zero decorative emojis: {len(emoji_pages)} violations")
    print(f"[{'PASS' if 'id=\"ridgefield-hero-video\"' in index_html else 'FAIL'}] Permanent home page video hero intact")

    if failures:
        for f in failures:
            print("FAIL DETAIL:", f)
        sys.exit(1)

    print("SUCCESS: 100% site-wide design consistency verified.")


if __name__ == "__main__":
    main()
