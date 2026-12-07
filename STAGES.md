# Repository Stages (`design_skill_dev`)

This repository enforces a **3-Stage CI & Release Pipeline** (`.github/workflows/ci.yml`) paired with the **5-Stage `deploy-pipeline` Skill**:

1. **Stage 1 - Unit & License Tests (`stage_1_unit_tests`)**:
   - Validates Ed25519 key generation, tamper rejection, expiry rejection, and storefront checkout integrity (`tests/test_licensing_and_audits.py`).
2. **Stage 2 - Apple UI/UX & Security Audit (`stage_2_design_and_apple_audit`)**:
   - Runs `audit_apple_ui_ux.py` and `audit_25_checks.py` across the storefront and skill scripts.
3. **Stage 3 - Package & Install Verification (`stage_3_release_package`)**:
   - Verifies `./install.sh` cleanly installs all security, design, motion, and `deploy-pipeline` skills.
