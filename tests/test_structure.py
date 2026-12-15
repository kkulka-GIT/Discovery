from pathlib import Path
import json
import unittest
from tools.check import ROOT, Page, check_link, validate_entry


class Guardrails(unittest.TestCase):
    def setUp(self):
        self.path = ROOT / 'discoveries/0001-universal-ai-business-onboarding'
        self.meta = json.loads((self.path / 'discovery.json').read_text(encoding='utf-8'))
        self.card = (self.path / 'README.md').read_text(encoding='utf-8')

    def test_valid(self):
        validate_entry(self.meta, self.card, self.path.name)

    def test_missing_section(self):
        with self.assertRaises(ValueError):
            validate_entry(self.meta, self.card.replace('## Ograniczenia', '## Inne'), self.path.name)

    def test_unknown_stage(self):
        with self.assertRaises(ValueError):
            validate_entry({**self.meta,'stage':'done'}, self.card, self.path.name)

    def test_no_evidence(self):
        with self.assertRaises(ValueError):
            validate_entry({**self.meta,'stage':'verified','evidence':[]}, self.card, self.path.name)

    def test_wrong_id(self):
        with self.assertRaises(ValueError):
            validate_entry(self.meta, self.card, '9999-copy')

    def test_bad_links(self):
        page = ROOT / 'docs/index.html'
        pages = {page:Page(page)}
        for link in ['#missing', '../no-file.md', '/wrong.css', 'javascript:void(0)',
                     'https://github.com/kkulka-GIT/Discovery/issues/new?template=no-form.yml']:
            with self.subTest(link=link), self.assertRaises(ValueError):
                check_link(page, link, pages)


if __name__ == '__main__':
    unittest.main()
