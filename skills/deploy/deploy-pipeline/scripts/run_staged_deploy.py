#!/usr/bin/env python3
"""
Staged Deployment Runner (deploy-pipeline)
Executes Stages 1-3 locally and enforces explicit authorization before Stage 5 production.
"""

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path.cwd()


def run_cmd(label: str, cmd: list[str]) -> bool:
    print(f"\n--- {label} ---")
    proc = subprocess.run(cmd, cwd=ROOT)
    ok = proc.returncode == 0
    print(f"[{'PASS' if ok else 'FAIL'}] {label}")
    return ok


def main() -> int:
    parser = argparse.ArgumentParser(description="Run staged deployment checks (Stages 1-5).")
    parser.add_argument("--stage", type=int, default=3, choices=[1, 2, 3, 4, 5], help="Highest stage to run (default: 3)")
    parser.add_argument("--authorize-production", action="store_true", help="Explicitly authorize Stage 5 production gate")
    args = parser.parse_args()

    # Stage 1: Build & Pre-Flight
    build_script = ROOT / "scripts" / "build_dist.py"
    if build_script.exists():
        if not run_cmd("Stage 1: Build Distribution", [sys.executable, str(build_script)]):
            return 1
    else:
        print("[INFO] Stage 1: No scripts/build_dist.py found; skipping build.")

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

    # Stage 3: Local Invariant Smoke Checks
    hero_test = ROOT / "tests" / "permanent-video-hero-invariant.test.cjs"
    if hero_test.exists():
        if not run_cmd("Stage 3: Permanent Hero Video Smoke Test", ["node", str(hero_test)]):
            return 1

    if args.stage >= 4:
        print("\n--- Stage 4: Staging / Preview ---")
        print("[READY] Local Stages 1-3 passed. Run your preview deploy command (e.g., wrangler pages deploy dist --branch preview).")

    if args.stage == 5:
        print("\n--- Stage 5: Production Release Gate ---")
        if not args.authorize_production:
            print("[BLOCKED] Production deploy requires explicit user authorization (--authorize-production).")
            return 2
        print("[AUTHORIZED] Production gate unlocked after Stages 1-4.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
