import re
import sys
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "plugins/command-centre/skills/command-centre"
PAGE_ONLY = {"new_items", "close_ids", "not_granted", "generated_ist"}


def page_script():
    """Return the inline script of the template page."""
    html = (SKILL / "assets/template.html").read_text()
    return re.findall(r"<script>(.*?)</script>", html, re.S)[0]


def page_fields():
    """Return every snake_case identifier the page script uses."""
    return set(re.findall(r"\b[a-z]+(?:_[a-z]+)+\b", page_script())) - PAGE_ONLY


def documented(text):
    """Return every snake_case identifier mentioned in a document."""
    return set(re.findall(r"\b[a-z]+(?:_[a-z]+)+\b", text))


class ContractTest(unittest.TestCase):
    def test_page_fields_are_in_contract(self):
        contract = documented((SKILL / "references/contract.md").read_text())
        missing = sorted(page_fields() - contract)
        self.assertEqual(missing, [], "page reads or writes fields missing from contract.md")

    def test_version_matches_everywhere(self):
        root = SKILL.parent.parent.parent.parent
        plugin = re.search(r'"version":\s*"([^"]+)"', (root / "plugins/command-centre/.claude-plugin/plugin.json").read_text())[1]
        market = re.search(r'"version":\s*"([^"]+)"', (root / ".claude-plugin/marketplace.json").read_text())[1]
        meta = re.search(r'cc-template-version"\s+content="([^"]+)"', (SKILL / "assets/template.html").read_text())[1]
        self.assertEqual({plugin, market, meta}, {plugin})


if __name__ == "__main__":
    sys.exit(unittest.main())
