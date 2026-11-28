import base64
import hashlib
import json
import unittest
from pathlib import Path
from key_registry import ACTIVE, REVOKED, SCHEMA, fingerprint_b64, verify_registry

REPO_DIR = Path(__file__).resolve().parent


class KeyRegistryTests(unittest.TestCase):
    def test_registry_signature_and_schema(self):
        reg_path = REPO_DIR / "public-project-keys.json"
        with reg_path.open(encoding="utf-8") as f:
            data = json.load(f)
        self.assertEqual(data.get("schema"), SCHEMA)
        self.assertEqual(
            data.get("root_public_key"),
            "zkNqBEFDIvOx8iHRa8KxvzZnT7gNfHoiKeO7Rh3BS8s=",
        )
        self.assertIn("signature", data)
        # Will raise if signature or schema is invalid
        verify_registry(data)

    def test_project_fingerprints_and_rotation_status(self):
        reg_path = REPO_DIR / "public-project-keys.json"
        with reg_path.open(encoding="utf-8") as f:
            data = json.load(f)
        projects = data.get("projects", {})
        self.assertEqual(len(projects), 37)

        for idx in range(1, 20):
            pid = f"project-{idx:03d}"
            self.assertEqual(projects[pid]["status"], REVOKED, pid)
            self.assertIn("revoked_at", projects[pid], pid)

        for idx in range(20, 38):
            pid = f"project-{idx:03d}"
            self.assertEqual(projects[pid]["status"], ACTIVE, pid)

        # Spot check rotated active critical projects
        self.assertEqual(
            fingerprint_b64(projects["project-025"]["public_key"]),
            "b8c579e4bf78903135d1ce1e1907882c120e8563d36a7803761bbcdfcacab7f0",
        )
        self.assertEqual(
            fingerprint_b64(projects["project-027"]["public_key"]),
            "2f7cb03afa66df53afd574d2aa4ea1f298f5e8d715f4e850c1eabec4f6ce208f",
        )
        self.assertEqual(
            fingerprint_b64(projects["project-031"]["public_key"]),
            "d7b8a1b22b12140ba4b1307886027dab458c43f55c5bf92b920e69a70f681fc9",
        )
        self.assertEqual(
            fingerprint_b64(projects["project-032"]["public_key"]),
            "73e867114925187ecece3db6f7929e7c9a144c303fe9c3c1084be650a3ab5a21",
        )
        self.assertEqual(
            fingerprint_b64(projects["project-033"]["public_key"]),
            "627fa114c383361466331c6758881c0070ca64d3ee8837b923850d2b5f098a4f",
        )
        self.assertEqual(
            fingerprint_b64(projects["project-037"]["public_key"]),
            "9ccc7f1f0d3c56fc737e1b87032fcf1151188229353cf88fff9b880ba532c85e",
        )

    def test_pi5_vpn_release_key_2026_11_28_fingerprint(self):
        key_path = REPO_DIR / "release-signing" / "safestack-pi5-vpn-2026-11-28.pub"
        fields = key_path.read_text(encoding="utf-8").split()
        self.assertGreaterEqual(len(fields), 2)
        self.assertEqual(fields[0], "ssh-ed25519")
        key_blob = base64.b64decode(fields[1], validate=True)
        fingerprint = base64.b64encode(hashlib.sha256(key_blob).digest()).decode("ascii").rstrip("=")
        self.assertEqual(fingerprint, "JDrvyyMGzADQo31/4qZvi05/hMmaogS1UziAiKyL/Z0")

    def test_pi5_vpn_release_key_fingerprint(self):
        key_path = REPO_DIR / "release-signing" / "safestack-pi5-vpn-2026-10-14.pub"
        fields = key_path.read_text(encoding="utf-8").split()
        self.assertGreaterEqual(len(fields), 2)
        self.assertEqual(fields[0], "ssh-ed25519")
        key_blob = base64.b64decode(fields[1], validate=True)
        fingerprint = base64.b64encode(hashlib.sha256(key_blob).digest()).decode("ascii").rstrip("=")
        self.assertEqual(fingerprint, "4M3iJl8DNaGgqnDrKPaElv1/Fmsx1G2JRLEaaWgWkHg")

    def test_pi5_vpn_freedom_release_key_fingerprint(self):
        key_path = REPO_DIR / "release-signing" / "safestack-pi5-freedom-2026-11-19.pub"
        fields = key_path.read_text(encoding="utf-8").split()
        self.assertGreaterEqual(len(fields), 2)
        self.assertEqual(fields[0], "ssh-ed25519")
        key_blob = base64.b64decode(fields[1], validate=True)
        fingerprint = base64.b64encode(hashlib.sha256(key_blob).digest()).decode("ascii").rstrip("=")
        self.assertEqual(fingerprint, "8iWFNuowL9M6KkjPu88d8FByrtHdrIpLmwG7dInV2AY")


if __name__ == "__main__":
    unittest.main()
