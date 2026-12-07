#!/usr/bin/env python3
"""
Commercial License Gate for design_skill_dev
Enables Open-Core monetization:
- Community (Free): Design consistency, Apple UI/UX audit, and local security checks.
- Pro / Agency / Enterprise: Client HTML Audit Certificates (--client-report),
  CI/CD Gate enforcement (--ci-gate), and commercial multi-client licensing.
"""

import hashlib
import hmac
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_CHECKOUT_URL = "https://viviansb3.gumroad.com/l/design-skill-pro"
PUBLIC_VERIFICATION_TAG = "design_skill_dev_v1"
OWNER_GITHUB_USER = "viviansb3-tech"


def _get_signing_secret() -> str:
    return os.environ.get("DESIGN_SKILL_SIGNING_SECRET", "ridgefield-design-skill-dev-public-verifier")


def verify_license_key(key: str) -> tuple[bool, str, str]:
    """
    Validate an HMAC-signed license key of the form:
    RF-<TIER>-<YYYYMMDD>-<12HEX>
    Returns (valid, tier, reason).
    """
    raw = (key or "").strip().upper()
    parts = raw.split("-")
    if len(parts) != 4 or parts[0] != "RF":
        return False, "community", "Invalid key format (expected RF-TIER-YYYYMMDD-SIGNATURE)"

    _, tier, expiry_str, sig = parts
    if tier not in {"PRO", "AGENCY", "ENTERPRISE"}:
        return False, "community", f"Unknown tier: {tier}"

    try:
        expiry_dt = datetime.strptime(expiry_str, "%Y%m%d").replace(tzinfo=timezone.utc)
    except ValueError:
        return False, "community", "Invalid expiry date in license key"

    if expiry_dt < datetime.now(timezone.utc):
        return False, "community", f"License expired on {expiry_str}"

    payload = f"{PUBLIC_VERIFICATION_TAG}:{tier}:{expiry_str}".encode("utf-8")
    expected_sig = hmac.new(_get_signing_secret().encode("utf-8"), payload, hashlib.sha256).hexdigest()[:12].upper()
    if not hmac.compare_digest(sig, expected_sig):
        return False, "community", "License signature verification failed"

    return True, tier.lower(), f"Active {tier} license (valid through {expiry_str})"


def is_owner_environment() -> bool:
    if os.environ.get("DESIGN_SKILL_OWNER") == "1":
        return True
    try:
        proc = subprocess.run(["git", "config", "--get", "remote.origin.url"], capture_output=True, text=True, timeout=2)
        if OWNER_GITHUB_USER in (proc.stdout or ""):
            return True
    except Exception:
        pass
    return False


def get_active_license() -> dict:
    """Resolve current license tier from env var, ~/.design_skill_license, or owner repo."""
    key = os.environ.get("DESIGN_SKILL_LICENSE_KEY", "").strip()
    if not key:
        lic_file = Path.home() / ".design_skill_license"
        if lic_file.exists():
            key = lic_file.read_text(encoding="utf-8").strip()

    if key:
        valid, tier, msg = verify_license_key(key)
        if valid:
            return {"licensed": True, "tier": tier, "message": msg, "checkout_url": DEFAULT_CHECKOUT_URL}
        return {"licensed": False, "tier": "community", "message": msg, "checkout_url": DEFAULT_CHECKOUT_URL}

    if is_owner_environment():
        return {
            "licensed": True,
            "tier": "owner-enterprise",
            "message": "Owner workspace detected (all Pro & Agency features unlocked).",
            "checkout_url": DEFAULT_CHECKOUT_URL,
        }

    return {
        "licensed": False,
        "tier": "community",
        "message": "Community Free tier. Upgrade for Pro client reports & CI/CD gates.",
        "checkout_url": os.environ.get("DESIGN_SKILL_CHECKOUT_URL", DEFAULT_CHECKOUT_URL),
    }


def require_pro_license(feature_name: str) -> tuple[bool, dict]:
    info = get_active_license()
    if info["licensed"]:
        return True, info
    print(f"\n[PRO FEATURE] '{feature_name}' requires a Pro or Agency license.")
    print(f"  Current tier : {info['tier']}")
    print(f"  Get a license: {info['checkout_url']}")
    print("  Activate     : export DESIGN_SKILL_LICENSE_KEY='RF-PRO-YYYYMMDD-XXXXXXXXXXXX'\n")
    return False, info
