#!/usr/bin/env python3
import base64
import os
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / "skills" / "security" / "design-security" / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))
sys.path.insert(0, str(ROOT / "scripts"))

import ed25519_lite  # noqa: E402
import generate_license  # noqa: E402
import license_gate  # noqa: E402


class TestLicensingAndAudits(unittest.TestCase):
    def test_ed25519_sign_and_verify_roundtrip(self):
        seed = os.urandom(32)
        pub = ed25519_lite.public_key_from_seed(seed)
        old_pub = os.environ.get("DESIGN_SKILL_PUBLIC_KEY")
        try:
            os.environ["DESIGN_SKILL_PUBLIC_KEY"] = pub.hex()
            key = generate_license.generate_key("pro", 30, seed=seed)
            valid, tier, _ = license_gate.verify_license_key(key)
            self.assertTrue(valid)
            self.assertEqual(tier, "pro")

            # Tampering with tier must fail verification
            tampered = key.replace("RF-PRO-", "RF-AGENCY-")
            valid_t, _, _ = license_gate.verify_license_key(tampered)
            self.assertFalse(valid_t)
        finally:
            if old_pub is None:
                os.environ.pop("DESIGN_SKILL_PUBLIC_KEY", None)
            else:
                os.environ["DESIGN_SKILL_PUBLIC_KEY"] = old_pub

    def test_expired_key_fails(self):
        seed = os.urandom(32)
        pub = ed25519_lite.public_key_from_seed(seed)
        old_pub = os.environ.get("DESIGN_SKILL_PUBLIC_KEY")
        try:
            os.environ["DESIGN_SKILL_PUBLIC_KEY"] = pub.hex()
            key = generate_license.generate_key("agency", -1, seed=seed)
            valid, tier, _ = license_gate.verify_license_key(key)
            self.assertFalse(valid)
            self.assertEqual(tier, "community")
        finally:
            if old_pub is None:
                os.environ.pop("DESIGN_SKILL_PUBLIC_KEY", None)
            else:
                os.environ["DESIGN_SKILL_PUBLIC_KEY"] = old_pub

    def test_docs_storefront_no_404_gumroad(self):
        html_text = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("viviansb3.gumroad.com", html_text)
        self.assertIn("paypal.com", html_text)
        self.assertIn("github.com/viviansb3-tech/design_skill_dev/blob/main/PRICING.md", license_gate.DEFAULT_CHECKOUT_URL)


if __name__ == "__main__":
    unittest.main()
