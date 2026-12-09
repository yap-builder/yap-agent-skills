import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import review  # noqa: E402

with open(os.path.join(HERE, "..", "example", "week.json"), encoding="utf-8") as f:
    WEEK = json.load(f)


class ReviewTests(unittest.TestCase):
    def test_example_valid(self):
        self.assertEqual(review.validate(WEEK), [])

    def test_scores(self):
        s = review.score(WEEK["items"])
        self.assertEqual(s["Digest Bot"], {"sent": 5, "acted": 0, "shipped": 0})
        self.assertEqual(s["Alert Bot"], {"sent": 11, "acted": 2, "shipped": 0})
        self.assertEqual(s["Draft Bot"], {"sent": 3, "acted": 2, "shipped": 2})

    def test_rules(self):
        self.assertEqual(review.suggest("a", {"sent": 5, "acted": 0, "shipped": 0})[0], "cut or pause")
        self.assertEqual(review.suggest("a", {"sent": 11, "acted": 2, "shipped": 0})[0], "slow down")
        self.assertEqual(review.suggest("a", {"sent": 12, "acted": 4, "shipped": 0})[0], "trim volume")
        self.assertEqual(review.suggest("a", {"sent": 4, "acted": 2, "shipped": 1})[0], "keep")
        self.assertEqual(review.suggest("a", {"sent": 2, "acted": 0, "shipped": 0})[0], "slow down")
        self.assertEqual(review.suggest("a", {"sent": 5, "acted": 0, "shipped": 0}, {"a"})[0], "keep")

    def test_report_sections(self):
        r = review.report(WEEK)
        for h in ("## Shipped this week", "## Acted on", "## Skipped", "## Suggested cuts", "## Scores"):
            self.assertIn(h, r)
        self.assertIn("- Digest Bot: cut or pause (5 sent, 0 acted)", r)
        self.assertIn("- Alert Bot: slow down (2 of 11 acted (18%))", r)
        self.assertNotIn("- Research Bot:", r.split("## Suggested cuts")[1])
        self.assertIn("| Draft Bot | 3/2/2 |", r)

    def test_bad_items(self):
        bad = {"items": [{"bot": "x", "date": "d", "kind": "tweet", "title": "t", "outcome": "liked"}, {"bot": "y"}]}
        errs = review.validate(bad)
        self.assertTrue(any("outcome" in e for e in errs))
        self.assertTrue(any("kind" in e for e in errs))
        self.assertTrue(any("missing date" in e for e in errs))

    def test_example_counts_week(self):
        with open(os.path.join(HERE, "..", "example", "counts-week.json"), encoding="utf-8") as f:
            counts = json.load(f)
        self.assertEqual(review.validate(counts), [])
        r = review.report(counts)
        self.assertIn("- Digest Bot: cut or pause (14 sent, 0 acted)", r)
        self.assertIn("- Planner Bot: trim volume (12 sent, 5 acted (42%))", r)
        cuts = r.split("## Suggested cuts")[1].split("## Scores")[0]
        for keep in ("Research Bot", "Draft Bot", "Alert Bot"):
            self.assertNotIn(keep, cuts)
        self.assertIn("| Alert Bot | 18/30/30 |", r)
        self.assertIn("- Draft Bot: 8 shipped", r)

    def test_bad_counts(self):
        errs = review.validate({"counts": [{"bot": "x", "sent": -1, "acted": "2", "shipped": 0}]})
        self.assertEqual(len(errs), 2)
        self.assertEqual(review.validate({}), ["no items and no counts"])


    def test_malformed_structure(self):
        # Malformed weeks: these used to traceback or score wrong
        for bad, needle in (
            ({"items": None}, "items must be a list"),
            ({"counts": None}, "counts must be a list"),
            ({"items": {"a": 1}}, "items must be a list"),
            ({"counts": {"a": 1}}, "counts must be a list"),
            ({"items": ["x"]}, "item 0: must be an object"),
            ({"counts": ["x"]}, "counts 0: must be an object"),
            ({"on_request": "Research Bot", "counts": [{"bot": "Research Bot", "sent": 1, "acted": 0, "shipped": 0}]},
             "on_request must be a list"),
            ({"counts": [{"bot": "x", "sent": True, "acted": 0, "shipped": 0}]}, "sent must be a whole number"),
            ({"counts": [{"bot": "x", "sent": 5, "acted": 1, "shipped": 3}]}, "shipped cannot be more than acted"),
            ({"counts": [{"bot": "x", "sent": 1, "acted": 0, "shipped": 0, "note": 3}]}, "note must be text"),
        ):
            errs = review.validate(bad)
            self.assertTrue(any(needle in e for e in errs), (bad, errs))

    def test_main_no_traceback(self):
        import tempfile
        for bad in ('{"items": null}', '{"counts": [1]}', '{"items": [{"bot": 1}]}'):
            with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
                f.write(bad)
            try:
                self.assertEqual(review.main(["review.py", f.name]), 1)
            finally:
                os.unlink(f.name)


if __name__ == "__main__":
    unittest.main()
