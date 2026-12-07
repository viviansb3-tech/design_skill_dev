# design_skill_dev

Reusable Antigravity & Claude agent skills for **Pre-Launch Security (25-Point Audit)**, **Design Consistency & 5 Spacing Rules**, **Matte Design Systems**, **Motion Engineering**, and **Multi-Runtime Verification**.

## The 5 Spacing Rules
1. **Pick one scale**: `8px`, `16px`, `24px` (`--rf-space-1`, `--rf-space-2`, `--rf-space-3`).
2. **Group things**: `8px` inside a group, `24px` between groups.
3. **One margin**: Everything starts on the same left alignment line.
4. **Equal padding**: Equal padding on every side of a card (`16px` or `24px`).
5. **Room for thumbs**: Buttons at least `48px` tall (`54px` primary CTA) with `8px` between them.

## Included Skills

| Skill | Path | Source / Purpose |
| :--- | :--- | :--- |
| **design-security** | `skills/design-security/SKILL.md` | 25-point pre-launch security checklist + `audit_25_checks.py` + `audit_design_consistency.py`. |
| **ridgefield-site-guidelines** | `skills/ridgefield-site-guidelines/SKILL.md` | Matte finish design system + 5 spacing rules + split-screen auth UX. |
| **verify-ridgefield** | `skills/verify-ridgefield/SKILL.md` | Multi-runtime verification runbook (JavaScriptCore, Node.js, Python, manifest sync). |
| **frontend-design** | `skills/frontend-design/SKILL.md` | Anthropic's official frontend design skill. |
| **taste-skill** | `skills/taste-skill/SKILL.md` | `Leonxlnx/taste-skill` anti-slop UI & multi-viewport guidelines. |
| **emilkowalski-skills** | `skills/emilkowalski-skills/` | Emil Kowalski's motion & animation engineering skills (`animate`, `review-animations`, `emil-design-eng`, etc.). |
| **impeccable** | `skills/impeccable/SKILL.md` | `pbakaus/impeccable` design commands & visual audit system. |

## Companion Plugins & Platform Skills
- **Figma** (Antigravity Marketplace plugin: `antigravity-plugins-partners/plugin/figma`)
- **Cloudflare Workers & Deployment**: `cloudflare`, `workers-best-practices`, `workers-development`, `wrangler`, `cf-cli`, `web-perf`

## Quick Reuse on Any Project

```sh
# Copy all skills into your project's .agents/skills/ or global ~/.agents/skills/
cp -R skills/* ~/.agents/skills/

# Run 25-point security & design consistency audits
python3 skills/design-security/scripts/audit_25_checks.py
python3 skills/design-security/scripts/audit_design_consistency.py
```
