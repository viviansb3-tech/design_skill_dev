# Pricing & Licensing

`design_skill_dev` is built so solo builders can learn and test for free, while agencies and commercial teams pay fairly for client-deliverable certificates and CI enforcement.

| Plan | Price (USD via PayPal) | What You Get |
| --- | --- | --- |
| **Personal / Open Source** | `$0` | Core `SKILL.md` guides (`apple-ui-ux`, `frontend-design`, `taste-skill`) and local design consistency checks on personal projects. |
| **Pro Builder** | `$29 / month` or `$149 / year` | Full **25-Point Security Audit**, **Apple UI/UX Automated Gate**, **Continuous MCP Loop**, `--client-report` HTML Audit Certificates, and commercial rights for 1 builder. |
| **Agency / Studio** | `$99 / month` or `$499 / year` | Everything in Pro for up to **10 seats**, unlimited client sites, custom `--project-name` certificates, and CI/CD release gates. |
| **Custom / Enterprise** | `$1,500 / year` | Unlimited seats, air-gapped offline Ed25519 keys, and custom rulesets tailored to your stack. |

## Turn Your Audits Into Client Revenue
If you build websites or portals for clients, run:
```sh
python3 ~/.agents/skills/design-security/scripts/run_design_security_loop.py \
  --profile apple-hig \
  --project-name "Client Name" \
  --client-report client-audit.html
```
Print `client-audit.html` to PDF and include it as a **Pre-Launch Security & Apple UI/UX Certificate** in your client handoff ($500–$2,500 value).

## Activate Your Key
```sh
export DESIGN_SKILL_LICENSE_KEY="RF-PRO-YYYYMMDD-..."
# Or save it once in your home directory:
echo "RF-PRO-YYYYMMDD-..." > ~/.design_skill_license
```
