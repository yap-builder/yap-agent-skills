#!/usr/bin/env python3
"""Check a night-shift pool file and print a wrap starter.

Usage:
  python3 tools/pool.py check POOL.md   # exit 1 if any entry line is malformed
  python3 tools/pool.py wrap POOL.md    # counts per bot, did lines, needs yes/no, fixes, ideas
"""
import re
import sys
from collections import Counter

TAGS = ("did", "idea", "done", "fixed")
TIME_RE = re.compile(r"^\d{1,2}:\d{2}(\s*(AM|PM))?(\s+([A-Z]{2,4}|UTC[+-]\d{1,2}(:\d{2})?))?$", re.I)
# A line is a fix when it says a fix was made: the verb "fixed" ("fixed README note"),
# or a count ("1 fix", "2 fixes"), or says it "acted on checker" (applied a
# checker's fix). A bare noun, as in "one layout fix" or "committed checker's fixes",
# is not counted. "fixtures" and "--fixture" never match.
FIX_RE = re.compile(r"\bfixed\b|\b\d+\s+fix(?:es)?\b|\bacted on checker\b", re.I)
# Pool lines a bot marked for the owner's numbered yes/no list in the wrap.
NEEDS_RE = re.compile(r"needs yes/no", re.I)


def entry_lines(text):
    """Lines that look like pool entries: start with a digit and contain a pipe,
    or contain 2 or more pipes (so a line with a missing time is reported, not skipped)."""
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if s and ((s[0].isdigit() and "|" in s) or (s.count("|") >= 2 and not s.startswith("|"))):
            out.append((n, s))
    return out


def parse(line):
    parts = [p.strip() for p in line.split("|")]
    if len(parts) != 4:
        return None, f"expected 4 fields, got {len(parts)}"
    time, bot, body, path = parts
    if not TIME_RE.match(time):
        return None, f"bad time '{time}'"
    if not bot:
        return None, "empty bot"
    m = re.match(r"^([a-z-]+):\s*(.+)$", body)
    if not m or m.group(1) not in TAGS:
        return None, f"body must start with one of {', '.join(t + ':' for t in TAGS)}"
    if not path:
        return None, "empty path (use 'none')"
    return {"time": time, "bot": bot, "tag": m.group(1), "text": m.group(2), "path": path}, None


def check(text):
    entries, errors = [], []
    for n, line in entry_lines(text):
        e, err = parse(line)
        if err:
            errors.append(f"line {n}: {err}")
        else:
            entries.append(e)
    return entries, errors


# New format: a fix gets its own pool line tagged "fixed:".
# Old format: a did/done line that says a fix was made (see FIX_RE).
def is_fix(e):
    if e["tag"] == "fixed":
        return True
    return e["tag"] in ("did", "done") and bool(FIX_RE.search(e["text"]))


def wrap(entries):
    lines = ["# Wrap starter (edit before sending)", ""]
    counts = Counter(e["bot"] for e in entries)
    lines.append("Lines per bot: " + ", ".join(f"{b} {c}" for b, c in counts.most_common()))
    lines.append("")
    lines.append("## Finished pieces (pick 3 to 5 for Usable now)")
    for e in entries:
        if e["tag"] in ("did", "done") and not FIX_RE.search(e["text"]):
            lines.append(f"- {e['bot']}: {e['text']} ({e['path']})")
    needs = [e for e in entries if NEEDS_RE.search(e["text"])]
    if needs:
        lines.append("")
        lines.append("## Needs a yes/no")
        for e in needs:
            lines.append(f"- {e['bot']} {e['time']}: {e['text']}")
    fixes = [e for e in entries if is_fix(e)]
    if fixes:
        lines.append("")
        lines.append("## Fixes made")
        for e in fixes:
            lines.append(f"- {e['bot']} {e['time']}: {e['text']}")
    ideas = [e for e in entries if e["tag"] == "idea" and not NEEDS_RE.search(e["text"])]
    if ideas:
        lines.append("")
        lines.append("## Ideas (candidates for Needs a yes/no)")
        for e in ideas:
            lines.append(f"- {e['bot']}: {e['text']}")
    return "\n".join(lines) + "\n"


def main(argv):
    if len(argv) != 3 or argv[1] not in ("check", "wrap"):
        print(__doc__)
        return 2
    with open(argv[2], encoding="utf-8") as f:
        entries, errors = check(f.read())
    if argv[1] == "check":
        for err in errors:
            print(err)
        print(f"{len(entries)} ok, {len(errors)} bad")
        return 1 if errors else 0
    sys.stdout.write(wrap(entries))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
