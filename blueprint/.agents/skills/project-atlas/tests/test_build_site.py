"""Behavioral checks for faithful and non-destructive atlas builds."""
import importlib.util
import json
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/build_site.py'
spec = importlib.util.spec_from_file_location('atlas_builder', SCRIPT)
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


class Extract(HTMLParser):
    def __init__(self):
        super().__init__()
        self.code = []; self.in_code = False; self.hrefs = []; self.ids = []; self.scripts = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'code': self.in_code = True
        if tag == 'script': self.scripts += 1
        if 'href' in a: self.hrefs.append(a['href'])
        if 'id' in a: self.ids.append(a['id'])
    def handle_endtag(self, tag):
        if tag == 'code': self.in_code = False
    def handle_data(self, data):
        if self.in_code: self.code.append(data)


class BuildTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / 'chapters').mkdir()
        self.pages = ['index.md', 'chapters/flow.md', 'manifest.md', 'coverage.md', 'findings.md']
        for name in self.pages:
            (self.root / name).write_text('# ' + Path(name).stem.title() + '\n\nFull explanation.\n')
        self.config()
    def config(self):
        (self.root / 'atlas.json').write_text(json.dumps({'title': 'Example <project>', 'snapshot': 'abc123 + local edits', 'pages': self.pages}))
    def build(self):
        return builder.build(self.root)
    def snapshot(self):
        return {str(p.relative_to(self.root)): p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
    def test_content_code_links_tables_and_rebuild(self):
        code = '<script>alert("x")</script>\nprint("<&>")\n'
        (self.root / 'chapters/flow.md').write_text('# Flow\n\n## Data flow\n\nDetailed **reasoning** with `inline()` and [coverage](../coverage.md#coverage).\n\n```html\n' + code + '```\n\n| Input | Result |\n| --- | --- |\n| A | B |\n\n## Data flow\n\nSecond explanation.\n')
        self.build()
        output = (self.root / 'site/chapters/flow.html').read_text()
        parsed = Extract(); parsed.feed(output)
        self.assertIn(code, ''.join(parsed.code))
        self.assertEqual(parsed.scripts, 0)
        self.assertIn('../coverage.html#coverage', parsed.hrefs)
        self.assertIn('data-flow-2', parsed.ids)
        self.assertIn('<table>', output)
        self.assertIn('Detailed <strong>reasoning</strong>', output)
        self.assertIn('Second explanation.', output)
        first = self.snapshot(); self.build(); self.assertEqual(first, self.snapshot())
    def test_invalid_fragment_leaves_previous_build_untouched(self):
        self.build()
        (self.root / 'index.md').write_text('# Index\n\n[Bad](chapters/flow.md#absent)\n')
        before = self.snapshot()
        with self.assertRaisesRegex(ValueError, 'fragment'):
            self.build()
        self.assertEqual(before, self.snapshot())
    def test_missing_link_and_unlisted_chapter_fail(self):
        (self.root / 'chapters/extra.md').write_text('# Extra\n')
        with self.assertRaisesRegex(ValueError, 'Unlisted'):
            self.build()
        (self.root / 'chapters/extra.md').unlink()
        (self.root / 'index.md').write_text('# Index\n\n[Missing](absent.md)\n')
        with self.assertRaisesRegex(ValueError, 'page'):
            self.build()
    def test_raw_html_and_unsupported_extensions_fail(self):
        for content in ['<script>alert(1)</script>', '```mermaid\ngraph TD; A-->B\n```', 'Text[^note]\n\n[^note]: footnote', '$$x^2$$', ':::note\nText\n:::']:
            with self.subTest(content=content):
                (self.root / 'index.md').write_text('# Index\n\n' + content + '\n')
                with self.assertRaises(ValueError): self.build()
                self.assertFalse((self.root / 'site').exists())
    def test_edited_output_and_unowned_destination_protected(self):
        self.build()
        (self.root / 'site/index.html').write_text('Hand edit')
        before = self.snapshot()
        with self.assertRaisesRegex(ValueError, 'Modified'):
            self.build()
        self.assertEqual(before, self.snapshot())
    def test_existing_site_without_ownership_refused(self):
        (self.root / 'site').mkdir()
        (self.root / 'site/index.html').write_text('Existing handbook')
        with self.assertRaisesRegex(ValueError, 'ownership'):
            self.build()
        self.assertEqual((self.root / 'site/index.html').read_text(), 'Existing handbook')
    def test_local_image_copied_and_external_images_refused(self):
        (self.root / 'assets').mkdir()
        (self.root / 'assets/map.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg"><title>Map</title></svg>')
        (self.root / 'chapters/flow.md').write_text('# Flow\n\n![Map](../assets/map.svg)\n')
        self.build()
        self.assertEqual((self.root / 'site/assets/map.svg').read_bytes(), (self.root / 'assets/map.svg').read_bytes())
        (self.root / 'chapters/flow.md').write_text('# Flow\n\n![Remote](https://example.invalid/map.svg)\n')
        with self.assertRaisesRegex(ValueError, 'image'):
            self.build()
    def test_stale_generated_page_removed_unrelated_file_preserved(self):
        self.build()
        (self.root / 'site/personal.txt').write_text('Keep')
        self.pages.remove('chapters/flow.md'); self.config()
        (self.root / 'chapters/flow.md').unlink()
        self.build()
        self.assertFalse((self.root / 'site/chapters/flow.html').exists())
        self.assertEqual((self.root / 'site/personal.txt').read_text(), 'Keep')
    def test_symlink_escape_refused(self):
        outside = self.root / 'outside.md'; outside.write_text('# Outside\n')
        (self.root / 'chapters/flow.md').unlink()
        (self.root / 'chapters/flow.md').symlink_to(outside)
        with self.assertRaisesRegex(ValueError, 'symlink'):
            self.build()
    def test_source_documents_unchanged(self):
        before = {p: (self.root / p).read_bytes() for p in self.pages}
        self.build()
        self.assertEqual(before, {p: (self.root / p).read_bytes() for p in self.pages})


if __name__ == '__main__':
    unittest.main()
