#!/usr/bin/env python3
"""
Owner License Key Generator for design_skill_dev
Issues HMAC-SHA256 signed Pro, Agency, or Enterprise license keys for paying customers.
"""

import argparse
import hashlib
import hmac
import os
from datetime import datetime, timedelta, timezone

PUBLIC_VERIFICATION_TAG = "design_skill_dev_v1"


def generate_key(tier: str, days: int, secret: str) -> str:
    tier_up = tier.strip().upper()
    if tier_up not in {"PRO", "AGENCY", "ENTERPRISE"}:
        raise ValueError("Tier must be pro, agency, or enterprise")
    expiry = (datetime.now(timezone.utc) + timedelta(days=days)).strftime("%Y%m%d")
    payload = f"{PUBLIC_VERIFICATION_TAG}:{tier_up}:{expiry}".encode("utf-8")
    sig = hmac.new(secret.encode("utf-8"), payload, hashlib.sha256).hexdigest()[:12].upper()
    return f"RF-{tier_up}-{expiry}-{sig}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a commercial license key for design_skill_dev.")
    parser.add_argument("--tier", required=True, choices=["pro", "agency", "enterprise"], help="License tier")
    parser.add_argument("--days", type=int, default=365, help="Validity duration in days (default: 365)")
    args = parser.parse_args()

    secret = os.environ.get("DESIGN_SKILL_SIGNING_SECRET", "ridgefield-design-skill-dev-public-verifier")
    key = generate_key(args.tier, args.days, secret)
    print(key)


if __name__ == "__main__":
    main()
