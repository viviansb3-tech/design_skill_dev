#!/usr/bin/env python3
"""
Generic Staged Deployment Runner (deploy-pipeline)
Auto-detects project build/test tooling, runs Stages 1-3 locally,
and enforces explicit authorization before Stage 5 production.
"""

import argparse
import json
import shlex
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path.cwd()


def run_cmd(label: str, cmd: list[str]) -> bool:
    print(f"\n--- {label} ---")
    proc = subprocess.run(cmd, cwd=ROOT)
    ok = proc.returncode == 0
    print(f"[{'PASS' if ok else 'FAIL'}] {label}")
    return ok


def detect_build_cmd(explicit_cmd: str) -> list[str] | None:
    if explicit_cmd.strip():
        return shlex.split(explicit_cmd)
    pkg_json = ROOT / "package.json"
    if pkg_json.exists():
        try:
            data = json.loads(pkg_json.read_text(encoding="utf-8"))
            scripts = data.get("scripts", {})
            if "build" in scripts:
                return ["npm", "run", "build"]
        except Exception:
            pass
    return None


def check_preview_url(url: str) -> bool:
    try:
        req = urllib.request.Request(url, method="GET")
        with urllib.request.urlopen(req, timeout=10) as resp:
            ok = 200 <= resp.status < 400
            print(f"[{'PASS' if ok else 'FAIL'}] Stage 3: Preview URL {url} returned HTTP {resp.status}")
            return ok
    except Exception as exc:
        print(f"[FAIL] Stage 3: Preview URL {url} unreachable ({exc})")
        return False


def main() -> int:
    parser = argparse.ArgumentParser(description="Run generic staged deployment checks (Stages 1-5).")
    parser.add_argument("--stage", type=int, default=3, choices=[1, 2, 3, 4, 5], help="Highest stage to run (default: 3)")
    parser.add_argument("--build-cmd", type=str, default="", help="Optional build command (auto-detects package.json build if omitted)")
    parser.add_argument("--preview-url", type=str, default="", help="Optional local/preview URL to smoke-test in Stage 3")
    parser.add_argument("--authorize-production", action="store_true", help="Explicitly authorize Stage 5 production gate")
    args = parser.parse_args()

    # Stage 1: Build & Pre-Flight
    build_cmd = detect_build_cmd(args.build_cmd)
    if build_cmd:
        if not run_cmd("Stage 1: Build", build_cmd):
            return 1
    else:
        print("[INFO] Stage 1: No build command specified or found in package.json; skipping build.")

    if args.stage < 2:
        return 0

    # Stage 2: Design, Apple UI/UX & 25-Point Security Gate
    loop_script = ROOT / ".agents" / "skills" / "design-security" / "scripts" / "run_design_security_loop.py"
    if not loop_script.exists():
        loop_script = Path.home() / ".agents" / "skills" / "design-security" / "scripts" / "run_design_security_loop.py"
    if loop_script.exists():
        if not run_cmd("Stage 2: Design, Apple UI/UX & Security Gate", [sys.executable, str(loop_script)]):
            return 1

    if args.stage < 3:
        return 0

    # Stage 3: Local / Preview Smoke Test
    if args.preview_url:
        if not check_preview_url(args.preview_url):
            return 1
    else:
        print("[INFO] Stage 3: Pass --preview-url http://127.0.0.1:PORT/ to verify a live local server.")

    if args.stage >= 4:
        print("\n--- Stage 4: Staging / Preview ---")
        print("[READY] Local Stages 1-3 passed. Run your preview deploy command before promoting to production.")

    if args.stage == 5:
        print("\n--- Stage 5: Production Release Gate ---")
        if not args.authorize_production:
            print("[BLOCKED] Production deploy requires explicit user authorization (--authorize-production).")
            return 2
        print("[AUTHORIZED] Production gate unlocked after Stages 1-4.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
