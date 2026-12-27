"""Regression checks for Pupii's agent-side scope and delivery contract."""

from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class AgentBoundaryTests(unittest.TestCase):
    def test_github_agent_skill_protects_repository_and_subsystem_boundaries(self):
        skill = (ROOT / "skills/github-agent/SKILL.md").read_text(encoding="utf-8")

        self.assertIn("During plugin-only tasks, do not read, search, fetch, test, or modify that repository.", skill)
        self.assertIn("do not change `mcp/`, voice integration, photos, videos", skill)
        self.assertIn("preserve it byte-for-byte", skill)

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
