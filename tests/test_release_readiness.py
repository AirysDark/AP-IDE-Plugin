"""Regression checks for release-readiness guidance and package usability."""

import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ReleaseReadinessTests(unittest.TestCase):
    def test_manifest_has_release_identity_and_repository_metadata(self):
        manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
        self.assertRegex(manifest["version"], r"^\d+\.\d+\.\d+$")
        self.assertEqual(manifest["repository"], "https://github.com/AirysDark/AP-IDE-Plugin")
        self.assertTrue(manifest["name"])
        self.assertTrue(manifest["license"])

    def test_release_checklist_is_linked_from_readme(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("[release-readiness checklist](RELEASE_CHECKLIST.md)", readme)
        self.assertTrue((ROOT / "RELEASE_CHECKLIST.md").is_file())

    def test_checklist_separates_ci_from_host_and_integration_verification(self):
        checklist = (ROOT / "RELEASE_CHECKLIST.md").read_text(encoding="utf-8")
        for required in (
            "Package integrity",
            "Automated validation",
            "Host and integration checks",
            "Release record",
            "not verified",
            "exact commit",
            "GitHub authorization",
            "device installation",
        ):
            with self.subTest(required=required):
                self.assertIn(required.lower(), checklist.lower())

    def test_readme_does_not_claim_host_import_is_verified(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8").lower()
        self.assertIn("host import and connected-agent end-to-end operation remain unverified", readme)


if __name__ == "__main__":
    unittest.main()
