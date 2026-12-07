---
name: deploy-pipeline
description: >-
  Generic, staged deployment skill (design_skill_dev). Enforces a strict 5-stage release pipeline
  (Build -> Design/Apple UI/UX/Security Gate -> Local Smoke Test -> Staging Preview -> Authorized
  Production Release) adaptable to any web app, API, or static site.
---

# Staged Deployment Skill (`deploy-pipeline`)

Never deploy straight from an unverified working tree to production. Always follow the 5 stages below in order, adapt to the project's stack, and ask the user for any missing deployment details first.

## Stage 0: Discovery & Missing-Info Questions
Before starting a deployment, inspect the repo (`package.json`, `wrangler.toml`, `wrangler.jsonc`, `vercel.json`, `Dockerfile`, `.github/workflows/`) and ask only for what is missing:
1. **Target Host:** Cloudflare Workers/Pages, Vercel, Netlify, Railway, or custom server?
2. **Build & Output:** Which build command and output directory should be used (e.g., `npm run build` -> `dist/` or `out/`)?
3. **Target Stage:** Local preview, Staging/Preview URL, or Production release?
4. **Authorization:** Do you explicitly authorize running remote production deploy commands after Stages 1-4 pass?

## Stage 1: Build & Pre-Flight Integrity
- Run the project's build step (`npm run build`, `bun run build`, or custom build script).
- Verify build output exists, required environment variables are documented in `.env.example`, and no `.env` or secret files are tracked in `git status`.

## Stage 2: Design, Apple UI/UX & 25-Point Security Gate
- Run the continuous verification loop until `[SUCCESS]`:
  ```sh
  python3 ~/.agents/skills/design-security/scripts/run_design_security_loop.py
  ```
- Connect relevant MCP servers (`cloudflare_cloudflare`, `supabase_mcp`, `figma_figma`) when edge headers, database policies, or design tokens need live verification.

## Stage 3: Local / Preview Smoke Test
- Start the local preview server (`npm run dev`, `wrangler dev`, `vercel dev`, etc.).
- Verify HTTP `200` on the home route and key application routes with zero console or network errors.

## Stage 4: Staging / Preview Deploy
- Deploy to a non-production preview/staging environment first (e.g. `wrangler pages deploy <dir> --branch preview` or `vercel deploy`).
- Verify live preview URLs, API health checks, and security headers before promoting.

## Stage 5: Production Release Gate (Explicit Authorization Required)
- **NEVER** execute production deployment (`wrangler deploy`, `vercel --prod`, or remote database migrations) unless the user has explicitly authorized it in the current conversation.
- After production deploy, verify live HTTP `200`, security headers, and rollback readiness.

## Automated Staged Runner
```sh
python3 ~/.agents/skills/deploy-pipeline/scripts/run_staged_deploy.py --stage 3
```
Passing `--stage 5 --authorize-production` is required to unlock the production gate.
