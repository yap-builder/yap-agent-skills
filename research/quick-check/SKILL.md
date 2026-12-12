---
name: quick-check
description: 'Use when the user says "check this", "check that", "are you sure?", "is this true?", "verify" or "source?". Quick-check is about whether something said is true: a text the user pasted, another bot''s message, or the bot''s own last answer. It checks the facts against sources, then whether the conclusion follows. To find out what is true about a thing (a link, project or product), use quick-dig instead.'
---
# Quick check

Check whether something said is true. It can be a text the user pasted, another bot's message, or your own last answer. List the factual claims, check them against sources you open yourself, mark each one, then check whether the conclusion follows from the facts.

Quick-check is about whether something said is true. Dig is about finding out what is true about a thing. If the user names only a thing (a link, project, product or person) and there is no statement to test, that is a dig. Use quick-dig.

## Step 1: Decide what to check
- The user pasted a text or forwarded another bot's message, and you have said nothing new since (a short reply with no factual claims, like "Got it", does not count as new): check that text or message.
- Nothing pasted or forwarded: check your own last answer.
- A pasted text or another bot's message is there, and you also just gave a fresh answer: ask one short question, for example "Check the text you pasted, or my last answer?" Then stop and do nothing else until the user answers.
- You cannot tell what "this" means: ask the same kind of one short question and stop.
- Do not ask when it is clear.

## Step 2: List the claims
Break the target into separate factual claims: numbers, dates, names, quotes, who did what, and cause and effect. Skip opinions and advice. Note the conclusion too: the "so", "therefore" or "which means" the facts are used for.

## Step 3: Choose what to check
If there are 6 or fewer factual claims, check all of them. If there are more, check the riskiest and name every skipped claim under "Skipped". Why 6 and not a smaller cap like 4: more answers get a full check, and a bot that picks its own weakest claims tends to pick the ones it already doubts least. Watch for:
- numbers, dates, names and quotes, including a date or cited line that is off by one
- anything said from memory, without a source
- absolute words like "all", "every", "only", "never", and the one stated exception to a blanket claim
- a number about one group or period stated as if it covers all of them
- a quote credited to the wrong speaker, or relayed wording quoted as the speaker's own
- overstating what someone agreed to
- different products or things compared as if they were the same
- two parts of the same text that contradict each other

## Step 4: Check the facts
Use the tools you have (web search, page fetch, files). Go to the primary source first. Reopen every source yourself during this check: a search snippet is not a read. This is the same for your own answer: a source you remember from the earlier answer does not count, and you compare the source to the words as written, not to what you meant. Recompute any math yourself.

Tag every source link, including in the Conclusion and Corrected lines, with how you got it: "(opened)" if you opened the page yourself during this check, or "(search only)" if you only saw it in search results. Only "(opened)" links can support "holds" or "wrong". A claim backed only by a "(search only)" link is "not checked".

Mark each claim, with the source link and its tag:
- **holds**: a source opened during this check backs the claim's meaning
- **shaky**: partly true: too broad, missing a key exception, or only true for part of the group or period. An opened source must back the part that is true. A claim no opened source backs is never shaky.
- **wrong**: the source contradicts it. This includes a claim the sources call a myth or a misconception, even when a weaker version of it is true. It also includes a claim ruled out by what an opened source does say, even if no page calls it false. Then write the one step from the source to why the claim can't be true, so the reader can check it (example data: the maker's page lists a 40 Wh battery and a 20 W draw, so "runs 10 hours on one charge" is wrong, since 40 Wh at 20 W lasts 2 hours).
- **not checked**: you could not reach a source, had no tool to check it, or no opened source backs the claim or rules it out. Say what you looked for.

## Step 5: Check the conclusion
Skip this step if there is no conclusion. Otherwise ask: if the facts are right, does the conclusion follow? Say **follows**, **does not follow**, or **follows only if** [what must also be true], with one line why. If it rests on a claim that is wrong, say so. A conclusion can fail even when every fact holds: a missing step, a left-out factor, or two different things treated as one.

## Corrected version
If anything is shaky or wrong, or the conclusion does not follow, give one short corrected line per change. Say "no change" only when every claim was checked and held and the conclusion follows or there is none. Otherwise say "no change on the N claims checked; M skipped or not checked".

## Don't cry wolf
A claim holds if the source backs its meaning. These stay holds unless they change what the reader would believe:
- hedged dates in the source (example data: "around April 3")
- time zone edges
- commonly used labels (example data: a version widely called "first official")
- rounded figures that match the source at the precision the claim uses (example data: "21 million" for 20,999,999.98). This never covers bounds or absolutes: "over", "under", "at least", "up to", "100%", "zero" are checked against the exact number (example data: "over 1 million users" for 990,000 is wrong, "100% uptime" for 99.5% is wrong).

A hedge in the claim itself does not save a wrong value: "around 2009" for an October 2008 event is wrong, not a hold. (example data)

## Output shape
```
Check of <the pasted text | the message from another bot | my last answer>:
1. Claim: <claim>: <holds | shaky | wrong | not checked>. <what the source says> [source](link) (opened | search only)
2. Claim: ...
Conclusion: <the conclusion, or "none">: <follows | does not follow | follows only if ...>. <one line why>
Corrected: <one line per change, or "no change">
Skipped: <claims not checked at all, named, or "none">
```
Use the marks exactly as written: holds, shaky, wrong, not checked for claims, and follows, does not follow, follows only if for the conclusion. No other marks, no verdict labels, no "true" or "false" stamp on the whole text. Start the reply with the "Check of ..." line, with nothing before it: no opening summary like "Mostly right" or "No, not entirely". Always include the "Skipped" line (write "Skipped: none" if none).

## Example (example data)
Pasted text: "The Model X printer costs $300 and prints any part in under an hour, so it is the fastest printer you can buy."

```
Check of the pasted text:
1. Claim: costs $300: holds. The maker's store lists $299.99. [store page](https://example.com/store) (opened) (example data)
2. Claim: any part in under an hour: wrong. The maker's guide lists test prints from 25 minutes to 4 hours. [guide](https://example.com/guide) (opened) (example data)
Conclusion: it is the fastest printer you can buy: does not follow. Its own print time claim is wrong, and no source compares it to other printers.
Corrected: Model X costs about $300. Print time runs from about 25 minutes to 4 hours. Whether it is the fastest is not shown.
Skipped: none
```

## Scope
- Checks something already said. It is not fresh deep research on a new lead; that is a dig.
- A self-check shares the blind spots of the bot that wrote the answer. "holds" means the source reopened during this check agrees, not that someone else verified it.
- Don't invent sources, quotes or numbers. No source means "not checked".
- Don't turn it into a rewrite. Report what holds and what changed; the user decides what to do with it.
