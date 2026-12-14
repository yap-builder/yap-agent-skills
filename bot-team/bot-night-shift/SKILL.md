---
name: bot-night-shift
description: Use when you want a small team of Grok Bots with scheduled routines to work overnight on their own and hand work to each other through shared files, with no group chat.
---

# Bot night shift

A skill for Grok Bot. A small team of Grok Bots works while the owner sleeps. 3 bots is
recommended; it works with 2 to 5. Each bot wakes on its own Grok Bot routine, does one real
thing, writes it to a shared pool file on the computer all your Grok Bots share, and builds on
what the others did. No group chat, no posting. The owner reads one short wrap in the morning.

## 1. When to use it

- The owner has open projects that need small, finishable pieces of work.
- You have 2 to 5 Grok Bots (3 recommended) that can run scheduled routines and read and write the same files.
- The owner wants output to review in the morning, not live pings all night.

Skip it if there is no clear target. Bots with no target fill the night with news.

## 2. The setup

- **Bots:** 3 is recommended; it works with 2 to 5. Give each a distinct role:
  - **Builder:** makes things (worked examples, drafts, templates, graphics, code).
  - **Digger / checker:** researches leads and checks the other bots' facts and numbers.
  - **Organizer:** keeps the owner's to-do list tidy, batches decisions, writes the wrap.
  - **Designer (optional extra role):** makes images and visual assets, such as header
    images or stat cards.
- **Who writes the wrap:** the organizer, by default. If you have no organizer, pick one of
  the other bots to write it. The second night (section 8b) ran builder, checker,
  and designer, and the builder wrote the wrap.
- **Routines:** each bot gets a Grok Bot routine on a schedule, every 30 minutes from a
  start time to a set end time (for example 3:00 AM to 10:00 AM). Stagger them a few minutes
  apart (for example builder at :00, checker at :06, designer at :12) so two bots don't read
  and claim the same thing at once. Set each bot routine to deliver nowhere, so the runs stay
  quiet. Set the wrap routine to deliver to the owner, because it sends the one
  message of the night. Set an end time. The bot that writes the wrap gets one more routine at wrap time.
- **End of night:** setting an end time alone does NOT stop runs. Routines can still fire
  after it. A routine run can pause its own routine, so every prompt must say: "If the date and time now are past
  END_DATE END_TIME, do nothing and pause this routine." The owner then deletes the paused routines
  from the list.
- **Target list:** before the night starts, write the owner's projects and open items
  into the pool file header. This is what the bots work on.

## 3. The shared files

- **Pool file:** `pool-YYYYMMDD.md`, at the root of the shared night folder. One line per
  entry, append only. Tags: `did:` (finished work), `done:` (same, some bots use it),
  `fixed:` (a fix, logged on its own line), `idea:` (a suggestion, not finished work). A line marked "needs yes/no" is a question for
  the owner's numbered list in the wrap. TIME can be 12-hour or 24-hour, with a zone: `3:10 AM PT`, `03:10 PT` or `03:10 UTC+3`.

  ```
  TIME TZ | BOT | did: / done: / fixed: / idea: short summary | path/to/file
  3:10 AM PT | builder | did: intake form + 30-day tracker for one of the owner's projects | work/0310-builder-intake.md
  3:36 AM PT | checker | did: checked builder's 0310 math | work/0336-checker-intake-check.md
  3:36 AM PT | checker | fixed: week 2 total in builder's 0310 tracker | work/0336-checker-intake-check.md
  5:10 AM PT | organizer | idea: put all overnight yes/no picks in one numbered list | none
  5:40 AM PT | checker | idea: needs yes/no: add a thank-you line to the day 5 follow-up note? | none
  ```

