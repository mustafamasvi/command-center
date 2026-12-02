# Command Centre repo: working rules

- This repo is a Claude plugin plus marketplace. One install path for Cowork and Claude Code: `.claude-plugin/marketplace.json` points to `plugins/command-centre`.
- `plugins/command-centre/skills/command-centre/references/contract.md` is the source of truth. The page (`assets/template.html`) and the refresh prompt (`prompts/refresh.md`) must match it field for field. Change all three together.
- Bump the version in `plugin.json`, `marketplace.json`, the `cc-template-version` meta tag in `template.html`, and `CHANGELOG.md` together.
- No em dashes anywhere. Short, specific, first person where it speaks for Mustafa.
- Never put real names, emails or data in the repo. Sample data uses Alex Rivera, Dana, Priya, Sam and example.com domains.
- Adapters: never guess a tool's argument names. Observe one real call first (see `adapters/ADAPTER_SPEC.md`).
- After any change to `template.html`, run `node --check` on its inline script (extract the script block and check it as in `tests/test_contract.py`'s `page_script`).
- `dist/` is built by `scripts/build-chat-skill.sh`. Rebuild it before a release.
