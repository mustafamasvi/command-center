# Publishing the page

1. Copy ../assets/template.html to /mnt/user-data/outputs/command-centre.html (or the output folder of the current surface). Do not change it, except the <title> to "Command Centre: <first name>".
2. Call the Artifact tool's capabilities action. Declare `{"db": {}, "sample": {}}` and add `"desktop": {}` if desktop is listed. Never declare mcp or full access.
3. Publish with title "Command Centre: <first name>" and favicon 🧭. Never pass a url of someone else's artifact, and never pass a template's url: every person gets their own artifact.
4. Write cc/config with write_db (set), including artifact_url and template_version from the page's cc-template-version meta tag.
5. Do not seed sample rows on a real page. The first refresh fills it.
6. Tell the person: open the page; in the Claude desktop app use Install as app (or the page's own Install as app button) to get it in its own window with a badge for urgent email.

## Upgrading (cc-upgrade)

1. Read cc/config.artifact_url and template_version.
2. If the bundled template's version is newer, publish it with url set to artifact_url. Omit capabilities unless the new version needs a new one; then pass the full set.
3. Update cc/config.template_version. Data is untouched because it lives in the db, not the page.
4. If the scheduled task prompts changed between versions (see CHANGELOG.md), regenerate them from refresh.md and update each task, after asking the person.
