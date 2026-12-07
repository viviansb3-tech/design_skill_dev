---
name: deploy-pipeline
description: >-
  Staged deployment skill by Vivian Sibanda (design_skill_dev). Enforces a strict 5-stage release
  pipeline (Build -> Design/Apple UI/UX/Security Gate -> Local Smoke Test -> Staging Preview ->
  Authorized Production Release) so no broken or insecure build ever reaches production.
---

# Staged Deployment Skill (`deploy-pipeline`)

Never deploy straight from an unverified working tree to production. Always follow the 5 stages below in order, and ask the user for any missing target/environment info first.

## Stage 0: Discovery & Missing-Info Questions
Before starting a deployment, check what is already configured (`wrangler.toml`, `vercel.json`, `.github/workflows/`, `package.json`) and ask only for what is missing:
1. **Target Host:** Cloudflare Workers/Pages, Vercel, Railway, or GitHub Pages?
2. **Target Stage:** Local preview, Staging/Preview URL, or Production release?
3. **Authorization:** Do you explicitly authorize running remote production deploy commands after Stages 1-4 pass?

## Stage 1: Build & Pre-Flight Integrity
- Run the project's distribution/build script (for Ridgefield Academy: `python3 scripts/build_dist.py`).
- Verify manifest file counts, static assets, and permanent invariants (e.g. `node tests/permanent-video-hero-invariant.test.cjs`).
- Confirm zero untracked `.env` or secret files in `git status`.

## Stage 2: Design, Apple UI/UX & 25-Point Security Gate
- Run the continuous verification loop until `[SUCCESS]`:
  ```sh
  python3 ~/.agents/skills/design-security/scripts/run_design_security_loop.py
  ```
- Connect relevant MCP servers (`cloudflare_cloudflare`, `supabase_mcp`, `figma_figma`) when edge headers, RLS policies, or design tokens need live verification.

## Stage 3: Local / Preview Smoke Test
- Start the local preview server (`node server/server.js` or `wrangler dev`).
- Verify HTTP `200` on key routes (`/`, `/learning-platform.html`, `/admin.html`, `/student-portal.html`, `/teacher-portal.html`) and zero console/network errors.

## Stage 4: Staging / Preview Deploy
- Deploy to a non-production preview/staging environment first (e.g. `wrangler pages deploy dist --branch preview` or `vercel deploy`).
- Verify live preview URLs and API health endpoints before promoting.

## Stage 5: Production Release Gate (Explicit Authorization Required)
- **NEVER** execute production deployment (`wrangler deploy`, `wrangler pages deploy` to main, or remote database migrations) unless the user has explicitly authorized it in the current conversation.
- After production deploy, verify live HTTP `200`, security headers, and rollback readiness.

## Automated Staged Runner
```sh
python3 ~/.agents/skills/deploy-pipeline/scripts/run_staged_deploy.py --stage 3
```
Passing `--stage 5 --authorize-production` is required to unlock the production gate.
