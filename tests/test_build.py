import copy
import sys
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))
from build import find_problems, render  # noqa: E402

CONTENT = tomllib.loads((ROOT / "content.toml").read_text(encoding="utf-8"))


class BuildTests(unittest.TestCase):
    def test_content_is_complete(self):
        self.assertEqual(find_problems(CONTENT), [])

    def test_missing_field_is_reported(self):
        broken = copy.deepcopy(CONTENT)
        del broken["jobs"][1]["dates"]
        self.assertEqual(find_problems(broken), ["[jobs] entry 2 has no 'dates'"])

    def test_missing_section_is_reported(self):
        broken = copy.deepcopy(CONTENT)
        del broken["skills"]
        self.assertEqual(find_problems(broken), ["[skills] is missing"])

    def test_html_in_content_is_escaped(self):
        changed = copy.deepcopy(CONTENT)
        changed["person"]["name"] = "<script>x</script>"
        self.assertNotIn("<script>x", render(changed))


if __name__ == "__main__":
    unittest.main()
