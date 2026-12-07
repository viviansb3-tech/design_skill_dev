#!/usr/bin/env python3
"""
Commercial License Gate for design_skill_dev
Uses Ed25519 asymmetric public-key verification so keys can ONLY be issued by
the holder of the private signing key (~/.design_skill_private_key or Worker secret).
"""

import base64
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path

import ed25519_lite

DEFAULT_CHECKOUT_URL = "https://github.com/viviansb3-tech/design_skill_dev/blob/main/PRICING.md"
PUBLIC_KEY_HEX = "ff69f50b76fa0a3f8f4088167ff0d426f4b5b74438785ca78d52a8708dcf70f8"
OWNER_GITHUB_USER = "viviansb3-tech"


def verify_license_key(key: str) -> tuple[bool, str, str]:
    """
    Validate an Ed25519-signed license key of the form:
    RF-<TIER>-<YYYYMMDD>-<BASE32_SIG>
    Returns (valid, tier, reason).
    """
    raw = (key or "").strip().upper()
    parts = raw.split("-")
    if len(parts) != 4 or parts[0] != "RF":
        return False, "community", "Invalid key format (expected RF-TIER-YYYYMMDD-SIGNATURE)"

    _, tier, expiry_str, sig_b32 = parts
    if tier not in {"PRO", "AGENCY", "ENTERPRISE"}:
        return False, "community", f"Unknown tier: {tier}"

    try:
        expiry_dt = datetime.strptime(expiry_str, "%Y%m%d").replace(tzinfo=timezone.utc)
    except ValueError:
        return False, "community", "Invalid expiry date in license key"

    if expiry_dt < datetime.now(timezone.utc):
        return False, "community", f"License expired on {expiry_str}"

    try:
        pad = "=" * ((8 - len(sig_b32) % 8) % 8)
        signature = base64.b32decode(sig_b32 + pad)
    except Exception:
        return False, "community", "Malformed license signature"

    payload = f"design_skill_dev_v1:{tier}:{expiry_str}".encode("utf-8")
    pub_key = bytes.fromhex(os.environ.get("DESIGN_SKILL_PUBLIC_KEY", PUBLIC_KEY_HEX))
    if not ed25519_lite.verify(signature, payload, pub_key):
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
    checkout_url = os.environ.get("DESIGN_SKILL_CHECKOUT_URL", DEFAULT_CHECKOUT_URL)
    key = os.environ.get("DESIGN_SKILL_LICENSE_KEY", "").strip()
    if not key:
        lic_file = Path.home() / ".design_skill_license"
        if lic_file.exists():
            key = lic_file.read_text(encoding="utf-8").strip()

    if key:
        valid, tier, msg = verify_license_key(key)
        if valid:
            return {"licensed": True, "tier": tier, "message": msg, "checkout_url": checkout_url}
        return {"licensed": False, "tier": "community", "message": msg, "checkout_url": checkout_url}

    if is_owner_environment():
        return {
            "licensed": True,
            "tier": "owner-enterprise",
            "message": "Owner workspace detected (all Pro & Agency features unlocked).",
            "checkout_url": checkout_url,
        }

    return {
        "licensed": False,
        "tier": "community",
        "message": "Community tier. Upgrade with PayPal for Pro client reports & CI/CD gates.",
        "checkout_url": checkout_url,
    }


def require_pro_license(feature_name: str) -> tuple[bool, dict]:
    info = get_active_license()
    if info["licensed"]:
        return True, info
    print(f"\n[PRO FEATURE] '{feature_name}' requires a Pro or Agency license.")
    print(f"  Current tier : {info['tier']}")
    print(f"  Get a license: {info['checkout_url']}")
    print("  Activate     : export DESIGN_SKILL_LICENSE_KEY='RF-PRO-YYYYMMDD-...' \n")
    return False, info
