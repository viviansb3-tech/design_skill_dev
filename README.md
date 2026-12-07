# design_skill_dev

Reusable Antigravity & Claude agent skills for **Apple UI/UX (HIG & Fluid Interfaces)**, **Pre-Launch Security (25-Point Audit)**, **Design Consistency & 5 Spacing Rules**, **Matte Design Systems**, **Motion Engineering**, and **Commercial Client Audit Certificates**.

## What's New
- **`apple-ui-ux` Skill (`skills/design/apple-ui-ux/SKILL.md`)**: Complete Apple UI/UX visual rules (Clarity, Deference, Depth, Optical Typography, 8pt Grid, 44px Touch Targets, Semantic Light/Dark Colors, Translucent Chrome) and behavioral rules (Zero-Latency Pointer-Down Response, Interruptible Springs, Velocity Handoff, Momentum Projection, Rubber-Banding, 4-Kind Feedback, Wayfinding, and Reduced-Motion Accessibility) + automated `audit_apple_ui_ux.py`.
- **Open-Core Monetization & Licensing (`PRICING.md`, `MONETIZATION.md`, `license_gate.py`)**: Commercial licensing gate (`RF-PRO-...`, `RF-AGENCY-...`), key generator (`scripts/generate_license.py`), checkout webhook (`billing/webhook_example.py`), and `--client-report` HTML Audit Certificate generator.

## Quick Install & Reuse

```sh
# Install globally for all projects (~/.agents/skills)
./install.sh

# Or install into a specific project
./install.sh /path/to/project/.agents/skills

# Run the continuous loop (Design + Apple UI/UX + 25-Point Security + MCP Bridges)
python3 ~/.agents/skills/design-security/scripts/run_design_security_loop.py

# Generate a client-deliverable Audit Certificate (Pro / Agency)
python3 ~/.agents/skills/design-security/scripts/run_design_security_loop.py --client-report audit-certificate.html
```
