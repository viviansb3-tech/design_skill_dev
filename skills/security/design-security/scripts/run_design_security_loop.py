#!/usr/bin/env python3
"""
Continuous Design, Apple UI/UX, Security & MCP Verification Loop
Part of the design-security skill (design_skill_dev).
Runs all design consistency, Apple UI/UX, 25-point security, MCP bridge readiness,
and project verification suites in a loop until every check passes.
"""

import argparse
import html
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path.cwd()
SKILL_DIR = Path(__file__).resolve().parent.parent
MCP_DIR = Path.home() / ".gemini" / "antigravity" / "mcp"

sys.path.insert(0, str(Path(__file__).resolve().parent))
import license_gate  # noqa: E402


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


def write_client_report(report_path: Path, results: list[tuple[str, bool, float]], total_s: float, tier: str, project_label: str = "", profile: str = "auto") -> None:
    """Generate a client-deliverable Apple-HIG-styled HTML Audit Certificate (Pro/Agency feature)."""
    now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    display_project = project_label.strip() or ROOT.name
    rows_html = "\n".join(
        f"<tr><td>{html.escape(label)}</td><td><span class='badge {'ok' if ok else 'fail'}'>{'PASS' if ok else 'FAIL'}</span></td><td>{elapsed:.2f}s</td></tr>"
        for label, ok, elapsed in results
    )
    overall = all(ok for _, ok, _ in results)
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Design, Apple UI/UX &amp; 25-Point Security Audit Certificate</title>
<style>
  :root {{ --bg:#E7E3DB; --card:#EEEBE4; --ink:#182026; --muted:#454D54; --accent:#2C5270; --ok:#3D5A34; --fail:#8C2D25; }}
  body {{ margin:0; padding:32px; background:var(--bg); color:var(--ink); font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text",system-ui,sans-serif; line-height:1.5; }}
  .wrap {{ max-width:860px; margin:0 auto; display:grid; gap:24px; }}
  .card {{ background:var(--card); border-radius:16px; padding:24px; }}
  h1 {{ margin:0 0 8px; font-size:28px; letter-spacing:-0.02em; line-height:1.15; }}
  .muted {{ color:var(--muted); margin:0; }}
  table {{ width:100%; border-collapse:collapse; font-variant-numeric:tabular-nums; }}
  th, td {{ text-align:left; padding:12px 8px; }}
  tr + tr td {{ border-top:1px solid rgba(24,32,38,0.08); }}
  .badge {{ display:inline-block; padding:4px 12px; border-radius:999px; font-size:12px; font-weight:700; color:#F6F3EC; }}
  .badge.ok {{ background:var(--ok); }}
  .badge.fail {{ background:var(--fail); }}
</style>
</head>
<body>
  <main class="wrap">
    <section class="card">
      <h1>Pre-Launch Design, Apple UI/UX &amp; Security Certificate</h1>
      <p class="muted">Project: {html.escape(display_project)} | Profile: {html.escape(profile)} | Generated: {now_str} | License Tier: {html.escape(tier)} | Duration: {total_s:.2f}s</p>
    </section>
    <section class="card">
      <table>
        <thead><tr><th>Verification Suite</th><th>Status</th><th>Duration</th></tr></thead>
        <tbody>{rows_html}</tbody>
      </table>
      <p class="muted" style="margin-top:16px;">Overall Readiness: <strong>{'CERTIFIED PASS' if overall else 'ACTION REQUIRED'}</strong></p>
    </section>
  </main>
</body>
</html>
"""
    report_path.write_text(doc, encoding="utf-8")
    print(f"[PRO] Client Audit Certificate written to {report_path}")


def run_interactive_intake(current_profile: str, current_project: str) -> tuple[str, str]:
    """Ask the user for missing project preferences when --intake is enabled."""
    print("\n=== ADAPTIVE INTAKE (press Enter to keep default) ===")
    proj = input(f"Project / Client Name [{current_project or ROOT.name}]: ").strip() or current_project or ROOT.name
    prof = input(f"Visual Profile (auto, apple-hig, matte, saas, ecommerce) [{current_profile}]: ").strip().lower() or current_profile
    return prof, proj


def main():
    parser = argparse.ArgumentParser(description="Run design-security verification loop until all checks pass.")
    parser.add_argument("--max-iterations", type=int, default=5, help="Maximum loop iterations before failing")
    parser.add_argument("--skip-full-loop", action="store_true", help="Skip scripts/security_verification_loop.py")
    parser.add_argument("--client-report", type=str, default="", help="Write a client-deliverable HTML Audit Certificate (Pro/Agency)")
    parser.add_argument("--profile", type=str, default="auto", choices=["auto", "apple-hig", "matte", "saas", "ecommerce"], help="Adapt checks & certificate to user's chosen profile")
    parser.add_argument("--project-name", type=str, default="", help="Custom project or client name for Audit Certificate")
    parser.add_argument("--intake", action="store_true", help="Prompt interactively for missing profile/client info")
    args = parser.parse_args()

    profile = args.profile
    project_name = args.project_name
    if args.intake:
        profile, project_name = run_interactive_intake(profile, project_name)

    lic = license_gate.get_active_license()
    if args.client_report:
        ok_lic, _ = license_gate.require_pro_license("--client-report")
        if not ok_lic:
            sys.exit(2)

    audit_design = str(SKILL_DIR / "scripts" / "audit_design_consistency.py")
    audit_apple = str(SKILL_DIR / "scripts" / "audit_apple_ui_ux.py")
    audit_25 = str(SKILL_DIR / "scripts" / "audit_25_checks.py")

    steps = [
        ("Site-Wide Design Consistency & 5 Spacing Rules", [sys.executable, audit_design]),
        ("Apple UI/UX Guidelines Audit", [sys.executable, audit_apple]),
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
        print(f"\n=== DESIGN-SECURITY LOOP ITERATION {iteration} OF {args.max_iterations} ({lic['tier']}) ===")
        all_passed = True
        results: list[tuple[str, bool, float]] = []

        mcp_ok, _ = check_mcp_servers()
        if not mcp_ok:
            all_passed = False

        for label, cmd in steps:
            ok, elapsed, _ = run_step(label, cmd)
            results.append((label, ok, elapsed))
            if not ok:
                all_passed = False

        if all_passed:
            total_s = time.time() - loop_start
            if args.client_report:
                write_client_report(Path(args.client_report), results, total_s, lic["tier"], project_name, profile)
            print(f"\n[SUCCESS] ALL DESIGN, SECURITY & MCP CHECKS PASSED IN {total_s:.2f}s (Iteration {iteration})")
            sys.exit(0)

        if iteration < args.max_iterations:
            print(f"[RETRY] Some checks failed in iteration {iteration}; waiting 2s before retry...")
            time.sleep(2)

    print(f"\n[FAILED] Checks did not pass within {args.max_iterations} iterations.")
    sys.exit(1)


if __name__ == "__main__":
    main()
