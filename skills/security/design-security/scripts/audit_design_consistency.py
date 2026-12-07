#!/usr/bin/env python3
"""
Site-Wide Design Consistency Verifier (Auto-Detecting)
Part of the design-security and ridgefield-site-guidelines skills.
Checks 5 spacing rules tokens, zero inline styles, zero em-dashes,
zero decorative emojis, and Ridgefield invariants when present.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path.cwd()
EMOJI_RE = re.compile(r"[\U0001F300-\U0001F9FF\U0001FA70-\U0001FAFF]")
INLINE_STYLE_RE = re.compile(r'style\s*=\s*["\'][^"\']+["\']', re.IGNORECASE)
IGNORE_DIRS = {"node_modules", ".git", "dist", ".next", "build"}


def main():
    print("=== SITE-WIDE DESIGN CONSISTENCY AUDIT ===")
    failures = []

    manifest_path = ROOT / "deploy-manifest.json"
    is_ridgefield = (ROOT / "assets/rf-matte-guidelines.css").exists() and manifest_path.exists()

    if is_ridgefield:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        pages = [ROOT / f for f in manifest.get("files", []) if "/" not in f and f.endswith(".html")]
        print(f"Detected Ridgefield project: auditing {len(pages)} published root HTML pages...")
        css_text = (ROOT / "assets/rf-matte-guidelines.css").read_text(encoding="utf-8")
        for token in ["--rf-blue", "--rf-orange", "--rf-green", "--rf-ink", "--rf-page", "--rf-card", "--rf-field", "--rf-line", "--rf-space-1: 8px", "--rf-space-2: 16px", "--rf-space-3: 24px"]:
            if token not in css_text:
                failures.append(f"assets/rf-matte-guidelines.css missing token {token}")
    else:
        pages = [p for p in ROOT.rglob("*.html") if not any(part in IGNORE_DIRS for part in p.parts)]
        print(f"Generic project mode: auditing {len(pages)} HTML files...")

    missing_matte = []
    missing_theme = []
    inline_style_pages = []
    emdash_pages = []
    emoji_pages = []

    for p in pages:
        if not p.exists():
            failures.append(f"Missing page: {p}")
            continue
        rel = str(p.relative_to(ROOT))
        html = p.read_text(encoding="utf-8", errors="ignore")
        if is_ridgefield and "rf-matte-guidelines.css" not in html:
            missing_matte.append(rel)
        if is_ridgefield and "rf-theme.css" not in html and "rf-theme.js" not in html:
            missing_theme.append(rel)
        if INLINE_STYLE_RE.search(html):
            inline_style_pages.append(rel)
        if "\u2014" in html:
            emdash_pages.append(rel)
        if EMOJI_RE.search(html):
            emoji_pages.append(rel)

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

    if is_ridgefield:
        index_html = (ROOT / "index.html").read_text(encoding="utf-8", errors="ignore") if (ROOT / "index.html").exists() else ""
        if 'id="ridgefield-hero-video"' not in index_html:
            failures.append("index.html missing permanent <video id=\"ridgefield-hero-video\">")
        has_seo = '<meta name="description"' in index_html and '<meta name="keywords"' in index_html and 'application/ld+json' in index_html and (ROOT / "sitemap.xml").exists()
        if not has_seo:
            failures.append("index.html missing SEO description/keywords/JSON-LD or sitemap.xml")
        print(f"[{'PASS' if not missing_matte else 'FAIL'}] Matte CSS coverage: {len(pages) - len(missing_matte)}/{len(pages)} pages")
        print(f"[{'PASS' if not missing_theme else 'FAIL'}] Theme CSS/JS coverage: {len(pages) - len(missing_theme)}/{len(pages)} pages")
        print(f"[{'PASS' if 'id=\"ridgefield-hero-video\"' in index_html else 'FAIL'}] Permanent home page video hero intact")
        print(f"[{'PASS' if has_seo else 'FAIL'}] SEO metadata, JSON-LD & sitemap.xml verified")

    print(f"[{'PASS' if not inline_style_pages else 'FAIL'}] Zero inline styles: {len(inline_style_pages)} violations")
    print(f"[{'PASS' if not emdash_pages else 'FAIL'}] Zero em-dashes: {len(emdash_pages)} violations")
    print(f"[{'PASS' if not emoji_pages else 'FAIL'}] Zero decorative emojis: {len(emoji_pages)} violations")

    if failures:
        for f in failures:
            print("FAIL DETAIL:", f)
        sys.exit(1)

    print("SUCCESS: 100% site-wide design consistency verified.")


if __name__ == "__main__":
    main()
