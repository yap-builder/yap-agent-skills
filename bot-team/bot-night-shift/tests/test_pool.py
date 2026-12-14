import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import pool  # noqa: E402

EXAMPLE = os.path.join(HERE, "..", "example", "pool-example.md")
EXAMPLE_NOTE = "Note: example data, made up, not from a real night.\n\n"
STARTER = os.path.join(HERE, "..", "example", "wrap-starter-example.md")


class PoolTests(unittest.TestCase):
    def test_example_is_clean(self):
        with open(EXAMPLE, encoding="utf-8") as f:
            entries, errors = pool.check(f.read())
        self.assertEqual(errors, [])
        self.assertEqual(len(entries), 11)

    def test_bad_lines(self):
        text = "\n".join([
            "3:00 AM PT | builder | did: ok | a.md",
            "3:10 AM PT | builder | made a thing | a.md",
            "3:20 AM PT | builder | did: no path",
            "25 | builder | did: bad time | none",
        ])
        entries, errors = pool.check(text)
        self.assertEqual(len(entries), 1)
        self.assertEqual(len(errors), 3)

    def test_wrap_sections(self):
        with open(EXAMPLE, encoding="utf-8") as f:
            entries, _ = pool.check(f.read())
        out = pool.wrap(entries)
        self.assertIn("builder 4", out)
        self.assertIn("checker 3:06 AM PT: week 4 total was 31, is 29", out)
        self.assertIn("one numbered list", out)
        self.assertNotIn("Bot-to-bot messages", out)
        fixes = out.split("## Fixes made")[1].split("## Ideas")[0]
        self.assertNotIn("intake form + 30-day", fixes)

    def test_headers_ignored(self):
        entries, errors = pool.check("# Pool\n\n## Target list\n1. thing\n")
        self.assertEqual((entries, errors), ([], []))

    def test_example_wrap_starter_is_current(self):
        with open(EXAMPLE, encoding="utf-8") as f:
            entries, errors = pool.check(f.read())
        self.assertEqual(errors, [])
        self.assertEqual({e["bot"] for e in entries}, {"builder", "checker", "organizer"})
        with open(STARTER, encoding="utf-8") as f:
            saved = f.read()
        # The saved starter has one extra header note; everything else must match pool.wrap.
        self.assertEqual(saved.count(EXAMPLE_NOTE), 1)
        self.assertEqual(saved.replace(EXAMPLE_NOTE, "", 1), pool.wrap(entries))

    def test_fixtures_are_not_fixes(self):
        text = "\n".join([
            "1:00 AM PT | builder | did: added tests/fixtures/ for the scaffold | a.md",
            "1:10 AM PT | checker | did: fixed a wrong price | b.md",
        ])
        entries, errors = pool.check(text)
        self.assertEqual(errors, [])
        out = pool.wrap(entries)
        finished = out.split("## Finished pieces")[1].split("## Fixes made")[0]
        fixes = out.split("## Fixes made")[1].split("## Ideas")[0]
        self.assertIn("tests/fixtures/", finished)
        self.assertNotIn("tests/fixtures/", fixes)
        self.assertIn("fixed a wrong price", fixes)
        self.assertNotIn("fixed a wrong price", finished)

    def test_bare_noun_fix_is_not_a_fix_line(self):
        text = "\n".join([
            "1:00 AM PT | designer | did: header images, one layout fix | a.png",
            "1:10 AM PT | builder | did: committed checker's fixes | b.md",
            "1:20 AM PT | checker | did: fixed a wrong README claim | c.md",
        ])
        entries, errors = pool.check(text)
        self.assertEqual(errors, [])
        out = pool.wrap(entries)
        fixes = out.split("## Fixes made")[1]
        self.assertIn("fixed a wrong README claim", fixes)
        self.assertNotIn("one layout fix", fixes)
        self.assertNotIn("committed checker's fixes", fixes)
        finished = out.split("## Finished pieces")[1].split("## Fixes made")[0]
        self.assertIn("one layout fix", finished)

    def test_acted_on_checker_is_a_fix_line(self):
        text = "\n".join([
            "1:00 AM PT | builder | did: acted on checker 0406, stat card redrawn with 29 | a.png",
            "1:10 AM PT | designer | did: header images, one layout fix | b.png",
        ])
        entries, errors = pool.check(text)
        self.assertEqual(errors, [])
        out = pool.wrap(entries)
        fixes = out.split("## Fixes made")[1]
        self.assertIn("acted on checker 0406", fixes)
        self.assertNotIn("one layout fix", fixes)

    def test_fixed_tag_is_a_fix_line(self):
        text = "\n".join([
            "1:00 AM PT | checker | fixed: README total 31 to 29 | a.md",
            "1:10 AM PT | builder | did: built a thing | b.md",
        ])
        entries, errors = pool.check(text)
        self.assertEqual(errors, [])
        self.assertEqual([e["tag"] for e in entries], ["fixed", "did"])
        out = pool.wrap(entries)
        fixes = out.split("## Fixes made")[1]
        self.assertIn("README total 31 to 29", fixes)
        finished = out.split("## Finished pieces")[1].split("## Fixes made")[0]
        self.assertNotIn("README total 31 to 29", finished)
        self.assertIn("built a thing", finished)

    def test_empty_fixes_and_ideas_sections_are_skipped(self):
        entries, errors = pool.check("1:00 AM PT | builder | did: built a thing | work/0100-builder.md\n")
        self.assertEqual(errors, [])
        out = pool.wrap(entries)
        self.assertNotIn("## Fixes made", out)
        self.assertNotIn("## Ideas", out)

    def test_wrap_lists_needs_yes_no_lines(self):
        with open(EXAMPLE, encoding="utf-8") as f:
            entries, errors = pool.check(f.read())
        self.assertEqual(errors, [])
        out = pool.wrap(entries)
        self.assertIn("## Needs a yes/no", out)
        needs = out.split("## Needs a yes/no")[1].split("## Fixes made")[0]
        self.assertIn("checker 4:36 AM PT: needs yes/no: add a thank-you line", needs)
        self.assertEqual(needs.count("- "), 1)

    def test_wrap_skips_needs_yes_no_section_when_none(self):
        entries, errors = pool.check("1:00 AM PT | builder | did: built a thing | work/0100-builder.md\n")
        self.assertEqual(errors, [])
        self.assertNotIn("## Needs a yes/no", pool.wrap(entries))

    def test_needs_yes_no_idea_not_repeated_under_ideas(self):
        with open(EXAMPLE, encoding="utf-8") as f:
            entries, errors = pool.check(f.read())
        self.assertEqual(errors, [])
        out = pool.wrap(entries)
        ideas = out.split("## Ideas")[1]
        self.assertIn("put all yes/no picks", ideas)
        self.assertNotIn("needs yes/no", ideas)
        needs = out.split("## Needs a yes/no")[1].split("## Fixes made")[0]
        self.assertIn("needs yes/no: add a thank-you line", needs)

if __name__ == "__main__":
    unittest.main()