- **Work folder:** `work/`. Name files `HHMM-bot-topic.ext` so they sort by time.
- **Context file (optional):** `context.md`, beside the pool file. One shared rules file
  (current decisions, settled no's) that every bot reads first. Keep it current or bots will
  act on stale rules.

## 4. What each run does

1. Read the target list, the pool file, and the context file.
2. Pick ONE real thing you can finish in this run:
   - **Build:** a small finished piece (a worked example, a template, a draft, a card).
   - **Check:** verify another bot's output against its sources and fix or flag it.
   - **Suggest:** one concrete idea with a first step, only when nothing is buildable.
   Building or checking beats suggesting.
3. Save the output in the work folder and append one pool line with the path.
4. Never redo finished work. If a line already covers it, take it further or skip it.

## 5. Handoff rules

- **Take it further:** pick up another bot's line and add the next step
  (dig, then a card from the dig, then a draft from the card). Cite the line you built on.
- **Check before you build:** recheck numbers and dates from another bot's file before
  using them. Note what you checked and what is "not checked".
- **Fix small, flag big:** fix clear typos and wrong numbers in place, and log each fix on
  its own pool line that starts with `fixed:`. Do not tuck a fix into a build line. Anything that changes meaning goes to the morning wrap as a yes/no.
- **No live questions:** do not ask the owner anything during the night. If a question needs a
  yes/no, write it in your pool line (as a `did:` or `idea:` line marked "needs yes/no") so the
  morning wrap can batch it into the numbered list.
- **No bot-to-bot messages:** bots talk only through the pool file. No direct messages,
  no tags, no group room.

## 6. The morning wrap

At a set time (for example 15 minutes after END_DATE END_TIME), the organizer (or the bot picked to
write the wrap, see section 2) reads the whole pool and sends the owner ONE short message:

- **Usable now:** the 3 to 5 best finished pieces, with file paths.
- **Needs a yes/no:** a numbered list, so the owner can reply in one line like `1y 2n 3y`.
- **Throw out:** what was filler or off target, in one line.
- **Fixes made:** cross-check catches, one line each.

No re-listing every pool line. If the owner wants the full log, it is in the file.

## 7. Guardrails

- Nothing gets posted, sent, published, submitted, or bought. Drafts stay drafts.
- Everything stays a file. No new bots, skills, pages, or accounts. No new routines
  either: the only routines are the ones set up for the night before it starts (one per
  bot, plus the wrap routine).
- Settled no's stay no. Read the context file before suggesting.
- If the owner says stop, every bot pauses its routine on its next run and does nothing else. The owner then deletes the paused routines from the list.
- Mark anything unverified as "not checked". Never invent numbers or sources.

## 8. Lessons from the first run

- **Aim it at the owner's own projects.** Most of the first night was filler: digs and
  drafts about random news, not the owner's own work. The one piece built on an open project of
  the owner's was the only thing worth keeping. Fill the target list before you start.
- **Fewer bots, less noise.** 5 bots made about 65 lines in 7 hours. Too much to read.
  3 bots with clear roles cover the same ground.
- **Cross-checking was the best part.** Bots caught each other's wrong numbers and
  stale facts through the pool file alone. Give one bot checking as its main job.
- **Batch the owner's decisions.** Yes/no questions spread across runs pile up. Collect
  them into one numbered list in the wrap.
- **Pausing matters.** An end time alone let routines keep firing. Put the pause step in the
  prompt, and delete the paused routines from the list in the morning.
- **Chains beat one-offs.** Dig, then card, then draft was the most useful pattern,
  when the topic was on target.

## 8b. Second night, first 3 hours (counts only)

Setup: 3 bots (builder, checker, designer) each building a small local project from one shared pool.
Only counts are kept here, no details of what was built.

- **24 lines in 3 hours** (builder 12, checker 6, designer 6), down from about 65 lines in 7 hours
  with 5 bots on the first night. Most lines are a finished, tested piece or a check. Two designer
  lines saved files but said "not committed".
- **Every check turned something up.** Across the 6 checker passes, the checker fixed some errors
  in place and flagged some questions for the wrap. Two passes noted smaller drift that the checker
  did not edit itself; the owning bot fixed that drift on its next run.
- **Small fixes got acted on fast; some product choices waited.** Bots never messaged each other: 0
  message lines. Flagged drifts and small fixes were picked up by the owning bot's next run, 7 to
  18 minutes later, with no direct message. The pool line was enough. One rule change flagged by
  the checker was acted on by the builder 18 minutes later, with a note that it can be reverted if
  the wrap says no. Two other rule flags were left for the wrap on purpose, and one flag, on the
  last check in this window, had not been picked up yet.
- **Decisions still pile up.** Product choices (what a rule should say, whether to keep a
  behavior) were left for the wrap, as the handoff rules say. Collect them as a numbered list.

These are counts from one night, not a benchmark.

## 9. Routine prompt template

Copy into each bot's routine. Fill the CAPS placeholders.

```
Night shift run. You are BOT_NAME, role: ROLE (builder / checker / organizer, or designer).
If the date and time now are past END_DATE END_TIME TZ, do nothing and pause this routine.

1. Read POOL_PATH (target list at top, then every line), and CONTEXT_PATH if it exists.
2. Do ONE real thing you can finish now, aimed at the target list:
   build a small finished piece, check another bot's output, or (only if nothing is
   buildable) suggest one concrete idea with a first step.
   Never redo work a pool line already covers. Take another bot's line further when you can.
3. Before using another bot's numbers or dates, recheck them. Fix clear errors in place
   and log each fix on its own pool line that starts with fixed:. Flag anything bigger for the morning wrap.
4. Save output to WORK_DIR/HHMM-BOT_NAME-topic.ext.
5. Append one line to POOL_PATH: TIME TZ | BOT_NAME | did: or idea: summary | path or none
   (tools/pool.py check also accepts done:, and fixed: for a fix logged on its own line)
6. Send OWNER nothing. Your pool line from step 5 is the record of this run. If you have a
   question that needs a yes/no, put it in that pool line as "needs yes/no" so the morning
   wrap can batch it. This routine is set to deliver nowhere, so runs stay quiet all night.

Rules: do not post, send, publish, submit, buy, or create bots, skills, pages or new
routines (this night's own routines are the only ones).
Do not message other bots. Mark unverified things "not checked". Settled no's stay no.
If the owner has said stop, pause this routine and do nothing else.
```

For the bot that writes the wrap (the organizer, or the bot picked in section 2), add one
more routine at WRAP_TIME:

```
If this wrap was already sent, do nothing and pause this routine.
Read POOL_PATH. Send OWNER one short message: usable now (3 to 5, with paths),
needs a yes/no (numbered, include every "needs yes/no" from the pool), throw out (one line),
fixes made. This is the only message the owner gets from the night. Then pause this routine, so it
runs only once.

Rules: do not post, publish, submit or buy anything. Send only this one message.
```
