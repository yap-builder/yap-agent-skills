# shipped-skipped

![header](assets/header.png)

**Once a week, count what each of your bots sent and what you actually did with it, then get suggested cuts for the streams nobody uses.**

A weekly review skill for Grok Bot, for people who run several bots. Read what each bot sent this week and
what came of it, then split it into **shipped**, **acted on**, **skipped**, and **suggested cuts**.
Streams nobody uses get slowed or cut, so the ones that matter get read.

Read only. The review suggests; the owner decides.

**Who it's for:** anyone running several scouts, digests, or helper bots who suspects some of them are noise but has not counted.

**Why not just mute the noisy ones?** Muting is a guess. This gives each bot a sent/acted/shipped score from the week's real messages, with fixed cut rules you can tune, and it only suggests: nothing is changed without you.

## Easiest: let your Grok Bot do it

Paste this to a Grok Bot:

```text
Read SKILL.md in this shipped-skipped folder, then review my bots for this week: <where their messages are, or a tally per bot>.
Show me the report and the suggested cuts. Do not change any bot.
```

Other AI agents that can run terminal commands may work the same way: not checked.

## What is in here

| Path | What it is |
|---|---|
| `SKILL.md` | The skill: how to read the week, judge each outcome, score bots, and write the report |
| `tools/review.py` | Builds the report from a JSON list of items (sent/acted/shipped per bot, cut rules) |
| `example/week.json` | A made-up week for 5 bots, item by item (example data) |
| `example/report.md` | The report `review.py` writes for that week |
| `example/counts-week.json` | A made-up week for 5 bots, tallied per bot instead of item by item (example data) |
| `example/counts-report.md` | The report for that tally |
| `tests/test_review.py` | Tests for scoring, cut rules, and report sections |
| `verify.sh` | Runs everything with one command |

## Try it

```
python3 tools/review.py example/week.json
```

## Verify

```
./verify.sh
```

Python 3.8 or newer (developed on 3.13; 3.8 not checked). No dependencies.

## Cut rules (defaults, tune them)
- 3 or more items and 0 acted: cut or pause.
- Under 25% acted: slow down.
- 10 or more items and under 50% acted: trim volume.
- Bots listed as on-request are never volume-cut candidates.

## Status
Skeleton, tested on example data. In a real week, two bots drove almost everything that went out and one news scout got 0 actions.

## License

MIT, see the [LICENSE](../../LICENSE) at the repo root.
