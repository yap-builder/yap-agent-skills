---
name: shipped-skipped
description: Use once a week to review what each bot sent the owner and what came of it, split into shipped, acted on, skipped, and suggested cuts, so streams nobody uses get slowed or cut.
---

# Shipped / skipped: the weekly bot review

Bots are cheap to add and easy to ignore. Once a week, read what every bot sent and what
the owner did with it. Keep what gets used, slow or cut what does not.

## 1. When to use it
- The owner runs 3 or more bots with scheduled digests, drafts, or reports.
- The owner says they miss messages, or a stream "feels like noise".
- Run it once a week at a fixed time. One report, no per-bot pings.

## 2. Read the week
For each bot, read its chat (or log) for the last 7 days. For every message the bot sent
on its own or delivered on request, record one item:

| Field | Values |
|---|---|
| bot | the bot's name |
| date | YYYY-MM-DD |
| kind | digest, alert, draft, dig, card, report, suggestion, other |
| title | a few words |
| outcome | see below |
| note | optional, what happened |

**Outcome**, judged from what the owner did next, in any chat or file:
- `shipped`: it went out into the world (posted, sent, published, merged, used with a client).
- `acted`: the owner used it but it did not go out on its own (replied with a follow-up,
  asked for a dig, edited it, picked an option, saved it to a list).
- `skipped`: no reaction, or the owner said no.

When unsure between acted and skipped, pick skipped. A thumbs-up reaction alone is skipped.
Do not guess shipped: only count it when there is a post, a send, or the owner said so.

## 3. Score each bot
- sent = items, acted = acted + shipped, shipped = shipped.
- Write it as `sent/acted/shipped`, for example `15/0/0`.
- **Suggested cuts** (rules of thumb, tune them to the owner):
  - 3 or more items and 0 acted: **cut or pause**.
  - acted under 25% of sent: **slow down** (fewer runs, or fold into another digest).
  - 10 or more items in the week and acted under 50%: **trim volume** (merge sends, shorter digest).
  - Otherwise: **keep**.
- A bot that only works on request (0 scheduled items) is never a cut candidate for volume.

## 4. Write the report
One short report, in this order:
1. **Shipped this week**: every shipped item, one line each with the bot.
2. **Acted on**: count per bot, and the 3 most useful items. `review.py` takes the first 3 acted
   items in file order, so list the most useful first.
3. **Skipped**: count per bot. No list of every skipped item.
4. **Suggested cuts**: one line per bot that is not "keep", with the number that triggered it.
   These are suggestions. The owner decides. Nothing is changed by the review.
5. **Scores**: a small table, bot then sent/acted/shipped.

`tools/review.py` builds this report from a JSON list of items, or from per-bot counts when the
week was already tallied (see `example/counts-week.json`). In counts mode, acted and shipped count
downstream actions and can be higher than sent: one digest can lead to several replies.
Shipped can never be higher than acted, because acted already includes shipped. `review.py`
checks the file first (lists, objects, whole numbers, on_request as a list of names) and exits 1
with one line per problem instead of a traceback.

## 5. Rules
- Read only. The review never changes a bot, a schedule, or a routine.
- Do not count the review itself, or the bot that writes it, as a cut candidate.
- Swap private names and handles before sharing a report outside the owner's own chats.
- Mark guesses: if an outcome could not be confirmed, put "not checked" in the note.
