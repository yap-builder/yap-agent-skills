import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
import statcard  # noqa: E402

SAMPLES = os.path.join(ROOT, "samples")


def load(name):
    with open(os.path.join(SAMPLES, name), encoding="utf-8") as fh:
        return json.load(fh)


def minimal():
    return {"kicker": "k", "headline": ["one line"], "rows": [{"label": "a", "value": 1, "display": "1"}]}


class TestValidate(unittest.TestCase):
    def test_samples_valid(self):
        for f in sorted(os.listdir(SAMPLES)):
            if f.endswith(".json"):
                self.assertEqual(statcard.validate(load(f)), [], f)

    def test_missing_kicker(self):
        c = minimal(); del c["kicker"]
        self.assertTrue(any("kicker" in e for e in statcard.validate(c)))

    def test_bad_theme(self):
        c = minimal(); c["theme"] = "neon"
        self.assertTrue(any("theme" in e for e in statcard.validate(c)))

    def test_value_must_be_number(self):
        c = minimal(); c["rows"][0]["value"] = "12"
        self.assertTrue(any("value" in e for e in statcard.validate(c)))
        c["rows"][0]["value"] = True
        self.assertTrue(any("value" in e for e in statcard.validate(c)))

    def test_bad_colors(self):
        c = minimal(); c["accent"] = "zzz"
        self.assertTrue(any("accent" in e for e in statcard.validate(c)))
        c = minimal(); c["rows"][0]["color"] = "notacolor"
        self.assertTrue(any("color" in e for e in statcard.validate(c)))
        c = minimal(); c["kicker_color"] = "#3DDC97"
        self.assertEqual(statcard.validate(c), [])

    def test_note_must_be_string(self):
        c = minimal(); c["rows"][0]["note"] = 5
        self.assertTrue(any("note" in e for e in statcard.validate(c)))

    def test_non_finite_value(self):
        for v in (float("nan"), float("inf")):
            c = minimal(); c["rows"][0]["value"] = v
            self.assertTrue(any("value" in e for e in statcard.validate(c)))

    def test_too_many_rows(self):
        c = minimal(); c["rows"] = c["rows"] * 6
        self.assertTrue(any("rows" in e for e in statcard.validate(c)))

    def test_render_raises_on_invalid(self):
        with self.assertRaises(statcard.CardError):
            statcard.render({"headline": []})


class TestRender(unittest.TestCase):
    def test_size_and_mode(self):
        img = statcard.render(minimal())
        self.assertEqual(img.size, (1600, 900))
        self.assertEqual(img.mode, "RGB")

    def test_theme_background(self):
        c = minimal()
        c["theme"] = "light"
        self.assertEqual(statcard.render(c).getpixel((5, 5)), (0xF4, 0xF1, 0xEA))
        c["theme"] = "dark"
        self.assertEqual(statcard.render(c).getpixel((5, 5)), (0x0B, 0x14, 0x26))

    def test_no_rows_and_zero_values(self):
        c = minimal(); c["rows"] = []
        statcard.render(c)
        c["rows"] = [{"label": "a", "value": 0, "display": "0"}]
        statcard.render(c)

    def test_long_text_fits(self):
        c = minimal()
        c["headline"] = ["a very long headline that would overflow the card width easily"]
        c["rows"][0]["label"] = "an extremely long row label"
        img = statcard.render(c)
        bg = img.getpixel((5, 5))
        for y in range(0, 900, 4):  # right margin column stays background
            self.assertEqual(img.getpixel((1590, y)), bg)

    def test_tight_rows_clear_footer_rule(self):
        img = statcard.render(load("max-light.json"))
        bg = img.getpixel((5, 5))
        for y in range(816, 828):  # band just above the footer rule stays empty
            for x in range(1300, 1520, 3):
                self.assertEqual(img.getpixel((x, y)), bg, (x, y))

    def test_deterministic(self):
        a = statcard.render(load("bench-dark.json")).tobytes()
        b = statcard.render(load("bench-dark.json")).tobytes()
        self.assertEqual(a, b)

    @unittest.skipIf(
        "STATCARD_FONT_DIR" in os.environ,
        "pixel match needs the reference fonts (unset STATCARD_FONT_DIR to run)",
    )
    def test_committed_sample_pngs_match_json(self):
        # Each samples/*.png must be what its JSON renders now, so README samples never go stale.
        # Small tolerance (under 0.5% of pixels) allows for font rasterizer differences.
        from PIL import Image, ImageChops
        for f in sorted(os.listdir(SAMPLES)):
            if not f.endswith(".json"):
                continue
            png = os.path.join(SAMPLES, f[:-5] + ".png")
            self.assertTrue(os.path.exists(png), png + " missing, render it with statcard.py")
            with Image.open(png) as saved:
                saved = saved.convert("RGB")
            fresh = statcard.render(load(f)).convert("RGB")
            self.assertEqual(saved.size, fresh.size, f)
            diff = ImageChops.difference(saved, fresh).convert("L").point(lambda v: 255 if v > 24 else 0)
            changed = diff.histogram()[255]
            self.assertLess(changed / (fresh.width * fresh.height), 0.005,
                            f + " sample PNG is stale: python3 statcard.py samples/" + f + " samples/" + f[:-5] + ".png")


