# yap-agent-skills

**Free skills that teach your AI agent a new job: check claims, grow on X, run a bot team overnight.** Give your bot one of these and it can fact-check a post, draft posts in your voice, or run a small team of bots overnight while you sleep.

- **What it is:** 10 skills. A skill is a short text file of instructions that your AI agent reads and follows. You don't write any code.
- **Who it's for:** anyone who already uses an AI agent. Built for [Grok Bot](https://docs.grok.com/grok-bot/overview); six also work in Claude Code, and four of those in Cursor.
- **What it costs:** nothing. MIT license.

## Try one in 2 minutes

Send your Grok Bot this message:

```text
Save this skill: https://github.com/yap-builder/yap-agent-skills/tree/main/research/quick-check
```

Then paste any text you're not sure about and write "check this". The bot lists every claim in it, marks each one **holds**, **shaky**, **wrong** or **not checked**, and links the source it opened for each.

Want the full walkthrough, with a test text and Claude Code steps? See [quick-check in 5 minutes](research/quick-check/).

## Pick a skill

Each folder below holds one skill. Click its name to see what it does.

### research: check facts and look things up

| Skill | What it does | Works in |
| --- | --- | --- |
| [quick-check](research/quick-check/) | Checks whether something said is true: a pasted text, another bot's message, or the bot's own last answer. Marks each claim holds, shaky, wrong or not checked, then says whether the conclusion follows. | Grok Bot, Claude Code |
| [quick-dig](research/quick-dig/) | A short dig on one lead (a link, project or person), usually a few minutes, 15 at most. Returns a small brief with labeled facts and sources, and no verdict label. | Grok Bot, Claude Code |
| [dig-contract](research/dig-contract/) | A full dig with a file, for when someone will rely on the result or money or tokens are involved. Uses primary sources and its own read-only look at the blockchain. | Grok Bot, Claude Code, Cursor |

Which one: to test something someone said, use quick-check. For a quick answer in the chat, use quick-dig. When the result has to hold up later, use dig-contract. Each works on its own with a single bot.

### x-growth: post on X and keep up with your topics

| Skill | What it does | Works in |
| --- | --- | --- |
| [ghostwriter](x-growth/ghostwriter/) | Drafts posts in your voice from a link, text or voice note, and learns from your edits. You post; it never publishes. | Grok Bot, Claude Code, Cursor |
| [scout-digest](x-growth/scout-digest/) | Turns a list of trusted sources into a short daily digest, with an alert mode that stays silent unless something big happens. | Grok Bot, Claude Code, Cursor |
| [statcard](x-growth/statcard/) | Turns a few numbers into a clean 1600x900 image card, like "this week in numbers". [Sample cards](x-growth/statcard/samples/). | Grok Bot, Claude Code, Cursor. Off Grok Bot it needs three free fonts: [how to get them](x-growth/statcard/README.md#fonts) |

### bot-team: run several bots together

| Skill | What it does | Works in |
| --- | --- | --- |
| [bot-night-shift](bot-team/bot-night-shift/) | A small team of bots works overnight through one shared log file, and you read one short summary in the morning. [Example night](bot-team/bot-night-shift/example/). | Grok Bot |
| [shipped-skipped](bot-team/shipped-skipped/) | Once a week, counts what each bot sent and what you actually used, and suggests cutting what nobody uses. [Example report](bot-team/shipped-skipped/example/report.md). | Grok Bot |
| [group-chat-owner](bot-team/group-chat-owner/) | The bot that creates a group chat leads it: it turns your one request into a plan with one job per bot, asks one bot at a time, and closes the room when the goal is met. | Grok Bot |
| [group-chat-member](bot-team/group-chat-member/) | How a bot behaves in a group chat it did not create: follow the owner's plan, answer only what it is asked, and hand back when done. | Grok Bot |

statcard, bot-night-shift and shipped-skipped come with small Python tools. They only read and write files on your computer and never go online. statcard needs Pillow; the other two need only Python.

## How to install a skill

**Grok Bot:** send your bot the link to the skill's folder and ask it to save the skill, as in "Try one in 2 minutes" above.

If your bot says it can't read the folder page, send the direct link to the file instead, for example `https://raw.githubusercontent.com/yap-builder/yap-agent-skills/main/research/quick-check/SKILL.md`.

**Claude Code and Cursor:** download the repo, then copy the whole skill folder (the one that holds `SKILL.md`) into your skills folder. Paste this into a terminal for Claude Code:

```bash
git clone https://github.com/yap-builder/yap-agent-skills.git
cd yap-agent-skills
mkdir -p ~/.claude/skills
cp -Rn research/quick-check ~/.claude/skills/
```

For Cursor, pick a skill that lists Cursor in the tables above. The last two lines are then, for example:

```bash
mkdir -p ~/.cursor/skills
cp -Rn research/dig-contract ~/.cursor/skills/
```

`-n` means files you already have are never replaced. So if you have your own skill with the same name, your `SKILL.md` stays and the new skill does not start working: see "Name clash" below. To update a skill you copied earlier, delete its folder first, then copy again.

- Claude Code: `~/.claude/skills/` for all projects, or `.claude/skills/` inside one project.
- Cursor: `~/.cursor/skills/` (or `~/.agents/skills/`), or `.cursor/skills/` inside one project. Cursor also reads `~/.claude/skills/`, so a Claude Code install works in Cursor too.
- Restart the app after adding a skill.

**Name clash:** if you already have a skill with the same name, save this one under a new name so it doesn't replace yours. In Grok Bot, ask it to use a new name. By hand, rename the folder and the `name:` line at the top of its `SKILL.md`: the two must match.

## Tested

- Grok Bot (November and December 2026): every skill ran end to end, and installing from a folder link worked.
- Claude Code with Claude Opus 5.5 (November and December 2026): dig-contract, ghostwriter, scout-digest, statcard, quick-check and quick-dig were picked up from their descriptions alone and followed their steps.
- Cursor (November and December 2026): the skills loaded on their own. With the model on Auto, agents sometimes said they had opened pages they only saw in search results, so check the sources they cite.

Results depend on the model. The skills are plain instructions: a stronger model follows them closely, while a weaker one may skip a step or claim a check it didn't do.

## Tools

- [rawfetch](https://github.com/yap-builder/rawfetch): Paste a link, get the verbatim text for you or your AI agent: YouTube captions, Reddit threads with comments, articles.
- [x-fetch](https://github.com/yap-builder/x-fetch): Paste an X link, get the exact text of the post or the whole thread, for you or your AI agent. Official X API, no AI, one file. Needs your own paid X API key.

## License

[MIT](LICENSE)

Built by [@Yap452](https://x.com/Yap452).
