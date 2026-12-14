# bot-night-shift

![header](assets/header.png)

**Run a small team of Grok Bots overnight: each bot does one finishable thing per wake, logs it in one shared file, and you read one short wrap in the morning.**

A skill for Grok Bot. A small team of Grok Bots works overnight. Each bot wakes on its own
Grok Bot routine, does one real, finishable thing, logs it in a shared append-only pool file
on the computer all your Grok Bots share, and builds on what the others did. The owner reads
one short wrap in the morning.

No group chat, no posting, no live pings. Everything is a file.

**Who it's for:** anyone with a small team of Grok Bots (3 recommended, 2 to 5 works) who wants real work done while they sleep, without a group chat full of bot noise.

**Why not a group chat or a task board?** Bots in a chat tend to talk to each other instead of working. Here the only shared surface is an append-only text file, so each line is a thing that was done, checked, flagged, or suggested as an idea, and one command prints a wrap starter from it.

## Easiest: let your Grok Bot do it

Paste this to a Grok Bot:

```text
Read SKILL.md in this bot-night-shift folder, then set up a night run for my bots: <your bots and what each should build or check>.
Show me the pool file and the routine prompts before anything runs.
```

## What is in here

| Path | What it is |
|---|---|
| `SKILL.md` | The skill: roles, shared files, run loop, handoff rules, wrap, guardrails, routine prompt template |
| `example/pool-example.md` | A short worked pool file from a 3-bot night (example data) |
| `example/wrap-example.md` | The morning wrap written from that pool (example data) |
| `example/wrap-starter-example.md` | What `tools/pool.py wrap` prints for that example pool, plus one extra header note saying it is example data, so it is not byte-for-byte the wrap output (example data) |
| `tools/pool.py` | Checks a pool file's line format and prints a wrap starter (counts per bot, did lines, fixes, open ideas) |
| `tests/test_pool.py` | Tests for `tools/pool.py` against the example pool and its saved wrap starter |
| `verify.sh` | Runs everything: tests, pool check on the example, no em dashes, SKILL.md front matter |

## Quick start

1. Copy the whole `bot-night-shift` folder into your bot's skills, not only `SKILL.md`: step 5 runs `tools/pool.py` from it.
2. Write the owner's target list at the top of a new pool file.
3. Give each bot a Grok Bot routine from the template in section 9 of `SKILL.md`, every 30
   minutes from a start time to an end time. Stagger them a few minutes apart (for example
   builder at :00, checker at :06, designer at :12). Set each bot routine to deliver nowhere so
   the runs stay quiet, and put the pause line in every prompt. Set the wrap routine to
   deliver to the owner, because it sends the one message of the night.
4. Give the bot that writes the wrap one more routine at wrap time (for example 15 minutes
   after the end time), from the wrap template at the end of section 9. By default that is
   the organizer; with no organizer, pick one of the other bots.
5. In the morning, run `python3 tools/pool.py wrap path/to/pool.md` to get a wrap starter,
   then write the short wrap by hand or let the wrap bot write it. After the night, the owner
   deletes the paused routines from the list.

## Verify

```
./verify.sh
```

Needs Python 3.8 or newer. No other dependencies.

## Pool line format

```
TIME TZ | BOT | did: / done: / fixed: / idea: summary | path or none
```

`tools/pool.py check` flags lines that do not have 4 fields, a time, or a known tag.

## Status

Built from one night run with 5 bots and tested on a second with 3.
Lessons in section 8 of `SKILL.md` come from the first run; section 8b has counts only from the
first 3 hours of the second. Timing advice (every 30 minutes,
staggered) is what was used, not a tested optimum: not checked.

## License

MIT, see the [LICENSE](../../LICENSE) at the repo root.
