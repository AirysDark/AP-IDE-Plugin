"""Regression checks for Pupii's agent-side scope and delivery contract."""

from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class AgentBoundaryTests(unittest.TestCase):
    def test_github_agent_skill_protects_repository_and_subsystem_boundaries(self):
        skill = (ROOT / "skills/github-agent/SKILL.md").read_text(encoding="utf-8")

        self.assertIn("`AirysDark/AP-IDE` is the sole normal software-development target.", skill)
        self.assertIn("“Continue development”, APK/build fixes, features, bug fixes, tests, and reviews all mean work on AP-IDE.", skill)
        self.assertIn("preserve excluded folders/integrations byte-for-byte", skill)

    def test_routing_skill_has_one_development_target(self):
        skill = (ROOT / "skills/repo/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("The only normal software-development target is **AirysDark/AP-IDE**", skill)
        self.assertIn("Do not choose a different development target", skill)
        self.assertNotIn("AP-IDE-Plugin", skill)

    def test_agent_execution_loop_requires_evidence_and_verification(self):
        skill = (ROOT / "skills/github-agent/SKILL.md").read_text(encoding="utf-8")

        for requirement in (
            "Scope gate",
            "Baseline evidence",
            "Implement coherently",
            "Test the change",
            "Review the diff",
            "Check CI evidence",
            "Close the task",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, skill)

    def test_pull_requests_are_forbidden_unless_user_explicitly_requests_them(self):
        skill = (ROOT / "skills/github-agent/SKILL.md").read_text(encoding="utf-8")

        self.assertIn("Do not create, open, submit, or propose a pull request as an automatic part of any task.", skill)
        self.assertIn("unless the user explicitly asks for a pull request", skill)
        self.assertIn("stop before creating a PR", skill)

    def test_memery_requires_append_only_log_entries_after_meaningful_work(self):
        skill = (ROOT / "skills/memery/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("AirysDark/AP-IDE-Plugin/notes/README.txt", skill)
        self.assertIn("AirysDark/AP-IDE-Plugin/notes/log.txt", skill)
        self.assertIn("After every meaningful development, research, debugging, review, planning, or repository task", skill)
        self.assertIn("The application development target remains **`AirysDark/AP-IDE`**", skill)
        self.assertIn("Storing memory in `AirysDark/AP-IDE-Plugin/notes/` does not make AP-IDE-Plugin the application development target.", skill)
        self.assertNotIn("AirysDark/AP-IDE/Notes/README.txt", skill)

    def test_four_parts_have_distinct_acceptance_focuses(self):
        skill = (ROOT / "skills/github-agent/SKILL.md").read_text(encoding="utf-8")

        for part in (
            "Part 1 — Usable agent foundation",
            "Part 2 — Agent capability coverage",
            "Part 3 — Reliability and regression protection",
            "Part 4 — Release and usability",
        ):
            with self.subTest(part=part):
                self.assertIn(part, skill)

        self.assertIn("Do not mark a part complete just because its documentation exists", skill)


if __name__ == "__main__":
    unittest.main()
