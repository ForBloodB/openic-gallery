import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from validate_gallery import ROOT, validate_all


class GalleryTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.report = self.root / 'reports' / 'my-report'
        self.report.mkdir(parents=True)
        self.meta = json.loads((ROOT / 'reports/isscc-2025-4-6-vref/meta.json').read_text(encoding='utf-8'))
        self.meta.update(slug='my-report', assets=[], coverImage='', figureCount=0)
        self.md = '不用指定开场白。\n\n## 这个结果值得相信吗？\n\n作者自由发挥。'

    def run_check(self, rebuild=True):
        (self.report / 'meta.json').write_text(json.dumps(self.meta), encoding='utf-8')
        (self.report / 'report.md').write_text(self.md, encoding='utf-8')
        with redirect_stderr(StringIO()) as errors, redirect_stdout(StringIO()):
            status = validate_all(rebuild, self.root)
        self.assertEqual(status, int(bool(errors.getvalue())))
        return errors.getvalue()

    def test_free_prose_and_index(self):
        self.assertEqual(self.run_check(), '')
        self.assertEqual(self.run_check(False), '')
        self.meta['title'] = 'A different story'
        self.assertIn('stale', self.run_check(False))

    def test_heading_inside_code_does_not_make_a_directory(self):
        self.md = '# Duplicate\n\n```md\n## Example\n```'
        errors = self.run_check()
        self.assertIn('H1', errors)
        self.assertIn('CONTENTS', errors)

    def test_header_contract_and_privacy(self):
        self.meta.update(doiUrl='', summaryNumbers=[], source='live_cli')
        self.md += '\n\n.subckt test\n'
        errors = self.run_check()
        for word in ('doiUrl', 'summaryNumbers', 'github_pr', 'netlist'):
            self.assertIn(word, errors)
        self.assertFalse((self.root / 'index.json').exists())

    def test_asset_list_and_count(self):
        self.md += '\n\n![Wave](./assets/wave.png)'
        errors = self.run_check()
        for word in ('figureCount', 'assets', 'missing local image'):
            self.assertIn(word, errors)
        self.meta.update(assets=['assets/wave.png'], figureCount=1)
        (self.report / 'assets').mkdir()
        (self.report / 'assets/wave.png').touch()
        self.assertEqual(self.run_check(), '')
        (self.report / 'assets/paper.pdf').touch()
        self.assertIn('paper.pdf', self.run_check())

    def test_template_is_not_a_submission(self):
        self.md = (ROOT / 'templates/example-report/report.md').read_text(encoding='utf-8')
        self.assertIn('placeholders', self.run_check())
