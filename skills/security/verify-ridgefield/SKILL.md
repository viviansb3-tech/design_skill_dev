---
name: verify-ridgefield
description: >-
  Audits and verifies the Ridgefield Academy platform security posture, multi-runtime test suites,
  timetable collision engine, and production distribution manifest.
  Use when the user asks to verify tests, check security, build distributions, or audit compliance.
---

# Ridgefield Academy: Platform Verification Skill

This runbook executes the complete multi-runtime verification cycle and ensures all platform invariants are certified.

## Procedures

### Step 1: Run Master Security & Compliance Loop
Executes Apple JavaScriptCore tests, Node.js suites, Python unittests, and audits for zero inline styles and zero em-dashes:
```sh
python3 scripts/security_verification_loop.py
```

### Step 2: Sync Production Distribution
Synchronizes all verified static assets into `dist/` and updates `deploy-manifest.json` and `ridgefield-deploy.zip`:
```sh
python3 scripts/build_dist.py
```

### Step 3: Run Subsystem Engine Tests
Validates the 8-period timetable scheduling algorithm and database account preservation:
```sh
node tests/timetable-term-blocking.cjs
node --test Ridgelearn/tests/prescribed-textbooks-db-merge.test.mjs
node --test Ridgelearn/tests/teacher-lesson-request-scheduler.test.mjs
```

### Step 4: Confirm Strict Invariants
Ensure no em-dashes or inline styles were inadvertently introduced:
```sh
python3 -c "from scripts.security_verification_loop import audit_zero_inline_styles, audit_zero_em_dashes; audit_zero_inline_styles(); audit_zero_em_dashes()"
```

### Step 5: Run 25-Point Design & Pre-Launch Security Audit
Run the `design-security` skill scanner:
```sh
python3 .agents/skills/design-security/scripts/audit_25_checks.py
```
