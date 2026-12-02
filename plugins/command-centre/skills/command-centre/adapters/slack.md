# Slack adapter
Status: community. Not yet tested end to end. Covers the chat capability only; pair it with a mail and calendar adapter.

## Detect
The Slack connector: tools for searching messages, reading channels and threads, and listing conversations.

## Capabilities
- **chat**: search messages since the last run that mention the owner (`<@their user id>`), are in their DMs or group DMs, or are replies in threads they posted in. Treat a question to the owner that has no reply from them as a candidate follow-up (owed). Treat the owner's "I'll" or "will do" as owed with the thread as evidence.

## Links
Use the message permalink the connector returns.

## Known limits
- Huddle notes and canvases depend on the workspace plan.
- Search may exclude private channels the connector was not added to.

## Admin request
Connector: Slack (Claude directory). Read scopes for the user's messages, channels they belong to, and search. A workspace admin approves the app once.