class TestCli(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, os.path.join(ROOT, "statcard.py"), *args],
                              capture_output=True, text=True)

    def test_cli_renders(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "o.png")
            r = self.run_cli(os.path.join(SAMPLES, "growth-light.json"), out)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue(os.path.getsize(out) > 10000)

    def test_cli_check_valid_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = subprocess.run([sys.executable, os.path.join(ROOT, "statcard.py"), "--check",
                                os.path.join(SAMPLES, "bench-dark.json")], capture_output=True, text=True, cwd=tmp)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue(r.stdout.startswith("ok:"))
            self.assertEqual(os.listdir(tmp), [])

    def test_cli_check_lists_every_problem(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = os.path.join(tmp, "bad.json")
            with open(p, "w") as fh:
                json.dump({"headline": [], "theme": "neon"}, fh)
            r = self.run_cli("--check", p)
            self.assertEqual(r.returncode, 1)
            self.assertNotIn("Traceback", r.stderr)
            self.assertGreaterEqual(len(r.stderr.strip().splitlines()), 3, r.stderr)
            r = self.run_cli("--check", os.path.join(tmp, "missing.json"))
            self.assertEqual(r.returncode, 1)
            self.assertNotIn("Traceback", r.stderr)

    def test_cli_missing_font_clean_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "o.png")
            env = dict(os.environ, STATCARD_FONT_DIR=os.path.join(tmp, "nofonts"))
            r = subprocess.run([sys.executable, os.path.join(ROOT, "statcard.py"),
                                os.path.join(SAMPLES, "bench-dark.json"), out],
                               capture_output=True, text=True, env=env)
            self.assertEqual(r.returncode, 1)
            self.assertIn("font not found", r.stderr)
            self.assertNotIn("Traceback", r.stderr)
            self.assertFalse(os.path.exists(out))

    def test_cli_usage(self):
        self.assertEqual(self.run_cli().returncode, 2)

    def test_cli_bad_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = os.path.join(tmp, "bad.json")
            with open(p, "w") as fh:
                fh.write("{not json")
            r = self.run_cli(p, os.path.join(tmp, "o.png"))
            self.assertEqual(r.returncode, 1)
            self.assertIn("bad JSON", r.stderr)

    def test_cli_missing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = self.run_cli(os.path.join(tmp, "nope.json"), os.path.join(tmp, "o.png"))
            self.assertEqual(r.returncode, 1)
            self.assertIn("cannot read", r.stderr)
            self.assertNotIn("Traceback", r.stderr)

    def test_cli_bad_color_clean_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = os.path.join(tmp, "c.json")
            c = minimal(); c["accent"] = "zzz"
            with open(p, "w") as fh:
                json.dump(c, fh)
            r = self.run_cli(p, os.path.join(tmp, "o.png"))
            self.assertEqual(r.returncode, 1)
            self.assertIn("accent", r.stderr)
            self.assertNotIn("Traceback", r.stderr)


if __name__ == "__main__":
    unittest.main()
