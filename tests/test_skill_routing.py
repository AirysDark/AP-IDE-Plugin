"""Regression tests for single-target task routing and skill coverage."""

from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


class SkillRoutingTests(unittest.TestCase):
    def test_routing_names_all_available_supporting_skills(self):
        routing = (SKILLS / "repo/SKILL.md").read_text(encoding="utf-8")
        section = routing.split("## Skill selection", 1)[1].split(
            "## Evidence standard", 1
        )[0]
        referenced = set(re.findall(r"`([a-z][a-z0-9-]*)`", section))
        known = {
            "github-agent", "memery", "repo", "ap-ide-development",
            "research", "chat", "send", "elevenlabs-voice", "elevenlabs-mcp",
        }
        self.assertTrue(known.issubset(referenced))
        for name in known:
            with self.subTest(skill=name):
                self.assertTrue((SKILLS / name / "SKILL.md").is_file())

    def test_all_ordinary_development_routes_to_ap_ide_only(self):
        routing = (SKILLS / "repo/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("The only normal software-development target is **AirysDark/AP-IDE**", routing)
        self.assertIn("“continue development”", routing)
        self.assertIn("Do not choose a different development target", routing)
        self.assertNotIn("AP-IDE-Plugin", routing)

    def test_routing_preserves_scope_and_evidence_safeguards(self):
        routing = (SKILLS / "repo/SKILL.md").read_text(encoding="utf-8")
        for requirement in (
            "Respect explicit exclusions",
            "Fetch changed files back",
            "Check CI for the exact resulting commit",
            "Never create a pull request unless the user explicitly asks",
            "Do not claim a build, test, upload, or device check succeeded",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement.lower(), routing.lower())


if __name__ == "__main__":
    unittest.main()
