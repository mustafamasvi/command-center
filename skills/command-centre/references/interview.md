# Setup interview

Ask at most 8 questions, in one or two batches, using tappable choices where the client offers them. Skip any question the connected tools already answer (their name, email and timezone usually come from the mail or calendar connector).

1. Which of these do you want? (multi-select: Today's meetings and prep, Follow-ups you owe and wait on, Evening meeting debrief, Email triage, Weekly wins and misses). Preselect the ones their connectors support.
2. When should it refresh on weekdays? Default morning 06:34, evening 17:45, late 21:52 in their timezone. Offer "Morning only" to save usage.
3. Your role in a few words (shapes the headline and value rules).
4. Triage only: Who must never be missed? (names or emails; becomes vip_senders)
5. Triage only: Which domains are clients or customers? (client_domains)
6. Triage only: Anything else that always matters or never matters? (value_rules, plain language)
7. Your 3 to 5 priorities this week, if you have them.
8. If two connectors cover the same thing: which is your work account?

## When a capability is missing

Do not stop. Build with the modules that work, then show one short block the person can forward to IT or their workspace admin:

> I would like to use Claude's <connector name> connector so my Command Centre can read my <mail / calendar / chat / tasks>. It needs read access to <scopes from the adapter's "Admin request" section>. It reads as me, sees only what I can see, and does not send or change anything. Please enable it for our Claude workspace or let me know what approval is needed.

Tell them to run "Add <module> to my Command Centre" once it is connected.

## Runtime checks before building

- Artifact tool present and its capabilities include db and sample. If db is missing, stop: the page cannot save anything. If sample is missing, build anyway; Process now is hidden and runs process drop-ins.
- Scheduled tasks available (a create trigger or scheduled task tool in the tool list). If not, build the page and tell the person to say "Refresh my Command Centre" each morning instead; that runs prompts/refresh.md once in morning mode.
- desktop capability listed: declare it so the page can offer Install as app. If it is not listed, publish without it.
