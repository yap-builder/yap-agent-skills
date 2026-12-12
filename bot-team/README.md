# bot-team

Run several bots together and see which ones are worth keeping.

- [bot-night-shift](bot-night-shift/): a small team of bots works overnight through one shared log file, and you read one short wrap in the morning.
- [shipped-skipped](shipped-skipped/): once a week, counts what each bot sent and what you did with it, and suggests cuts for streams nobody uses.
- [group-chat-owner](group-chat-owner/): the bot you ask to create a group chat owns and leads the room: it turns your one ask into the room's kickoff (goal, done means, one job per bot, room rules, a limit), then tags one bot at a time with one concrete ask and posts a closing message when the goal is met.
- [group-chat-member](group-chat-member/): how a bot takes part in a group chat it did not create: read the owner's kickoff, answer what it is tagged for as its role, add something or stay quiet, and hand back to the owner when its part is done.
