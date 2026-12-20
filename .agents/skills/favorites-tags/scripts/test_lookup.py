"""Run with python3 .agents/skills/favorites-tags/scripts/test_lookup.py."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

LOOKUP = Path(__file__).resolve().with_name("lookup.py")


class LookupTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "content").mkdir()
        (self.root / "graph").mkdir()
        (self.root / "graph/entities.json").write_text(json.dumps({
            "entities": [{"name": "Leslie Lamport"}]
        }))
        self.add("Engineering", [
            ("Why We Need Software Specifications", ["Leslie Lamport"]),
            ("Leslie Lamport on clocks", ["Leslie Lamport", "Paper"]),
            ("Jeff Dean", ["Forward Deployed Engineering"]),
            ("Language design", ["C++", "C"]),
            ("A talk", ["Birgitta Böckeler"]),
        ])
        self.add("History", [
            ("Leslie Lamport on Paxos", ["Podcast"]),
            ("Other interview", ["Podcast"]),
        ])

    def add(self, category, rows):
        items = [{"name": title, "keywords": [category, *tags]} for title, tags in rows]
        (self.root / "content" / f"{category}.jsonld").write_text(
            json.dumps({"itemListElement": items}))

    def lookup(self, *args, status=0):
        result = subprocess.run([sys.executable, str(LOOKUP), *args], cwd=self.root,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, status, result.stderr)
        return result.stdout

    def test_title_candidates_stay_separate_even_when_tag_exists(self):
        out = self.lookup("Leslie Lamport")
        self.assertIn("exact records: 2", out)
        self.assertIn("Graph name: Leslie Lamport", out)
        tagged, candidates = out.split("Title matches only")
        self.assertIn("Specifications", tagged)
        self.assertIn("on Paxos", candidates)
        self.assertNotIn("on clocks", candidates)
        self.assertNotIn("on Paxos", self.lookup("Lamport", "--limit", "0"))

    def test_filter_is_intersection_without_title_hits(self):
        out = self.lookup("--filter", "Leslie Lamport", "Paper")
        self.assertIn("https://feneky.com/links/tags/leslie-lamport/paper", out)
        self.assertIn("local records: 1", out)
        self.assertIn("on clocks", out)
        self.assertNotIn("Specifications", out)
        self.assertIn("local records: 0", self.lookup("--filter", "Leslie Lamport", "Podcast"))

    def test_route_and_lookup_normalization_are_different(self):
        self.assertIn("/tags/birgitta-b-ckeler", self.lookup("--filter", "Birgitta Böckeler"))
        self.assertIn("collision", self.lookup("--filter", "C++"))
        self.lookup("--filter", "+++", status=2)
        self.lookup("--filter", "--all", status=2)

    def test_precedent_is_only_a_search_hint(self):
        out = self.lookup("FDE")
        self.assertIn("Prior review: Forward Deployed Engineering", out)
        self.assertNotIn("Title matches only", out)
        self.assertIn("local records: 0", self.lookup("--filter", "FDE"))
        self.assertIn("2\tLeslie Lamport", self.lookup("--all"))


if __name__ == "__main__":
    unittest.main()
