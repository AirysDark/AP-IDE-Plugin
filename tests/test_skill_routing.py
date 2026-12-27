"""Regression tests for task-to-skill routing and execution coverage."""

from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


class SkillRoutingTests(unittest.TestCase):
    def test_routing_matrix_primary_and_supporting_skills_exist(self):
        routing = (SKILLS / "repo/SKILL.md").read_text(encoding="utf-8")
        matrix = routing.split("## Capability routing matrix", 1)[1].split(
            "### Routing procedure", 1
        )[0]
        referenced = set(re.findall(r"`([a-z][a-z0-9-]*)`", matrix))
        # Only skill identifiers are expected here; table prose may also contain
        # backticked technical terms, so validate known skill-shaped references.
        known = {
            "github-agent", "memery", "repo", "ap-ide-development",
            "research", "chat", "send", "elevenlabs-voice", "elevenlabs-mcp",
        }
        self.assertTrue(known.issubset(referenced))
        for name in known:
            with self.subTest(skill=name):
                self.assertTrue((SKILLS / name / "SKILL.md").is_file())

    def test_common_task_workflows_define_actionable_steps(self):
        routing = (SKILLS / "repo/SKILL.md").read_text(encoding="utf-8")
        expected = (
            "Bug report or failing test",
            "Feature request",
            "Code review or security review",
            "CI or build failure",
            "Research or architecture question",
            "Manifest, skills, or package validation",
            "Repository boundary and ambiguous requests",
        )
        for heading in expected:
            with self.subTest(heading=heading):
                self.assertIn(f"### {heading}", routing)
        for requirement in (
            "regression test",
            "exact commit",
            "Separate sourced facts",
            "Apply explicit exclusions before selecting a skill",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement.lower(), routing.lower())


if __name__ == "__main__":
    unittest.main()
