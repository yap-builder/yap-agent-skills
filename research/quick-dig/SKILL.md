---
name: quick-dig
description: 'Use when the user drops one lead (a link, project, product, person, or raise) and says "dig this", "quick dig", "what''s real here", or similar. Dig is about finding out what is true about a thing; quick-check is about whether something said is true. Short research dig on that one lead. Findings brief with sources, no verdict label.'
---
# Quick dig

A short dig on one lead, loaded mid-chat. Check a few sources and return a small findings brief. It is not a full investigation. Time limit: about 10 to 15 minutes total, including the quick look in step 2.

## Steps
1. **Restate the lead in one line.** Say what it is, or what the claim says.
2. **Quick look first.** Does the thing exist? Is the headline number or date real? If the core claim is false, or nothing exists to verify, stop. The stop note says what the claim said, what is actually true, and the sources. The stop note needs the primary source(s) only; independent sources are optional.
3. **Optional, private working: list 3 to 5 questions that decide it.** Only questions that would change what a reader believes. Skip it if the lead is simple.
4. **Check primary sources first.** Official site, docs, repo, filings, or the original post. Open the page yourself. A search snippet is not a read. Then check 2 to 3 independent sources. If sources conflict, say so. Write social handles as links: [@handle](https://x.com/handle).
5. **Sentiment, only if people are talking about it.** Do one quick search or X read to see if people are talking. If none, write "Sentiment: no discussion found". If they are, read several posts from both sides and weigh them by reach, not by one viral post.
6. **Money, funds, or tokens.** If any are involved, do a read-only check of the chain or protocol data, or say in one line why it was skipped.
7. **Label each fact by type.**
   - page: from a source page you opened
   - search only: seen only in a search result, the page was not opened. Use it instead of page whenever you did not open the page.
   - their measurement: someone else's number
   - my math: a number you recomputed. Redo sums and per-unit times quantity yourself.
   - my read: your own read of public data (a repo, a filing, a public ledger)
   A number or ranking the project or person states about itself (estimate, count, "most", "first", "largest") is "their measurement", even when read on their page. "page" is for plain facts that are not the source's claim about itself (a license, a release date, a feature list).
   Live numbers (follower counts, prices, stars) get the time read and its time zone.
8. **Self-challenge before writing.** Reread each fact and ask: did a source I opened say this, or am I guessing? Downgrade anything that fails.

## Output
Start the reply with the "Quick dig:" line, before anything else.
Findings brief. No verdict labels. Do not say Worth it, Watch, Skip, buy, or avoid. "not found" means you looked and nothing exists. "not checked" means you never looked.

```
Quick dig: <lead in one line>

Bottom line
<one or two plain sentences on what the evidence shows>

Facts
- <fact> (page) [source](link)
- <live number> (<label>, read <time> <time zone>) [source](link)
- Sentiment (if checked): <both sides, weighed by reach> [source](link)

What it depends on
- <what would change the picture>

Not found / not checked
- <item>: not found
- <item>: not checked
```

## Example (example data)
Lead: "Is the Northwind note app really open source and used by 2 million people?"

```
Quick dig: Northwind note app, said to be open source with 2 million users.

Bottom line
The source code is public under an MIT license. The "2 million users" figure appears only on the official site, with no date or method, and no independent count was found.

Facts
- The source code is public under an MIT license. (page) [repo](https://example.com/northwind) (example data)
- The repo has 1,200 stars. (my read, read 02:50 AM PT) [repo](https://example.com/northwind) (example data)
- The official site says "2 million users" but gives no date or method. (their measurement) [site](https://example.com/northwind/about) (example data)

What it depends on
- Whether "users" means accounts ever created, or people active now.

Not found / not checked
- An independent user count: not found. App store listings and filings were searched; none state a user number.
- Download counts over time: not checked.
```

## Scope
- One lead, not a full investigation. If it needs more, say under Not found / not checked what a deeper dig would check.
- Don't invent sources, quotes, or numbers.
- Never trade, sign, or move funds. Reads are read-only.
