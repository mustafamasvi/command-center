# Email triage

Run on every mail sweep when `triage` is in modules.

1. Read mail.inbox since `cc/config.last_mail_sweep` (first run: the last 2 working days). Skip anything whose `msg_id` already exists in triage/.
2. Skip without a doc: newsletters and marketing (list-unsubscribe headers, noreply senders), automated alerts and notifications, calendar accept and decline responses, out-of-office replies, spam or junk folder items.
3. Score every remaining message, starting from 0:

| Signal | Points |
| --- | --- |
| Sender in vip_senders or manager_chain | +30 |
| Sender domain in client_domains | +20 |
| A direct question or request to the owner | +20 |
| A deadline within 2 working days, or an approval or decision asked | +20 |
| Owner is in To, not only Cc | +15 |
| Mentions revenue, a PO, an escalation, a renewal or a complaint | +15 |
| A thread the owner replied to that now waits on them (needs mail.sent) | +10 |
| sender_weights for this sender | -30 to +30 |
| Bulk send, or Cc with no ask of the owner | -25 |
| Any value_rules from setup | as written there |

Clamp to 0 to 100. Tiers: 70 and above "act today", 45 to 69 "this week", 20 to 44 "FYI", below 20 "ignore".

4. Pick one value: revenue, client, leadership, deadline, approval, people, or none.
5. Write `why` as the ask and the date in one line, for example "Asks you to approve the Q1 SOW by Thursday 3 Dec." Write `suggested_action` as a verb plus a few words: "Reply: confirm Thursday works", "Decide: approve or push back on scope", "Delegate to Priya: she owns the estimate", "Read before the 2 PM review", "Archive".
6. If the message has a real ask of the owner and a matching follow-up does not exist, create one (kind owed, source "Email", link to the message) and store its id in `followup_id`.
7. If the owner has already replied in mail.sent after the message arrived, set `handled: true, handled_by: "claude"`.
8. Never change `user_verdict`. The page writes it and the matching sender_weights.
9. Prune to 150 docs (oldest handled or ignored first). Update `last_mail_sweep` and `cc/status.triage_summary`.
