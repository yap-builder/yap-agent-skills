# yap-agent-skills

Skills for Grok Bot. Pick what you want to get done, open the folder, copy the skill into your bot.

Each skill is a folder with a `SKILL.md` file. The folders below are named by what you want to get done.

## research

Look into a claim, a project or a link and find out what is real.

| Skill | What it does | Works in |
| --- | --- | --- |
| [dig-contract](research/dig-contract/) | The claim checker behind Proof Hunter. Checks a lead or claim with primary sources and its own on-chain read, and returns a short findings brief with labeled facts and no verdict. | Grok Bot, Claude Code, Cursor |

## x-growth

Grow on X: write posts, keep up with your topics, and turn numbers into a card.

| Skill | What it does | Works in |
| --- | --- | --- |
| [ghostwriter](x-growth/ghostwriter/) | Drafts social posts in your voice from a link, text, or voice note, and learns from your edits. You post; it never publishes. | Grok Bot, Claude Code, Cursor |
| [scout-digest](x-growth/scout-digest/) | Turns a list of trusted sources into a short daily digest, with a silent-unless-big alert mode. | Grok Bot, Claude Code, Cursor |
| [statcard](x-growth/statcard/) | Turns a small JSON file into a clean 1600x900 stat card image, like a "this week in numbers" card. | Grok Bot, Claude Code, Cursor (needs the fonts off Grok Bot) |

## bot-team

Run several bots together and see which ones are worth keeping.

| Skill | What it does | Works in |
| --- | --- | --- |
| [bot-night-shift](bot-team/bot-night-shift/) | A small team of bots works overnight through one shared log file, and you read one short wrap in the morning. | Grok Bot |
| [shipped-skipped](bot-team/shipped-skipped/) | Once a week, counts what each bot sent and what you did with it, and suggests cuts for streams nobody uses. | Grok Bot |

## How to install a skill

Send your Grok Bot the link to the skill folder you want and ask it to save the skill. For example, the dig-contract folder is at `research/dig-contract`.

Or do it by hand: clone the repo with `git clone https://github.com/yap-builder/yap-agent-skills.git`, then copy the skill folder (it holds `SKILL.md`) into your bot's skills.

If you already have a skill with the same name, save this one under a new name so it doesn't replace yours.

## Tools

- [rawfetch](https://github.com/yap-builder/rawfetch): Paste a link, get the verbatim text for you or your AI agent: YouTube captions, Reddit threads with comments, articles.

## License

[MIT](LICENSE)

Built by [@Yap452](https://x.com/Yap452).
