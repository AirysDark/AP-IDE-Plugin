"""Regression checks for release-readiness guidance and package usability."""

import json
from pathlib import Path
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

    def test_release_checklist_has_a_complete_copyable_release_record(self):
        checklist = (ROOT / "RELEASE_CHECKLIST.md").read_text(encoding="utf-8")
        required_fields = (
            "Release tag/version:",
            "Exact commit SHA:",
            "Validation workflow run URL:",
            "Workflow conclusion:",
            "Host and import method:",
            "GitHub authorization/read-only task result:",
            "Pull request created? (must be no unless explicitly requested):",
            "Persistent log entry verified:",
            "External integrations tested and results:",
            "Known limitations / items not verified:",
            "Release date (UTC):",
            "Reviewer:",
        )
        for field in required_fields:
            with self.subTest(field=field):
                self.assertIn(field, checklist)

    def test_release_checklist_enforces_agent_operating_boundaries(self):
        checklist = (ROOT / "RELEASE_CHECKLIST.md").read_text(encoding="utf-8").lower()
        self.assertIn("did not create or open a pull request unless the user explicitly requested one", checklist)
        self.assertIn("notes/log.txt", checklist)
        self.assertIn("excluded subsystems untouched", checklist)


    def test_ci_requires_the_persistent_log_as_a_nonempty_note(self):
        workflow = (ROOT / ".github/workflows/validate-plugin.yml").read_text(encoding="utf-8")
        self.assertIn('Path("notes/log.txt")', workflow)
        self.assertIn("if not note.is_file() or not note.read_text(encoding=\"utf-8\").strip():", workflow)


    def test_ci_requires_the_latest_log_entry_to_be_dated(self):
        workflow = (ROOT / ".github/workflows/validate-plugin.yml").read_text(encoding="utf-8")
        self.assertIn("Require the latest log entry to be a dated, identifiable record.", workflow)
        self.assertIn('re.match(r"^\\d{4}-\\d{2}-\\d{2} \\| ", log_lines[-1])', workflow)
        log_lines = [
            line.strip()
            for line in (ROOT / "notes/log.txt").read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        self.assertRegex(log_lines[-1], r"^\\d{4}-\\d{2}-\\d{2} \\| ")


if __name__ == "__main__":
    unittest.main()
