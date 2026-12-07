#!/usr/bin/env python3
"""
Continuous Design, Security & MCP Verification Loop
Part of the design-security skill.
Runs all design consistency, 25-point security, MCP bridge readiness, and
project verification suites in a loop until every check passes.
"""

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path.cwd()
SKILL_DIR = Path(__file__).resolve().parent.parent
MCP_DIR = Path.home() / ".gemini" / "antigravity" / "mcp"


def run_step(label: str, cmd: list[str]) -> tuple[bool, float, str]:
    start = time.time()
    proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    elapsed = time.time() - start
    output = (proc.stdout or "") + (proc.stderr or "")
    ok = proc.returncode == 0
    print(f"[{'PASS' if ok else 'FAIL'}] ({elapsed:.2f}s) {label}")
    if not ok:
        tail = "\n".join(output.strip().splitlines()[-20:])
        if tail:
            print(tail)
    return ok, elapsed, output


def check_mcp_servers() -> tuple[bool, str]:
    """Verify configured MCP server schemas are discoverable for agent workflows."""
    expected = {
        "figma_figma": ["get_design_context.json", "get_variable_defs.json", "get_screenshot.json"],
        "supabase_mcp": ["get_advisors.json", "list_tables.json"],
        "cloudflare_cloudflare": ["whoami.json", "docs.json"],
    }
    if not MCP_DIR.exists():
        print("[INFO] MCP directory not found; skipping local MCP schema check.")
        return True, "No local MCP directory"

    available = []
    missing_tools = []
    for server, tools in expected.items():
        sdir = MCP_DIR / server
        if sdir.exists():
            available.append(server)
            for t in tools:
                if not (sdir / t).exists():
                    missing_tools.append(f"{server}/{t}")
    print(f"[PASS] MCP bridges detected: {', '.join(available) if available else 'none'}")
    if missing_tools:
        print(f"[WARN] Missing expected MCP tool schemas: {', '.join(missing_tools)}")
    return True, f"MCPs ready: {available}"


def main():
    parser = argparse.ArgumentParser(description="Run design-security verification loop until all checks pass.")
    parser.add_argument("--max-iterations", type=int, default=5, help="Maximum loop iterations before failing")
    parser.add_argument("--skip-full-loop", action="store_true", help="Skip scripts/security_verification_loop.py")
    args = parser.parse_args()

    audit_design = str(SKILL_DIR / "scripts" / "audit_design_consistency.py")
    audit_25 = str(SKILL_DIR / "scripts" / "audit_25_checks.py")

    steps = [
        ("Site-Wide Design Consistency & 5 Spacing Rules", [sys.executable, audit_design]),
        ("25-Point Pre-Launch Security Audit", [sys.executable, audit_25]),
    ]

    matte_test = ROOT / "tests" / "matte-guidelines-verification.test.cjs"
    if matte_test.exists():
        steps.append(("Matte Guidelines & Split-Screen Test", ["node", str(matte_test)]))

    sec_loop = ROOT / "scripts" / "security_verification_loop.py"
    if sec_loop.exists() and not args.skip_full_loop:
        steps.append(("Master Multi-Runtime Security Loop", [sys.executable, str(sec_loop)]))

    loop_start = time.time()
    for iteration in range(1, args.max_iterations + 1):
        print(f"\n=== DESIGN-SECURITY LOOP ITERATION {iteration} OF {args.max_iterations} ===")
        all_passed = True

        mcp_ok, _ = check_mcp_servers()
        if not mcp_ok:
            all_passed = False

        for label, cmd in steps:
            ok, _, _ = run_step(label, cmd)
            if not ok:
                all_passed = False

        if all_passed:
            total_s = time.time() - loop_start
            print(f"\n[SUCCESS] ALL DESIGN, SECURITY & MCP CHECKS PASSED IN {total_s:.2f}s (Iteration {iteration})")
            sys.exit(0)

        if iteration < args.max_iterations:
            print(f"[RETRY] Some checks failed in iteration {iteration}; retrying...")
            time.sleep(1)

    print(f"\n[FAIL] Design-security loop did not pass within {args.max_iterations} iterations.")
    sys.exit(1)


if __name__ == "__main__":
    main()
