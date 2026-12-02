# Data contract

The page and every scheduled run read and write the same documents in the page's own db. The page holds no data in its source. Field names below are exact. Anything not listed is ignored by the page.

Document paths have an even number of segments (`followups/f12`). Ids use only letters, digits and `_ - . ~ : @ +`. Never use a connector's raw message id as a document id; store it in a field.

Any row may carry `sample: true`. The page shows it with a Sample chip. Setup seeds sample rows only on a template preview, never on a real person's page.

## cc/config (written by setup; runs read it first)

| Field | Type | Notes |
| --- | --- | --- |
| owner_name | string | Full name, shown in the header |
| owner_email | string | Used to tell "to me" from "cc me" |
| timezone | IANA string | For example Asia/Kolkata, Europe/Berlin |
| modules | string[] | Any of plate, followups, debrief, triage, weekly |
| schedule | {morning, evening, late} | Local times as "06:34"; empty string for a run that is off |
| sources | object | Capability to adapter mapping, see capabilities.md, for example {"mail.inbox": "m365", "chat": "slack"} |
| sources_label | string[] | Human names for the footer, for example ["Outlook", "Teams"] |
| priorities | string[] | This week's priorities |
| priorities_week | YYYY-MM-DD | Monday of the week the priorities belong to |
| vip_senders | string[] | Lowercase emails or domains |
| manager_chain | string[] | Lowercase emails |
| client_domains | string[] | Lowercase domains |
| value_rules | string[] | Extra plain-language rules from the interview |
| sender_weights | {email: number} | Learned, -30 to 30. The page writes it on Important and Not important |
| artifact_url | string | This page's link; runs use it to address the db |
| template_version | string | Template the page was last published from |
| last_run | ISO timestamp | |
| last_mail_sweep | ISO timestamp | Triage and follow-ups scan mail newer than this |
| folded_notes | string[] | notes/ ids already turned into follow-ups |

## cc/status (one doc, rewritten every run)

generated_at (ISO), generated_local (label in the owner's timezone, for example "Tue 1 Dec, 6:36 AM"), for_day, next_day (labels matching agenda day_label), headline (one or two sentences, the most useful thing today), meetings_for_day, meetings_next_day, open_owed, waiting, closed_week, week_label, priorities_set ("yes" or "no"), meeting_coverage (one line naming meetings with no notes), triage_summary (one line, for example "212 new emails, 6 act today, 14 this week").

## cc/agenda

`{rows: [...]}` for today and the next working day. Row: day (YYYY-MM-DD), day_label, start, end (local "09:30"), title, organizer, attendees (count or short list), flag ("conflict", "mandatory", "may be skipped", "client", "prep" or ""), note (prep line), client_facing ("yes" or "no").

## cc/weekly

`{rows: [...]}` for the current week. Row: kind ("win", "miss", "priority"), text, source, date, evidence. On the first run of a week, copy the doc to `cc/week_<YYYYMMDD of last Monday>` and start fresh.

## followups/<id>

id, kind ("owed" or "waiting"), status ("open", "waiting", "closed"), priority ("high", "med", "low"), title, person, source, first_seen, due, evidence, link (https only), confidence ("certain", "likely", "guess"), closed_on, closed_by ("you" or "claude"), user_updates [{at, text, seen}], created_by ("claude" or "you"), user_touched_at.

Claude ids are f1, f2, f3 (next free number). Page-created ids start with u.

## inbox/<auto id>

Drop-ins from the page: type ("meeting" or "update"), text, meeting, meeting_date, created_at, status ("new" or "processed"), result, processed_at (ISO), processed_by ("page" or "claude").

## notes/<YYYYMMDD>-<slug>

date, meeting, summary, decisions, action_items [{owner, task, due}], waiting_on [{person, what}], risks, source, raw (the text the owner pasted, page only), captured_at (ISO, page only), folded (bool), skipped (bool).

## triage/<id> (module: triage)

id format: `t<YYYYMMDDHHmm>-<slug>` where the time is when it was received (UTC) and slug is up to 24 lowercase letters and digits from the sender and subject. Fields: msg_id (the connector's own id, used to avoid duplicates), subject, from (lowercase email), from_name, received (ISO), tier ("act today", "this week", "FYI", "ignore"), score (0 to 100), value ("revenue", "client", "leadership", "deadline", "approval", "people", "none"), why (the ask and the date, one line), suggested_action (reply, decide, delegate to a named person, read, archive, with a few words), link (https), user_verdict ("important", "not important" or ""), verdict_at (ISO), handled (bool), handled_at (ISO), handled_by ("you" or "claude"), followup_id (if it created one).

Keep at most 150 triage docs: delete the oldest handled or ignored ones first.
