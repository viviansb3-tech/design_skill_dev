# design_skill_dev

**By Vivian Sibanda (`viviansb3-tech`)**

I built this skill pack while shipping and hardening **Ridgefield Academy** — a 71-page school platform running on SQLite, Supabase, and Cloudflare Workers. Every rule in here came from fixing real problems in production: inline styles creeping into templates, washed-out buttons in dark mode, missing security headers, unguarded admin routes, and inconsistent card spacing.

Instead of guessing every time you launch a site or client portal, `design_skill_dev` gives your AI coding agent a strict checklist it actually runs and verifies until everything passes.

## What Is Inside

- **`design-security` (My Core Verification Engine):** Runs 25 pre-launch security checks, spacing & matte consistency audits, Apple UI/UX checks, and MCP readiness (`Figma`, `Supabase`, `Cloudflare`) in a continuous loop.
- **`apple-ui-ux` (Visual + Behavioral Ergonomics):** Full Apple HIG & Fluid Interfaces rules — how screens should look (8pt grid, `44px` minimum touch targets, optical typography, tabular numerals, calm semantic contrast) and behave (instant `:active` feedback, interruptible springs, 4-kind feedback, `prefers-reduced-motion`, keyboard `:focus-visible`).
- **`ridgefield-site-guidelines` & `verify-ridgefield`:** The matte paper palette, split-screen layout, and multi-runtime verification patterns proven on Ridgefield Academy.
- **Included Open-Source Companions (MIT):** `frontend-design`, `taste-skill`, `impeccable`, and `emilkowalski-skills` for motion engineering.

## Quick Start

```sh
# 1. Install globally for all your projects (~/.agents/skills)
./install.sh

# 2. Or install into a specific project
./install.sh /path/to/your-project/.agents/skills

# 3. Run the verification loop
python3 ~/.agents/skills/design-security/scripts/run_design_security_loop.py

# 4. Generate a client-ready HTML Audit Certificate (Pro / Agency)
python3 ~/.agents/skills/design-security/scripts/run_design_security_loop.py --client-report audit-certificate.html
```

## Commercial Use & Support
Core skill guides are free for personal projects. Commercial teams, agencies, and client-facing audit certificates (`--client-report`) use an **Ed25519-signed license key** via PayPal. See [PRICING.md](PRICING.md) and [MONETIZATION.md](MONETIZATION.md).
