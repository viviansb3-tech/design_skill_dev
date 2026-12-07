---
name: design-security
description: >-
  25-point pre-launch application security and design invariant skill. Enforces server-side auth,
  RBAC, data ownership, secret hygiene, XSS/SQLi/CSRF/upload defenses, security headers, dependency
  hygiene, and matte UI invariants before deployment. Use when finalizing an app, auditing security,
  or checking pre-launch readiness.
---

# Design & Pre-Launch Security Skill

Run all 25 pre-launch security checks, Apple UI/UX checks, and design invariant checks before deploying any application. Adapt the audit and UI recommendations to what the user wants, and ask targeted questions when key project context is missing.
Remember:
- Hiding an admin button in the UI does **not** protect an admin route.
- Hiding an API key or secret in frontend JavaScript does **not** make it a secret.

---

## Adaptive Discovery & Missing-Info Questions

Before applying changes or generating a client deliverable, inspect the repo first, then ask the user only for what is missing:
1. **Visual & UX Direction:** Should the UI follow **Apple HIG Fluid/Translucent**, **Flat Matte Institutional**, or a **Custom Brand Guide** (or a Figma frame via `figma_figma`)?
2. **Target Stack & MCPs:** Which backend/edge services are in scope (`Supabase`, `Cloudflare Workers`, `Vercel`, `Node/Express/SQLite`) so the matching MCP checks run?
3. **Commercial / Deliverable Mode:** Is this for your own product, or are you preparing a **paid client Audit Certificate** (`--client-report`) that needs the client's name, domain, and your checkout/branding details?
4. **Auth & Role Boundaries:** Which roles exist (`public`, `student`, `teacher`, `parent`, `admin`, `owner`) and which routes must fail closed?

---

## Automated Pre-Launch Loop & Audit Scripts

Run the continuous verification loop (runs design consistency, 25-point security, MCP bridge checks, and platform suites until everything passes):
```sh
python3 .agents/skills/design-security/scripts/run_design_security_loop.py
```

Or run individual checks:
```sh
python3 .agents/skills/design-security/scripts/audit_25_checks.py
python3 .agents/skills/design-security/scripts/audit_design_consistency.py
```

## Continuous Loop & MCP Connection Protocol

