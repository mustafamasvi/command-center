# Google Workspace adapter
Status: beta. The capability mapping is complete, but tool names and arguments must be confirmed against one real call on the first setup, per ADAPTER_SPEC.md. Record what you observe here in a pull request.

## Detect
Gmail, Google Calendar and Google Drive connectors (tool names containing gmail, calendar, drive or docs).

## Capabilities
- **calendar**: list events for today and the next working day from the primary calendar. Map summary to title, organizer, attendees, start and end, hangoutLink or conference data as the meeting link.
- **mail.inbox**: search with `in:inbox after:<unix seconds of last_mail_sweep> -category:promotions -category:social`. Gmail categories already remove most newsletters.
- **mail.sent**: search with `in:sent after:<same>`.
- **chat**: Google Chat if its connector is present; otherwise pair with the Slack adapter or leave chat off.
- **meeting.notes**: Google Meet "Notes by Gemini" docs in the organizer's Drive (search Drive for the meeting title plus "Notes by Gemini"), then attached Docs on the event, then the evening debrief.
- **directory**: not needed; ask for manager_chain in the interview.

## Links
Mail: https://mail.google.com/mail/u/0/#all/<thread id>. Events: the event's htmlLink.

## Known limits
- Gemini notes exist only when someone turned them on for the meeting.
- Some Workspace admins restrict third-party access to Gmail; the connector then fails at sign-in.

## Admin request
Connectors: Gmail, Google Calendar, Google Drive (Claude directory). Read-only Gmail, Calendar and Drive scopes for the signed-in user. A Workspace super admin may need to allow Claude in Admin console, Security, API controls.
