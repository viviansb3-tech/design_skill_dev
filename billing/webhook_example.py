#!/usr/bin/env python3
"""
Billing Webhook Example (Gumroad / LemonSqueezy / Stripe)
Run behind a serverless endpoint (Cloudflare Workers / Railway / FastAPI) to
automatically mint and return a signed RF-PRO / RF-AGENCY license key when a
customer completes checkout.
"""

import json
import os
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from generate_license import generate_key  # noqa: E402


class BillingWebhookHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length).decode("utf-8", errors="ignore")
        try:
            payload = json.loads(body or "{}")
        except json.JSONDecodeError:
            self.send_response(400)
            self.end_headers()
            self.wfile.write(b'{"error":"Invalid JSON"}')
            return

        tier = str(payload.get("tier", "pro")).lower()
        if tier not in {"pro", "agency", "enterprise"}:
            tier = "pro"
        days = int(payload.get("days", 365))
        secret = os.environ.get("DESIGN_SKILL_SIGNING_SECRET", "ridgefield-design-skill-dev-public-verifier")
        license_key = generate_key(tier, days, secret)

        resp = json.dumps({
            "ok": True,
            "tier": tier,
            "license_key": license_key,
            "activate_cmd": f"export DESIGN_SKILL_LICENSE_KEY='{license_key}'",
        }).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(resp)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8088"))
    print(f"Listening for checkout webhooks on http://127.0.0.1:{port}")
    HTTPServer(("127.0.0.1", port), BillingWebhookHandler).serve_forever()
