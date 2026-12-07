# Pricing & Commercial Tiers

`design_skill_dev` uses an **Open-Core** model: individuals can explore the core design rules free on personal projects, while commercial teams, agencies, and client-facing audits require a paid license.

| Tier | Price | Includes |
| --- | --- | --- |
| **Community (Free)** | `$0` | Core `apple-ui-ux`, `frontend-design`, and `taste-skill` guides; local design consistency check (`audit_design_consistency.py`) for personal/non-commercial projects. |
| **Pro Individual** | `$29/mo` or `$149/yr` | Full **25-Point Pre-Launch Security Audit**, **Apple UI/UX Automated Gate**, **Continuous MCP Loop** (Figma + Supabase + Cloudflare), `--client-report` HTML Audit Certificates, and commercial rights for 1 developer. |
| **Agency / Team** | `$99/mo` or `$499/yr` | Everything in Pro for up to **10 developers**, unlimited client websites, white-label client audit certificates, and CI/CD GitHub Action gating. |
| **Enterprise** | `$1,500/yr` | Unlimited seats, air-gapped offline license keys, custom organization design/security rulesets, and dedicated compliance templates. |

## Productized Client Audit Service (Direct Revenue)
Agencies and freelancers using **Pro** or **Agency** can run:
```sh
python3 ~/.agents/skills/design-security/scripts/run_design_security_loop.py --client-report client-audit-certificate.html
```
Export `client-audit-certificate.html` to PDF and deliver it as a **$500–$2,500 Pre-Launch Security & Apple UI/UX Audit** for client sites.

## Activating a License
```sh
export DESIGN_SKILL_LICENSE_KEY="RF-PRO-YYYYMMDD-XXXXXXXXXXXX"
# Or save it once:
echo "RF-PRO-YYYYMMDD-XXXXXXXXXXXX" > ~/.design_skill_license
```
