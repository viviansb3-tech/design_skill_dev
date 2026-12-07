# Getting Paid with PayPal (`design_skill_dev`)

Every paid feature in `design_skill_dev` is protected by an **Ed25519 public key** inside `license_gate.py`. Only **your private signing key** (`~/.design_skill_private_key`, kept strictly off GitHub) can create valid `RF-PRO-...` and `RF-AGENCY-...` keys.

## Step 1: Connect Your PayPal Checkout Link (2 minutes)
1. Open your PayPal account -> **Pay & Get Paid** -> **PayPal.Me** or **Payment Links & Buttons**.
2. Create links for:
   - **Pro Builder** (`$29/mo` or `$149/yr`)
   - **Agency / Studio** (`$99/mo` or `$499/yr`)
3. Paste your PayPal link into `docs/index.html` (`PAYPAL_CHECKOUT_URL`) and `DEFAULT_CHECKOUT_URL` in `license_gate.py` (or enable GitHub Pages on `/docs` so `https://viviansb3-tech.github.io/design_skill_dev/` is your live storefront).

## Step 2: Issue a Signed License Key to a Buyer
Whenever a buyer pays via PayPal, generate their tamper-proof key locally in 1 second:
```sh
python3 scripts/generate_license.py --tier pro --days 365
# Output: RF-PRO-20271207-...
```
Or deploy `billing/worker.js` to Cloudflare Workers with your private seed stored as a Worker Secret (`wrangler secret put DESIGN_SKILL_PRIVATE_KEY`) to handle PayPal webhooks (`PAYMENT.CAPTURE.COMPLETED`) automatically.
