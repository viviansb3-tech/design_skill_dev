#!/usr/bin/env python3
"""
Owner License Key Generator for design_skill_dev
Signs tamper-proof RF-<TIER>-<YYYYMMDD>-<BASE32_SIG> keys using your private Ed25519 key
from DESIGN_SKILL_PRIVATE_KEY or ~/.design_skill_private_key.
"""

import argparse
import base64
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills" / "security" / "design-security" / "scripts"))
import ed25519_lite  # noqa: E402


def load_private_seed() -> bytes:
    env_hex = os.environ.get("DESIGN_SKILL_PRIVATE_KEY", "").strip()
    if env_hex:
        return bytes.fromhex(env_hex)
    key_file = Path.home() / ".design_skill_private_key"
    if key_file.exists():
        return bytes.fromhex(key_file.read_text(encoding="utf-8").strip())
    raise FileNotFoundError("Private key not found in DESIGN_SKILL_PRIVATE_KEY or ~/.design_skill_private_key")


def generate_key(tier: str, days: int, seed: bytes | None = None) -> str:
    tier_up = tier.strip().upper()
    if tier_up not in {"PRO", "AGENCY", "ENTERPRISE"}:
        raise ValueError("Tier must be pro, agency, or enterprise")
    seed_bytes = seed or load_private_seed()
    expiry = (datetime.now(timezone.utc) + timedelta(days=days)).strftime("%Y%m%d")
    payload = f"design_skill_dev_v1:{tier_up}:{expiry}".encode("utf-8")
    sig = ed25519_lite.sign(payload, seed_bytes)
    sig_b32 = base64.b32encode(sig).decode("ascii").rstrip("=")
    return f"RF-{tier_up}-{expiry}-{sig_b32}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate an Ed25519-signed commercial license key.")
    parser.add_argument("--tier", required=True, choices=["pro", "agency", "enterprise"], help="License tier")
    parser.add_argument("--days", type=int, default=365, help="Validity duration in days (default: 365)")
    args = parser.parse_args()
    print(generate_key(args.tier, args.days))


if __name__ == "__main__":
    main()
