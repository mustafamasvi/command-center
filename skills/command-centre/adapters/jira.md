# Jira adapter
Status: community. Not yet tested end to end. Covers the tasks capability only.

## Detect
The Atlassian connector: tools for searching Jira issues with JQL and reading an issue.

## Capabilities
- **tasks**: JQL `assignee = currentUser() AND statusCategory != Done ORDER BY duedate ASC` for owed work; `reporter = currentUser() AND assignee != currentUser() AND statusCategory != Done` for waiting. Map summary to title, assignee or reporter to person, duedate to due, the issue's browse URL to link, source "Jira <key>". Close a follow-up when the issue reaches statusCategory Done, with closed_by "claude".
- **plate**: issues due today or on the next working day appear as agenda rows with flag "prep" only if the person asked for it in the interview.

## Links
https://<site>.atlassian.net/browse/<KEY-123>

## Known limits
- Keep issue follow-ups separate from mail asks: match on the issue key before creating a duplicate.

## Admin request
Connector: Atlassian (Claude directory). Read access to Jira issues the user can see. A site admin approves the app once.
