# design_skill_dev

Reusable Antigravity agent skills for **Pre-Launch Application Security (25-Point Audit)**, **Matte Design Systems**, and **Multi-Runtime Platform Verification**.

## Included Skills

| Skill | Path | Purpose |
| :--- | :--- | :--- |
| **design-security** | `skills/design-security/SKILL.md` | 25-point pre-launch security checklist, exact audit prompts, automated scanner (`scripts/audit_25_checks.py`), and matte/zero-inline-style invariants. |
| **ridgefield-site-guidelines** | `skills/ridgefield-site-guidelines/SKILL.md` | Matte finish design system: flat 1px borders, zero drop shadows, zero gradients, 52px fields, 54px primary buttons, and split-screen auth UX. |
| **verify-ridgefield** | `skills/verify-ridgefield/SKILL.md` | Multi-runtime verification runbook (JavaScriptCore, Node.js, Python, distribution manifest sync, and 25-point security check). |

## Companion Platform Skills Used on This Site

- Cloudflare Workers & Deployment: `cloudflare`, `workers-best-practices`, `workers-development`, `wrangler`, `cf-cli`, `web-perf`

## Quick Usage

Copy `skills/*` into your project's `.agents/skills/` directory, or run the 25-point scanner directly:

```sh
python3 skills/design-security/scripts/audit_25_checks.py
```