When executing this skill on any repository, **loop until all checks pass**:
1. Run `run_design_security_loop.py`.
2. If any check fails or requires live platform verification, **connect the relevant MCP server** via `call_mcp_tool` (read its schema in `~/.gemini/antigravity/mcp/<serverName>/` first):
   - **Figma (`figma_figma`)**: Use `get_design_context`, `get_variable_defs`, and `get_screenshot` to align UI spacing (`8 / 16 / 24`), matte tokens, and Figma frames; use `send_code_to_figma` to sync updates back.
   - **Supabase (`supabase_mcp`)**: Use `list_tables`, `get_advisors`, and `execute_sql` to verify Row-Level Security (RLS) policies (Check #4) and storage/database lockdown (Check #20).
   - **Cloudflare (`cloudflare_cloudflare`)**: Use `whoami`, `docs`, and `execute` to verify Worker routes, edge security headers (Check #19), and protected path rules (Check #20).
3. Remediate every failed check and re-run `run_design_security_loop.py` until it exits `0` with `[SUCCESS]`.

---

## The 25 Pre-Launch Security Checks & Exact Audit Prompts

### 1. Protect your admin routes
- **Prompt**: *"Audit every admin route and admin page. Confirm that server-side authentication and admin role authorization run on every admin endpoint, not just hidden UI buttons."*
- **Verify**: Every `/api/admin/*`, `/api/v1/admin/*`, and `/functions/v1/*/admin/*` route enforces `auth` / `requireRoles("admin", "owner")` on the server.

### 2. Enforce permissions on the server side
- **Prompt**: *"Check every API endpoint that creates, updates, or deletes data. Confirm role and permission checks happen on the server before any database write."*
- **Verify**: No mutating route relies solely on client-side disabled buttons or hidden tabs.

### 3. Make sure users can only access their own data
- **Prompt**: *"Audit all user-scoped endpoints for IDOR vulnerabilities. Confirm authenticated users can only read or modify records linked to their own account or verified children/students."*
- **Verify**: Queries filter by `req.auth.studentId`, `req.auth.teacherId`, or `parentCanAccess(req.auth.accountId, studentId)`.

### 4. Enable role-level security where appropriate
- **Prompt**: *"Verify Row-Level Security (RLS) policies on managed databases and role gates across edge/API bridges so unauthenticated or lower-privilege tokens cannot bypass access controls."*
- **Verify**: Supabase RLS enabled on all `rf_*` tables; edge and Express routes enforce explicit role gates.

### 5. Verify email addresses
- **Prompt**: *"Check registration, login, and account linking flows to confirm email verification is enforced before granting privileged portal access."*
- **Verify**: `email_confirmed_at` / verification token checks are enforced and unverified accounts cannot self-promote.

### 6. Hash passwords securely
- **Prompt**: *"Inspect password storage and verification. Confirm passwords are hashed with a strong slow KDF (scrypt, bcrypt, or argon2) with per-user random salts and timing-safe comparison."*
- **Verify**: `crypto.scryptSync` + `crypto.timingSafeEqual` (or bcrypt/argon2); zero plaintext, MD5, or SHA1 password storage.

### 7. Keep auth tokens out of insecure browser storage
- **Prompt**: *"Audit how session tokens and cookies are stored in the browser. Prefer HttpOnly, Secure, SameSite cookies for session authority and avoid exposing long-lived admin/signing secrets in localStorage."*
- **Verify**: Session cookies use `httpOnly: true`, `sameSite: 'lax'` (or `'strict'`), and `secure: true` in production.

### 8. Keep API keys and secrets on the server
- **Prompt**: *"Scan all frontend HTML, JS, and CSS files for hardcoded API keys, service-role keys, SMTP credentials, or private tokens. Move any server secrets strictly to server environment variables."*
- **Verify**: Zero `SERVICE_ROLE`, `ADMIN_KEY`, `SMTP_PASS`, `AUTH_SECRET`, or private API keys in `assets/` or `dist/`.

### 9. Check your environment variables
- **Prompt**: *"Verify all required environment variables are documented in .env.example and validated at server startup in production mode."*
- **Verify**: `validateProductionSecrets()` fails fast when critical production secrets are missing.

### 10. Remove .env files and secrets from GitHub
- **Prompt**: *"Check git tracked files and .gitignore to ensure no .env, private key, or credential files are tracked or committed."*
- **Verify**: `git ls-files` contains zero `.env` (excluding `.env.example`), `.pem`, or `.key` files, and `.gitignore` ignores them.

### 11. Check your git history for leaked secrets
- **Prompt**: *"Scan git commit history for accidentally committed API keys, passwords, or tokens, and rotate any exposed credentials immediately."*
- **Verify**: Run secret pattern scan across `git log -p` / `git grep` with zero live credentials found.

### 12. Keep sensitive data out of your logs
- **Prompt**: *"Audit server logging and error handlers to ensure passwords, session tokens, OTPs, and full PII payloads are never printed to logs."*
- **Verify**: Request loggers redact `authorization`, `cookie`, `password`, `token`, and `base64` payloads.

### 13. Use parameterized database queries
- **Prompt**: *"Audit all SQL queries to confirm parameterized placeholders (?) are used instead of string concatenation with user input."*
- **Verify**: All `db.prepare(...)` / `bookshopDb.prepare(...)` calls bind parameters with `?`.

### 14. Validate and sanitize form inputs
- **Prompt**: *"Check all form submission and API endpoints for strict input validation, type checks, length limits, and email/phone normalization."*
- **Verify**: `cleanString()`, `normaliseEmail()`, `validEmail()`, and allowlists validate every incoming body/query field.

### 15. Protect against cross-site scripting (XSS)
- **Prompt**: *"Audit DOM rendering in client scripts for unsafe innerHTML/outerHTML with user-supplied data and verify Content-Security-Policy headers."*
- **Verify**: Prefer `textContent` and `createElement`, escape any HTML fragments with `escapeHtml()`, and enforce strict CSP headers.

### 16. Validate file uploads
- **Prompt**: *"Inspect all file upload endpoints for MIME type + magic-byte validation, file size limits, sanitized filenames, and non-webroot private storage."*
- **Verify**: Magic-byte checks (PDF/PNG/JPEG/WebP), <= 10 MB size limits, SHA-256 filenames, and storage outside `dist/` / public webroot.

### 17. Verify webhook signatures
- **Prompt**: *"Confirm all incoming webhooks, signed viewing links, and SSO tokens verify cryptographic HMAC signatures using timing-safe comparison and expiration checks."*
- **Verify**: `crypto.timingSafeEqual` + `exp` timestamp checks on webhooks, vault links, and SSO tokens.

### 18. Rate limit sensitive requests
- **Prompt**: *"Verify rate limiting is active on login, registration, password recovery, OTP, and public form endpoints."*
- **Verify**: `express-rate-limit` / edge rate limiters protect auth, recovery, and submission routes.

### 19. Add security headers
- **Prompt**: *"Verify HTTP security headers across both edge workers and origin servers: CSP, HSTS, X-Frame-Options, X-Content-Type-Options, Referrer-Policy, and Permissions-Policy."*
- **Verify**: `_headers`, `school-worker.mjs`, and `helmet` enforce all required headers.

### 20. Lockdown your database and storage permissions
- **Prompt**: *"Confirm direct HTTP access to .db, .sqlite, private_vault/, storage/, and config files is blocked at both the edge gateway and application server."*
- **Verify**: Edge worker and Express block dotfiles, `*.db`, `*.sqlite`, `server/`, `storage/`, and `private_vault/`.

### 21. Secure your API endpoints
- **Prompt**: *"Audit CORS allowlists, CSRF protection, request body size caps, and fail-closed error handling across all API routes."*
- **Verify**: Explicit `ALLOWED_ORIGINS` CORS, `csrfProtect` on cookie-authenticated mutations, and bounded JSON limits.

### 22. Turn off debug mode in production
- **Prompt**: *"Confirm debug flags, test header bypasses (x-test-*), and verbose stack traces are disabled when NODE_ENV=production."*
- **Verify**: `IS_PROD` disables test bypasses and hides internal stack traces from HTTP responses.

### 23. Update vulnerable dependencies
- **Prompt**: *"Run dependency vulnerability audits (npm audit / pip-audit) across all packages and resolve high/critical CVEs."*
- **Verify**: `npm audit --omit=dev` (and sub-apps) reviewed with zero unaddressed critical vulnerabilities.

### 24. Remove unused packages and endpoints
- **Prompt**: *"Audit package.json dependencies and server route handlers to remove dead endpoints, unused packages, and temporary debug routes."*
- **Verify**: No orphaned debug/prototype routes or unused production dependencies remain.

### 25. Scan for exposed files and secrets, and run a full security audit before you deploy
- **Prompt**: *"Verify the production build manifest excludes all server code, databases, tests, and env files, then run the full multi-runtime security verification suite before deploying."*
- **Verify**: `deploy-manifest.json` + `dist/` verified clean and `scripts/security_verification_loop.py` passes 100%.

---

## Design & Aesthetic Invariants

- **Zero Inline Styles**: Never use `style="..."` attributes in HTML; use external matte CSS classes.
- **Zero Em-Dashes**: Never use `\u2014` in markup, scripts, or docs; use colons `:` or standard hyphens `-`.
- **Zero Emojis**: Keep academic and technical interfaces distraction-free.
- **Matte Finish & Strong Contrast**: Flat surfaces with crisp 1px borders (`#BFB7AA` / `#444B50`), rich high-contrast flat colors (`#2C5270`, `#A86D2B`, `#4D6B42`, `#182026`), zero drop shadows, zero neon glow, zero glossy gradients.
- **5 Spacing Rules**:
  1. **One Scale**: `8px`, `16px`, `24px` (`--rf-space-1`, `--rf-space-2`, `--rf-space-3`).
  2. **Group Things**: `8px` inside a group, `24px` between groups.
  3. **One Margin**: Everything starts on the same left alignment line.
  4. **Equal Padding**: Uniform padding on every side of a card (`16px` or `24px`).
  5. **Room for Thumbs**: Buttons `>= 48px` tall with `8px` gap between them.
- **Search Recognition & SEO**:
  - Every public landing page must have a unique `<title>`, `<meta name="description">`, `<meta name="keywords">` (researched high-intent local/category keywords), `<link rel="canonical">`, Open Graph tags, and `schema.org` JSON-LD on `index.html`.
  - Keep `robots.txt` and `sitemap.xml` synchronized with public pages.
