# design_skill_dev

Reusable Antigravity & Claude agent skills for **Pre-Launch Security (25-Point Audit)**, **Design Consistency & 5 Spacing Rules**, **Matte Design Systems**, **Motion Engineering**, and **Multi-Runtime Verification**.

## Folder Structure

```text
design_skill_dev/
├── README.md
├── install.sh
└── skills/
    ├── security/
    │   ├── design-security/
    │   │   ├── SKILL.md
    │   │   └── scripts/
    │   │       ├── audit_25_checks.py
    │   │       ├── audit_design_consistency.py
    │   │       └── run_design_security_loop.py
    │   └── verify-ridgefield/
    │       └── SKILL.md
    ├── design/
    │   ├── ridgefield-site-guidelines/
    │   │   └── SKILL.md
    │   ├── frontend-design/
    │   │   └── SKILL.md
    │   ├── taste-skill/
    │   │   └── SKILL.md
    │   └── impeccable/
    │       ├── SKILL.md
    │       └── reference/
    └── motion/
        └── emilkowalski-skills/
            ├── animate/
            ├── review-animations/
            └── ... (21 motion skills)
```

## Quick Install & Reuse

```sh
# Install globally for all projects (~/.agents/skills)
./install.sh

# Or install into a specific project
./install.sh /path/to/project/.agents/skills

# Run the continuous loop (Design + 25-Point Security + MCP Bridges)
python3 ~/.agents/skills/design-security/scripts/run_design_security_loop.py
```
