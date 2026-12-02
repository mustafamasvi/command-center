# Capabilities: what each module needs

Modules never name a tool. They need capabilities. An adapter (in ../adapters/) says which tool calls provide each capability for one vendor. Setup records the chosen adapter per capability in `cc/config.sources`.

| Capability | What it means |
| --- | --- |
| calendar | The person's events for today and the next working day, with organizer, attendees and online meeting info |
| mail.inbox | New messages received since a time, with sender, to and cc, subject and body preview, and a web link |
| mail.sent | Messages the person sent since a time, to see what they promised and what they already answered |
| chat | Direct and group messages and channel posts mentioning or addressed to the person since a time |
| meeting.notes | Recaps, transcripts or notes for a past meeting (optional; the evening debrief covers the gap) |
| tasks | Issues or tasks assigned to or created by the person, with status and due date (optional) |
| directory | Look up a person's manager or title (optional, used to fill manager_chain) |

## Module requirements

| Module | Needs | Uses if present |
| --- | --- | --- |
| plate | calendar | tasks (items due tomorrow) |
| followups | mail.inbox, mail.sent | chat, meeting.notes, tasks |
| debrief | calendar | meeting.notes, chat |
| triage | mail.inbox | mail.sent (to spot threads waiting on them), directory |
| weekly | any one of the above | everything |

A module whose needs are not met is switched off. Setup tells the person which connector would switch it on and drafts the request to their IT or admin (see interview.md).

## Detecting connectors

Check the live tool list, not what the person says. Look for tools whose names or descriptions match an adapter's "Detect" section. If two adapters can provide the same capability (for example Outlook and Gmail both connected), ask which one is their work account.

If a connector is present but none of the adapters match it, use `ADAPTER_SPEC.md` to map it for this one setup, mark that capability `"<vendor>:untested"` in sources, and tell the person this source has not been tested.
