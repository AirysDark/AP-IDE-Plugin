"""Regression tests for CI workflow reliability and repository isolation."""

from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "validate-plugin.yml"


class WorkflowContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workflow = WORKFLOW.read_text(encoding="utf-8")

    def test_workflow_runs_on_main_pull_requests_and_manual_dispatch(self):
        for trigger in (
            "push:",
            "branches: [main]",
            "pull_request:",
            "workflow_dispatch:",
        ):
            with self.subTest(trigger=trigger):
                self.assertIn(trigger, self.workflow)

    def test_ci_runs_all_unit_tests_and_repository_link_validation(self):
        self.assertIn(
            "python3 -m unittest discover -s tests -p 'test_*.py' -v",
            self.workflow,
        )
        self.assertIn("python3 scripts/validate_markdown_links.py", self.workflow)

    def test_ci_has_bounded_runtime_and_superseded_run_cancellation(self):
        self.assertIn("cancel-in-progress: true", self.workflow)
        self.assertRegex(self.workflow, r"timeout-minutes:\s*10")

    def test_ci_does_not_fetch_or_checkout_the_application_repository(self):
        self.assertNotIn("git clone https://github.com/AirysDark/AP-IDE.git", self.workflow)
        self.assertNotIn("raw.githubusercontent.com/AirysDark/AP-IDE/", self.workflow)
        self.assertIn(
            "Validate package-maintenance scope without accessing the application repository",
            self.workflow,
        )

    def test_manifest_schema_and_local_logo_are_validated(self):
        self.assertIn("Draft202012Validator(schema).iter_errors(manifest)", self.workflow)
        self.assertIn("plugin.json", self.workflow)
        self.assertIn("Logo path escapes the repository", self.workflow)
        self.assertIn("resolved_logo.is_file()", self.workflow)

    def test_skill_metadata_and_notes_inventory_are_guarded(self):
        for contract in (
            "yaml.safe_load(parts[1])",
            "name != path.parent.name",
            "description must be a non-empty string",
            "notes/README.txt does not index",
            "README.md does not list",
            "README.md lists a missing skill path",
            "Pupii direct-address rule is present",
            "Package maintenance notes are clearly separated from AP-IDE project memory",
        ):
            with self.subTest(contract=contract):
                self.assertIn(contract, self.workflow)

    def test_validation_dependencies_are_pinned(self):
        self.assertIn("jsonschema==4.23.0", self.workflow)
        self.assertIn("PyYAML==6.0.2", self.workflow)
        self.assertIn('python-version: "3.12"', self.workflow)
        self.assertNotIn("cache: pip", self.workflow)

    def test_validation_failure_is_not_configured_to_be_ignored(self):
        self.assertNotIn("continue-on-error: true", self.workflow)
        self.assertNotIn("|| true", self.workflow)


if __name__ == "__main__":
    unittest.main()
