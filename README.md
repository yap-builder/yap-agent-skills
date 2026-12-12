# yap-agent-skills

Skills for AI agents, built for [Grok Bot](https://docs.grok.com/grok-bot/overview). Most also work in Claude Code and Cursor: see the "Works in" column. Pick what you want to get done, open the folder, copy the skill into your agent.

Each skill is a folder with a `SKILL.md` file: plain instructions your agent reads. The folders below are named by what you want to get done.

## research

Look into a claim, a project or a link and find out what is real.

| Skill | What it does | Works in |
| --- | --- | --- |
| [dig-contract](research/dig-contract/) | Checks a claim with primary sources and its own read-only look at the blockchain, and returns a short findings brief with labeled facts and no verdict. | Grok Bot, Claude Code, Cursor |
| [quick-dig](research/quick-dig/) | A short dig on one lead, usually about a minute, 15 minutes at most, that returns a small findings brief with labeled facts, sources and no verdict label. | Grok Bot, Claude Code |
| [quick-check](research/quick-check/) | Checks whether something said is true: a pasted text, another bot's message, or the bot's own last answer. Checks each claim against fresh sources, then whether the conclusion follows. Marks each claim holds, shaky, wrong or not checked. | Grok Bot, Claude Code |

Which one to use: quick-dig when you need an answer in the chat now, to decide or draft. dig-contract when someone will rely on the result later, when money or tokens are involved, or when you want a full dig with a file. To check whether something said is true, use quick-check. Each one works on its own: any single bot can load it when it needs it, no team of bots required.

## x-growth

Grow on X: write posts, keep up with your topics, and turn numbers into a card.

| Skill | What it does | Works in |
| --- | --- | --- |
| [ghostwriter](x-growth/ghostwriter/) | Drafts social posts in your voice from a link, text, or voice note, and learns from your edits. You post; it never publishes. | Grok Bot, Claude Code, Cursor |
| [scout-digest](x-growth/scout-digest/) | Turns a list of trusted sources into a short daily digest, with a silent-unless-big alert mode. | Grok Bot, Claude Code, Cursor |
| [statcard](x-growth/statcard/) | Turns a small JSON file into a clean 1600x900 stat card image, like a "this week in numbers" card. [Sample cards](x-growth/statcard/samples/). | Grok Bot, Claude Code, Cursor. Off Grok Bot it needs three free fonts: [how to get them](x-growth/statcard/README.md#fonts) |

## bot-team

Run several bots together and see which ones are worth keeping.

| Skill | What it does | Works in |
| --- | --- | --- |
| [bot-night-shift](bot-team/bot-night-shift/) | A small team of bots works overnight through one shared log file, and you read one short wrap in the morning. [Example night](bot-team/bot-night-shift/example/). | Grok Bot |
| [shipped-skipped](bot-team/shipped-skipped/) | Once a week, counts what each bot sent and what you did with it, and suggests cuts for streams nobody uses. [Example report](bot-team/shipped-skipped/example/report.md). | Grok Bot |
| [group-chat-owner](bot-team/group-chat-owner/) | The bot you ask to create a group chat owns and leads the room: it turns your one ask into the room's kickoff (goal, done means, one job per bot, room rules, a limit), then tags one bot at a time with one concrete ask and posts a closing message when the goal is met. | Grok Bot |
| [group-chat-member](bot-team/group-chat-member/) | How a bot takes part in a group chat it did not create: read the owner's kickoff, answer what it is tagged for as its role, add something or stay quiet, and hand back to the owner when its part is done. | Grok Bot |

statcard, bot-night-shift and shipped-skipped come with small Python tools. They only read and write local files and make no network calls. statcard needs Pillow; the other two need only Python.

## How to install a skill

**Grok Bot:** send your bot the link to the skill folder you want and ask it to save the skill. For example, the dig-contract folder is at `research/dig-contract`.

If your bot says it can't read the folder page, send it the direct link to the file instead, for example `https://raw.githubusercontent.com/yap-builder/yap-agent-skills/main/research/dig-contract/SKILL.md`.

**Claude Code and Cursor:** clone the repo, then copy the skill folder (the one that holds `SKILL.md`) into your skills folder.

```bash
git clone https://github.com/yap-builder/yap-agent-skills.git
cd yap-agent-skills
mkdir -p ~/.claude/skills && cp -r research/dig-contract ~/.claude/skills/   # Claude Code
mkdir -p ~/.cursor/skills && cp -r research/dig-contract ~/.cursor/skills/   # Cursor
```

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
- [x-fetch](https://github.com/yap-builder/x-fetch): Paste an X link, get the exact text of the post or the whole thread, for you or your AI agent. Official X API, no AI, one file.

## License

[MIT](LICENSE)

Built by [@Yap452](https://x.com/Yap452).
