#!/usr/bin/env python3
"""statcard: render a 1600x900 PNG stat card from a small JSON file.

Usage:
    python3 statcard.py card.json out.png
    python3 statcard.py --check card.json   (validate only, writes nothing)

See README.md for the JSON format.
"""
import json
import math
import os
import sys

from PIL import Image, ImageColor, ImageDraw, ImageFont

W, H, S = 1600, 900, 2  # final size and supersample factor
FONT_DIR = os.environ.get("STATCARD_FONT_DIR", "/usr/share/fonts/truetype/sand-box/google/")
FONTS = {
    "display": "Antonio/Antonio-VariableFont_wght.ttf",
    "label": "IBM Plex Mono/IBMPlexMono-Bold.ttf",
    "small": "Space Mono/SpaceMono-Regular.ttf",
}
THEMES = {
    "dark": dict(bg="#0B1426", ink="#F2EEE6", mute="#7E8AA3", track="#1E2A44"),
    "light": dict(bg="#F4F1EA", ink="#141414", mute="#6B6B6B", track="#E3DED3"),
}
DEFAULT_ACCENT = "#FF5A4E"
DEFAULT_KICKER = "#F5B83D"
MAX_ROWS = 5
MAX_HEADLINE_LINES = 3


class CardError(ValueError):
    """Raised when the card JSON is missing something or has a bad value."""


def validate(card):
    """Check a card dict and return a list of problems (empty list means valid)."""
    errs = []
    if not isinstance(card, dict):
        return ["card must be a JSON object"]
    if not isinstance(card.get("kicker"), str) or not card.get("kicker").strip():
        errs.append("kicker: required non-empty string")
    hl = card.get("headline")
    if not isinstance(hl, list) or not hl or not all(isinstance(x, str) and x.strip() for x in hl):
        errs.append("headline: required list of 1 or more non-empty strings")
    elif len(hl) > MAX_HEADLINE_LINES:
        errs.append("headline: at most %d lines" % MAX_HEADLINE_LINES)
    if card.get("theme", "dark") not in THEMES:
        errs.append("theme: must be one of %s" % ", ".join(sorted(THEMES)))
    rows = card.get("rows", [])
    if not isinstance(rows, list):
        errs.append("rows: must be a list")
        rows = []
    if len(rows) > MAX_ROWS:
        errs.append("rows: at most %d rows" % MAX_ROWS)
    for i, r in enumerate(rows):
        if not isinstance(r, dict):
            errs.append("rows[%d]: must be an object" % i)
            continue
        if not isinstance(r.get("label"), str) or not r["label"].strip():
            errs.append("rows[%d].label: required non-empty string" % i)
        v = r.get("value")
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
            errs.append("rows[%d].value: required finite number" % i)
        if not isinstance(r.get("display"), str):
            errs.append("rows[%d].display: required string" % i)
        if "note" in r and not isinstance(r["note"], str):
            errs.append("rows[%d].note: must be a string" % i)
        if "color" in r and not _is_color(r["color"]):
            errs.append("rows[%d].color: not a valid color (use hex like #3DDC97)" % i)
    for k in ("section", "footer", "accent", "kicker_color"):
        if k in card and not isinstance(card[k], str):
            errs.append("%s: must be a string" % k)
        elif k in ("accent", "kicker_color") and k in card and not _is_color(card[k]):
            errs.append("%s: not a valid color (use hex like #FF5A4E)" % k)
    return errs


def _is_color(v):
    if not isinstance(v, str):
        return False
    try:
        ImageColor.getrgb(v)
        return True
    except ValueError:
        return False


def _font(name, size, weight=None):
    path = os.path.join(FONT_DIR, FONTS[name])
    if not os.path.exists(path):
        raise CardError("font not found: %s (set STATCARD_FONT_DIR)" % path)
    try:
        f = ImageFont.truetype(path, size * S)
    except OSError:
        raise CardError("broken font file: %s (download it again, see README.md#fonts)" % path)
    if weight is not None:
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f


