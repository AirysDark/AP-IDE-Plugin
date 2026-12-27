import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.validate_markdown_links import validate_markdown_links


class ValidateMarkdownLinksTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "docs").mkdir()
        (self.root / "docs" / "page.md").write_text("# Page\n", encoding="utf-8")
        (self.root / "image.png").write_bytes(b"fixture")
        (self.root / "docs" / "page(one).md").write_text("# Parentheses\n", encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_valid_relative_file_and_anchor(self):
        (self.root / "README.md").write_text(
            "[page](docs/page.md#intro) ![image](image.png)\n", encoding="utf-8"
        )
        self.assertEqual(validate_markdown_links(self.root), [])

    def test_local_target_with_parentheses(self):
        (self.root / "README.md").write_text("[page](docs/page(one).md)\n", encoding="utf-8")
        self.assertEqual(validate_markdown_links(self.root), [])

    def test_links_inside_code_examples_are_ignored(self):
        (self.root / "README.md").write_text(
            "```markdown\\n[missing](not-real.md)\\n```\\n"
            "Inline example: `[also missing](not-real.md)`\\n",
            encoding="utf-8",
        )
        self.assertEqual(validate_markdown_links(self.root), [])

    def test_missing_target_is_reported(self):
    def test_links_inside_code_examples_are_ignored(self):\n        (self.root / "README.md").write_text(\n            "```markdown\\n[missing](not-real.md)\\n```\\n"\n            "Inline example: `[also missing](not-real.md)`\\n",\n            encoding="utf-8",\n        )\n        self.assertEqual(validate_markdown_links(self.root), [])\n\n    def test_missing_target_is_reported(self):
        (self.root / "README.md").write_text("[missing](absent.md)\n", encoding="utf-8")
        errors = validate_markdown_links(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("missing target: absent.md", errors[0])

    def test_parent_traversal_outside_root_is_rejected(self):
        (self.root / "README.md").write_text("[escape](../outside.md)\n", encoding="utf-8")
        errors = validate_markdown_links(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("outside repository", errors[0])

    def test_external_urls_and_in_page_anchors_are_ignored(self):
        (self.root / "README.md").write_text(
            "[web](https://example.com) [mail](mailto:a@example.com) "
            "[anchor](#section) ![data](data:image/png;base64,abc)\n",
            encoding="utf-8",
        )
        self.assertEqual(validate_markdown_links(self.root), [])

    def test_query_string_is_ignored_for_local_file(self):
        (self.root / "README.md").write_text("[page](docs/page.md?view=1)\n", encoding="utf-8")
        self.assertEqual(validate_markdown_links(self.root), [])


if __name__ == "__main__":
    unittest.main()
