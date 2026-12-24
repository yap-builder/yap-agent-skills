# quick-check in 5 minutes

**quick-check makes your AI agent check a text claim by claim, open a source for each one, and tell you plainly what holds and what doesn't.** No setup, no code, no API keys. All it needs is an agent that can search the web.

Use it on a post before you share it, on another bot's answer, or on your own bot's last reply ("are you sure?").

## 1. Add the skill (1 minute)

**Grok Bot:** send your bot this message:

```text
Save this skill: https://github.com/yap-builder/yap-agent-skills/tree/main/research/quick-check
```

If it says it can't read the page, send this instead:

```text
Save this skill: https://raw.githubusercontent.com/yap-builder/yap-agent-skills/main/research/quick-check/SKILL.md
```

**Claude Code:** paste this into a terminal, then restart Claude Code:

```bash
git clone https://github.com/yap-builder/yap-agent-skills.git
mkdir -p ~/.claude/skills && cp -Rn yap-agent-skills/research/quick-check ~/.claude/skills/
```

`-n` keeps your files if you already have a skill named quick-check.

## 2. Give it something to check (1 minute)

Paste this test text into the chat, exactly as written, with "check this" on the first line:

```text
check this:
The Eiffel Tower was finished in 1889 for the Paris World's Fair. It is 330 meters tall, and it stayed the tallest structure in the world until 1950, so it held that record for more than 60 years.
```

The text mixes true and false on purpose, so you can see a claim that holds, one that's wrong, and a conclusion that doesn't follow.

## 3. Read the answer (3 minutes)

The reply starts with "Check of the pasted text:" and lists each claim with one mark and the source it opened:

- **holds:** an opened source backs it.
- **shaky:** partly true, too broad, or missing an exception.
- **wrong:** a source contradicts it, with the reason in one line.
- **not checked:** no source could confirm or rule it out.

For the test text you should see roughly this:

- finished in 1889 for the World's Fair: **holds**
- 330 meters tall: **holds**
- tallest structure until 1950: **wrong**, because New York skyscrapers passed it in 1930 and 1931 (the Chrysler Building, then the Empire State Building)
- the conclusion "more than 60 years": **does not follow**, because the record lasted about 41 or 42 years

Then a **Corrected** line with the fixed version, and a **Skipped** line naming any claim it did not check.

Each source link is tagged **(opened)** or **(search only)**. Only opened sources count. If you see "(search only)" next to a claim marked holds or wrong, the agent broke the rule: ask it to open the page.

## 4. Use it for real

Paste any post, article snippet or bot answer and write "check this", "is this true?" or "source?". To check your bot's own last answer, just write "are you sure?" with nothing pasted.

quick-check tests what someone **said**. To find out what is true about a **thing** (a link, project or person) with no statement to test, use [quick-dig](../quick-dig/) instead.

The full instructions the agent follows are in [SKILL.md](SKILL.md).
