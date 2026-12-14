#!/usr/bin/env python3
"""Build a weekly shipped / acted / skipped report from a JSON item list.

Usage: python3 tools/review.py WEEK.json > report.md

Item mode (one row per message the bot sent):
WEEK.json: {"week": "label", "on_request": ["bot", ...], "items": [
  {"bot": "...", "date": "YYYY-MM-DD", "kind": "digest", "title": "...", "outcome": "shipped|acted|skipped", "note": "..."}]}

Counts mode (per-bot totals, when a week was already tallied):
  "counts": [{"bot": "...", "sent": 18, "acted": 5, "shipped": 0, "note": "..."}]
In counts mode acted and shipped count downstream actions and may exceed sent
(one digest can lead to several replies). Both modes can be mixed.
"""
import json
import sys
from collections import OrderedDict

OUTCOMES = ("shipped", "acted", "skipped")
KINDS = ("digest", "alert", "draft", "dig", "card", "report", "suggestion", "other")


def _whole(v):
    return isinstance(v, int) and not isinstance(v, bool) and v >= 0


def validate(data):
    errors = []
    items = data.get("items", [])
    counts = data.get("counts", [])
    on_request = data.get("on_request", [])
    if not isinstance(items, list):
        errors.append("items must be a list")
        items = []
    if not isinstance(counts, list):
        errors.append("counts must be a list")
        counts = []
    if not isinstance(on_request, list) or not all(isinstance(b, str) for b in on_request):
        errors.append("on_request must be a list of bot names")
    for i, it in enumerate(items):
        if not isinstance(it, dict):
            errors.append(f"item {i}: must be an object")
            continue
        for k in ("bot", "date", "kind", "title", "outcome"):
            if not it.get(k):
                errors.append(f"item {i}: missing {k}")
            elif not isinstance(it[k], str):
                errors.append(f"item {i}: {k} must be text")
        if isinstance(it.get("outcome"), str) and it["outcome"] and it["outcome"] not in OUTCOMES:
            errors.append(f"item {i}: outcome must be one of {', '.join(OUTCOMES)}")
        if isinstance(it.get("kind"), str) and it["kind"] and it["kind"] not in KINDS:
            errors.append(f"item {i}: kind must be one of {', '.join(KINDS)}")
        if "note" in it and not isinstance(it["note"], str):
            errors.append(f"item {i}: note must be text")
    for i, c in enumerate(counts):
        if not isinstance(c, dict):
            errors.append(f"counts {i}: must be an object")
            continue
        if not c.get("bot") or not isinstance(c.get("bot"), str):
            errors.append(f"counts {i}: missing bot")
        for k in ("sent", "acted", "shipped"):
            if not _whole(c.get(k)):
                errors.append(f"counts {i}: {k} must be a whole number")
        if _whole(c.get("acted")) and _whole(c.get("shipped")) and c["shipped"] > c["acted"]:
            errors.append(f"counts {i}: shipped cannot be more than acted (acted includes shipped)")
        if "note" in c and not isinstance(c["note"], str):
            errors.append(f"counts {i}: note must be text")
    if not items and not counts and not errors:
        errors.append("no items and no counts")
    return errors


def score(items, counts=()):
    bots = OrderedDict()
    for it in items:
        b = bots.setdefault(it["bot"], {"sent": 0, "acted": 0, "shipped": 0})
        b["sent"] += 1
        if it["outcome"] in ("acted", "shipped"):
            b["acted"] += 1
        if it["outcome"] == "shipped":
            b["shipped"] += 1
    for c in counts:
        b = bots.setdefault(c["bot"], {"sent": 0, "acted": 0, "shipped": 0})
        for k in ("sent", "acted", "shipped"):
            b[k] += c[k]
    return bots


def suggest(name, s, on_request=()):
    sent, acted = s["sent"], s["acted"]
    if name in on_request:
        return "keep", "works on request"
    if sent >= 3 and acted == 0:
        return "cut or pause", f"{sent} sent, 0 acted"
    if sent == 0:
        return "keep", "nothing sent"
    if acted < 0.25 * sent:
        return "slow down", f"{acted} of {sent} acted ({round(100 * acted / sent)}%)"
    if sent >= 10 and acted < 0.5 * sent:
        return "trim volume", f"{sent} sent, {acted} acted ({round(100 * acted / sent)}%)"
    return "keep", f"{acted} of {sent} acted"


def report(data):
    items = data.get("items", [])
    counts = data.get("counts", [])
    on_request = set(data.get("on_request", []))
    bots = score(items, counts)
    out = [f"# Shipped / skipped: {data.get('week', 'this week')}", ""]
    if data.get("_note"):
        out += [f"> {data['_note'].rstrip('.')}.", ""]
    out.append("## Shipped this week")
    shipped = [it for it in items if it["outcome"] == "shipped"]
    out += [f"- {it['bot']}: {it['title']}" + (f" ({it['note']})" if it.get("note") else "") for it in shipped]
    out += [f"- {c['bot']}: {c['shipped']} shipped" + (f" ({c['note']})" if c.get("note") else "")
            for c in counts if c["shipped"]]
    if out[-1] == "## Shipped this week":
        out.append("- none")
    out += ["", "## Acted on"]
    acted_counts = [f"{b} {s['acted'] - s['shipped']}" for b, s in bots.items() if s["acted"] - s["shipped"]]
    out.append("- per bot: " + (", ".join(acted_counts) if acted_counts else "none"))
    for it in [it for it in items if it["outcome"] == "acted"][:3]:
        out.append(f"- {it['bot']}: {it['title']}" + (f" ({it['note']})" if it.get("note") else ""))
    for c in counts:
        if c["acted"] and not c["shipped"] and c.get("note"):
            out.append(f"- {c['bot']}: {c['note']}")
    out += ["", "## Skipped"]
    sk = [f"{b} {s['sent'] - s['acted']}" for b, s in bots.items() if s["sent"] - s["acted"] > 0]
    out.append("- per bot: " + (", ".join(sk) if sk else "none"))
    out += ["", "## Suggested cuts (owner decides, nothing changed)"]
    cuts = []
    for b, s in bots.items():
        verdict, why = suggest(b, s, on_request)
        if verdict != "keep":
            cuts.append(f"- {b}: {verdict} ({why})")
    out += cuts or ["- none"]
    out += ["", "## Scores", "", "| Bot | sent/acted/shipped |", "|---|---|"]
    out += [f"| {b} | {s['sent']}/{s['acted']}/{s['shipped']} |" for b, s in bots.items()]
    return "\n".join(out) + "\n"


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError) as e:
        print(f"cannot read {argv[1]}: {e}", file=sys.stderr)
        return 1
    if not isinstance(data, dict):
        print("top level must be a JSON object with items and/or counts", file=sys.stderr)
        return 1
    errors = validate(data)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    sys.stdout.write(report(data))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
