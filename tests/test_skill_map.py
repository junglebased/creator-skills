"""python3 -m unittest discover -s tests"""
import copy
import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import skill_map  # noqa: E402

DATA = json.loads((ROOT / "docs/skill-map.json").read_text(encoding="utf-8"))


class SkillMap(unittest.TestCase):
    def broken(self, change):
        d = copy.deepcopy(DATA)
        change(d)
        return " | ".join(skill_map.problems(d))

    def test_the_real_map_is_clean(self):
        self.assertEqual(skill_map.problems(DATA), [])

    def test_private_node_is_refused(self):
        self.assertIn("only public", self.broken(lambda d: d["nodes"][0].update(visibility="private")))

    def test_usage_numbers_are_refused(self):
        self.assertIn("not allowed", self.broken(lambda d: d["nodes"][0].update(uses=42)))

    def test_unknown_skill_is_refused(self):
        self.assertIn("missing", self.broken(lambda d: d["nodes"][0].update(id="nope")))

    def test_forgotten_skill_is_reported(self):
        self.assertIn("not on the map", self.broken(lambda d: d["nodes"].pop()))

    def test_invented_link_is_refused(self):
        fake = {"from": "dl", "to": "transcribe", "kind": "uses", "carries": "x", "carries_tr": "x"}
        self.assertIn("neither skill mentions", self.broken(lambda d: d["edges"].append(fake)))

    def test_readme_is_current(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(skill_map.render(text, DATA), text)


if __name__ == "__main__":
    unittest.main()
