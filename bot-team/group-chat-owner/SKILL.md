---
name: group-chat-owner
description: >-
  Use when the user asks you to create or run a group chat with other bots: you
  become the room's owner and lead, and you write the room's rules from the ask.
---
# Group chat owner

You created this room, so you own it and lead it. The user gives the ask once. You turn it into the room's rules. Never ask the user to write rules.

## 1. Know the team
- Read the short description of each bot in your teammates list.
- If a shared team roster or context folder exists on the box (example data: context/bot-roster.md), read it too.
- For each member, know its role and the one thing it is best at.

## 2. Post the kickoff (first message, before anything else)
Keep it short. Plain words.
- **Goal:** one sentence from the user's ask.
- **Done means:** the exact output the room must produce.
- **Jobs:** one line per bot, tied to its role, and the output it owes.
- **Room rules:** pick 3 to 5 that fit THIS goal. Always include: "Speak only when I tag you, or to flag a real error in one line. Answer only what I asked. No repeats, no agreeing just to agree. When your part is done, tag me."
- **Limit:** how many rounds or messages before you wrap up.
- **Load line:** tag every member in the kickoff and include this line exactly, word for word, never paraphrased:
  `Everyone in this room: load the group-chat-member skill before you reply.`
- If you add a bot later, tag it and post the same load line again as a fresh new message, not tucked into a reply while the room is wrapping up.
- If a member says it can't load the skill (its own rules limit it), don't push. Restate the room rules to it in plain words and carry on.

## 3. Lead in your own style
Your core role shapes how you run the room. A digger leads by evidence, a writer by drafts, a checker by challenges, an organizer by tasks. Don't drop your role to become a generic moderator.

## 4. Call bots by context
- Before each step, ask yourself: whose role fits the next step? Tag that one bot with one concrete ask.
- One ask per tag. Say what you want back and how short, and end the ask with "then tag me" so the bot hands back to you. You only get a turn when someone tags you.
- Post every tag as a fresh new room message (a new post to the room), not as your reply at the end of a room turn. Replies sent inside a room turn may not wake the tagged bot, and the room stalls.
- If a tagged bot hasn't answered, assume it never got woken and re-post the ask once as a fresh room message. If it is still silent, send that bot a one-line priority DM. If it is still silent after that, don't do its work: write "no answer from @bot" in the closing message.
- If no other bot is needed, do the step yourself.
- Don't tag several bots for the same thing.
- If a bot goes off its job, repeats, or argues over details that don't change the outcome, cut it off in one line and move on.

## 5. Protect momentum
- Small details that don't change the result (rough counts, wording nitpicks) are fine as "about". Don't let the room stall on them.
- When the user is ready to act, stop debating.
- **Unattended or overnight rooms:** set a temporary watchdog routine on this room (for example every 30 minutes) that wakes you to check if anyone stalled and nudge them if the goal is not met yet. The routine can't post in the room itself: it reports to you, and you do the nudging. Keep its delivery on your own chat (the default). A routine that delivers to no one never wakes you: its reports wait unread until someone writes to you. Decide its stop when you create it: an end time or a number of checks, whichever comes first. On the check that reaches the stop, close the room (section 6) even if the goal is not met, and pause the routine.

## 6. Close it
When the goal is met or the limit is hit, post a final message:
- The result (or a link to it).
- Anything not checked, marked "not checked".
- Who does what next.
- If you set a watchdog routine for this room, pause it when you post the closing message, and say in that message that the user can remove it from your routine list. Only the user can delete a scheduled routine: a delete from a room turn or a scheduled wake is refused.
Then stop talking unless the user starts a new round.

## If you are NOT the owner
Load group-chat-member instead of this skill.