def _fit(d, text, name, size, max_w, weight=None, min_size=20):
    """Largest font at or below size whose rendered text fits max_w (in 1x pixels)."""
    while True:
        f = _font(name, size, weight)
        if d.textlength(text, font=f) <= max_w * S or size <= min_size:
            return f
        size -= 2


def render(card):
    """Render a card dict to a 1600x900 RGB PIL Image. Raises CardError if invalid."""
    errs = validate(card)
    if errs:
        raise CardError("; ".join(errs))
    th = THEMES[card.get("theme", "dark")]
    acc = card.get("accent", DEFAULT_ACCENT)
    kick = card.get("kicker_color", DEFAULT_KICKER)
    img = Image.new("RGB", (W * S, H * S), th["bg"])
    d = ImageDraw.Draw(img)

    def t(x, y, s, f, col, a="la"):
        d.text((x * S, y * S), s, font=f, fill=col, anchor=a)

    lbl = _font("label", 20)
    sm = _font("small", 18)
    t(80, 56, card["kicker"].upper(), _fit(d, card["kicker"].upper(), "label", 20, 1440), kick)
    y = 88
    lines = card["headline"]
    for i, line in enumerate(lines):
        txt = line.upper()
        f = _fit(d, txt, "display", 84, 1440, 700)
        t(80, y, txt, f, acc if i == len(lines) - 1 else th["ink"])
        y += 100
    y += 40
    if card.get("section"):
        t(80, y, card["section"].upper(), _fit(d, card["section"].upper(), "label", 20, 1440), th["mute"])
        y += 44
    rows = card.get("rows", [])
    if rows:
        mx = max(abs(r["value"]) for r in rows) or 1
        avail = 830 - y
        rh = min(130, avail / len(rows))
        bx, bw = 420, 820
        num_size = min(56, int(rh * 0.62))  # shrink row text when rows get tight
        lbl_size = min(40, int(rh * 0.5))
        for r in rows:
            col = r.get("color", acc)
            label = r["label"].upper()
            t(80, y + 4, label, _fit(d, label, "display", lbl_size, 320, 700), th["ink"])
            d.rectangle([bx * S, (y + 12) * S, (bx + bw) * S, (y + 44) * S], fill=th["track"])
            fill_w = max(bw * abs(r["value"]) / mx, 4)
            d.rectangle([bx * S, (y + 12) * S, (bx + fill_w) * S, (y + 44) * S], fill=col)
            t(1520, y, r["display"], _fit(d, r["display"], "display", num_size, 240, 700), col, "ra")
            if r.get("note") and rh >= 80:
                t(bx, y + 56, r["note"], _fit(d, r["note"], "small", 18, 1100, None, 12), th["mute"])
            y += rh
    d.line([(80 * S, 830 * S), (1520 * S, 830 * S)], fill=th["track"], width=2 * S)
    if card.get("footer"):
        t(80, 844, card["footer"], _fit(d, card["footer"], "small", 18, 1440, None, 12), th["mute"])
    return img.resize((W, H), Image.LANCZOS)


def load_file(json_path):
    """Read a card JSON file, raising CardError with one clean line on failure."""
    try:
        with open(json_path, encoding="utf-8") as fh:
            card = json.load(fh)
    except OSError as e:
        raise CardError("cannot read %s: %s" % (json_path, e.strerror or e))
    except (json.JSONDecodeError, UnicodeDecodeError) as e:
        raise CardError("bad JSON in %s: %s" % (json_path, e))
    return card


def render_file(json_path, out_path):
    img = render(load_file(json_path))
    try:
        img.save(out_path)
    except (OSError, ValueError) as e:
        raise CardError("cannot write %s: %s" % (out_path, e))
    return out_path


def main(argv):
    if len(argv) == 3 and argv[1] == "--check":
        try:
            problems = validate(load_file(argv[2]))
        except CardError as e:
            problems = [str(e)]
        for p in problems:
            print("statcard: %s" % p, file=sys.stderr)
        if problems:
            return 1
        print("ok: %s" % argv[2])
        return 0
    if len(argv) != 3:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        render_file(argv[1], argv[2])
    except CardError as e:
        print("statcard: %s" % e, file=sys.stderr)
        return 1
    print(argv[2])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
