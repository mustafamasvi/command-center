# Daily Command Centre for Claude

Your own private page that Claude rebuilds every working day from your mail, calendar, chat and tasks. Open it once in the morning and know what is on your plate, what you owe people, what you are waiting on, which emails need you today, and how the week is going.

Built by Mustafa Masvi and used daily.

## What you get

- **Today and tomorrow**: meetings with prep notes, clashes flagged, items due tomorrow pulled forward.
- **Email priorities**: every new email scored and sorted into act today, this week, FYI and ignore, with why it matters, the value at stake and a suggested next step. Mark Important or Not important and it learns your senders.
- **Follow-ups**: what you owe and what you wait on, found in mail, chat and meetings, kept open until a later message shows it is done.
- **Evening debrief**: Claude lists meetings with no notes and asks you for two lines each.
- **Drop in**: paste a meeting recap or add a task; Claude turns it into follow-ups.
- **Wins and misses**: a weekly scorecard against your own priorities.
- **Desktop app**: install the page as a Mac or Windows app with a badge and a menu bar count of urgent email.

## Requirements

| You need | Why |
| --- | --- |
| A paid Claude plan with Cowork or Claude Code | Runs setup and the scheduled refreshes |
| Your mail and calendar connector (Microsoft 365 or Google Workspace) | What the page is built from |
| Optional: Slack, Jira or another chat or task connector | More follow-ups and tasks |
| Artifacts with database support | The page saves your clicks |

Setup checks all of this and, for anything missing, writes the request to send your IT or workspace admin.

## Install

**Claude Desktop (Cowork):** Customize, Plugins, Add marketplace, paste `mustafamasvi/command-center`, then install Command Centre.

**Claude Code:**
```
/plugin marketplace add mustafamasvi/command-center
/plugin install command-centre@command-centre
```

**claude.ai chat, skill only:** download [`dist/command-centre-skill.zip`](dist/command-centre-skill.zip) and upload it in Customize, Skills. It has the same setup flow as the plugin.

Then say **Set up my Command Centre** or run `/cc-setup`. It takes about 15 minutes.

## The skill

The whole behaviour lives in one skill: [SKILL.md](plugins/command-centre/skills/command-centre/SKILL.md). It loads the setup interview, the refresh prompt, the data contract and the connector adapters from the folders beside it:

- [references/](plugins/command-centre/skills/command-centre/references): contract, capabilities, triage and interview rules
- [adapters/](plugins/command-centre/skills/command-centre/adapters): Microsoft 365, Google Workspace, Slack, Jira
- [prompts/](plugins/command-centre/skills/command-centre/prompts): refresh and page publish
- [assets/template.html](plugins/command-centre/skills/command-centre/assets/template.html): the page

## Commands

| Command | Does |
| --- | --- |
| /cc-setup | Interview, build your page, create your scheduled refreshes |
| /cc-refresh | Refresh now |
| /cc-add-module | Add or drop a module, change times, add VIPs |
| /cc-upgrade | Move your page to the latest template; your data stays |

## Supported tools

| Adapter | Status |
| --- | --- |
| Microsoft 365 (Outlook, Teams, SharePoint, OneDrive) | Tested |
| Google Workspace (Gmail, Calendar, Drive) | Beta |
| Slack | Community |
| Jira | Community |

Add your own: see `plugins/command-centre/skills/command-centre/adapters/ADAPTER_SPEC.md`.

## Privacy

Your page is private to you. Claude reads your tools as you, sees only what you can see, and never sends, moves or deletes anything. Every refresh writes only to your own page. Refreshes count toward your Claude plan's usage.

## License

MIT
