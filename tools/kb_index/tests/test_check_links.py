"""Tests for check_links.py.

Every page-level test writes a small tree of its own into a scratch
directory, points the module's path constants (ROOT, WIKI, EXTRA_FILES) at it
and compares the reported issues or the printed report byte for byte.  Nothing
here reads the real wiki, so the tests keep passing when wiki pages change and
can never report on the repository, let alone write into it.

Pages are always written with LF line endings whatever the platform uses, so
the expectations do not depend on the checkout's line-ending settings.

Test names read as situation, then expectation.  The tests that only feed
strings to github_slug() are pure unit tests; the tree-based ones add a few
files in a scratch directory, which is still local I/O of a few milliseconds.

Run with:
  python -m unittest discover -s tools/kb_index/tests
"""

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

TOOLS_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS_DIR))

import check_links  # noqa: E402 - the tool has to be importable from its directory

PNG = b'\x89PNG\r\n\x1a\n'

SLUG_CASES = {
    'words': ('Layer height', 'layer-height'),
    'punctuation is dropped': ('What is a .3mf file?', 'what-is-a-3mf-file'),
    'several spaces keep a hyphen each': ('A  B', 'a--b'),
    'tab counts as a space': ('A\tB', 'a-b'),
    'underscore and hyphen survive': ('sparse_infill_pattern-v2', 'sparse_infill_pattern-v2'),
    'cjk is kept': ('五层版本标识', '五层版本标识'),
    'number, space and cjk': ('3.3 嵌入名字段', '33-嵌入名字段'),
    'full-width punctuation is dropped': ('参数：概述', '参数概述'),
    'symbol between words leaves both hyphens': ('Speed > Acceleration', 'speed--acceleration'),
    'emoji is dropped': ('🚧 WIP', '-wip'),
    'link keeps its text': ('See [the spec](3mf_standard.md)', 'see-the-spec'),
    'code marks are removed': ('`required_nozzle_HRC` check', 'required_nozzle_hrc-check'),
    'emphasis marks are removed': ('**Bold** and *italic*', 'bold-and-italic'),
    'html tags are removed': ('a <b>bold</b> title', 'a-bold-title'),
    'outer whitespace is ignored': ('  Padded  ', 'padded'),
}

FENCED_PAGE = '''# Real

```python
# not a heading
## nor this one
```

## Also real
'''

UNCLOSED_FENCE_PAGE = '''# Real

```
## swallowed by the unclosed fence
'''

LINK_CASES = {
    'existing target': ('[x](b.md)', []),
    'missing target': ('[x](nope.md)', ['missing link target: nope.md']),
    'missing target in a subdirectory': ('[x](sub/nope.md)', ['missing link target: sub/nope.md']),
    'existing anchor in another page': ('[x](b.md#overview)', []),
    'missing anchor in another page': ('[x](b.md#nowhere)', ['missing anchor: b.md#nowhere']),
    'bare hash links to the page itself': ('[x](#)', []),
    'existing anchor of the page itself': ('# Own\n\n[x](#own)', []),
    'missing anchor of the page itself': ('[x](#absent)', ['missing anchor: #absent']),
    'target with an encoded space': ('[x](with%20space.md)', []),
    'target with encoded cjk characters': ('[x](%E5%8F%82%E6%95%B0.md)', []),
    'anchor with encoded characters': ('[x](b.md#%6Fverview)', []),
    'angle-bracketed target with spaces': ('[x](<with space.md>)', []),
    'link to a directory': ('[x](sub)', []),
    'link to a directory with a slash and an anchor': ('[x](sub/#x)', []),
    'target escaping the repository': ('[x](../../outside.md)', ['link escapes repository: ../../outside.md']),
    'encoded traversal escaping the repository': (
        '[x](..%2F..%2Foutside.md)', ['link escapes repository: ..%2F..%2Foutside.md']),
    'absolute path leaves the repository': ('[x](/wiki/b.md)', ['link escapes repository: /wiki/b.md']),
    'anchor of a non-markdown file is not checked': ('[x](data.txt#whatever)', []),
}

IMAGE_CASES = {
    'existing local image': ('![alt](images/a.png)', []),
    'extension is matched case-insensitively': ('![alt](images/Logo.PNG)', []),
    'missing image': ('![alt](images/missing.png)', ['missing image target: images/missing.png']),
    'external image': ('![alt](https://cdn.example.com/a.png)',
                      ['external image (must be local): https://cdn.example.com/a.png']),
    'protocol-relative image': ('![alt](//cdn.example.com/a.png)',
                                ['external image (must be local): //cdn.example.com/a.png']),
    'empty alt text': ('![](images/a.png)', ['image without alt text: images/a.png']),
    'blank alt text': ('![   ](images/a.png)', ['image without alt text: images/a.png']),
    'image with an unexpected extension': ('![alt](notes.txt)',
                                          ['image has unexpected extension: notes.txt']),
    'image path that is a directory': ('![alt](images/sub)', []),
}


class SlugTest(unittest.TestCase):
    """github_slug() on strings only."""

    def test_heading_text_becomes_a_lower_case_anchor(self):
        for name, (text, slug) in SLUG_CASES.items():
            with self.subTest(case=name):
                self.assertEqual(check_links.github_slug(text), slug)

    def test_heading_without_letters_or_digits_has_no_slug(self):
        for text in ('', '   ', '!!!', '???', '🚧'):
            with self.subTest(text=text):
                self.assertEqual(check_links.github_slug(text), '')


class ScratchTree(unittest.TestCase):
    """Points the module's path constants at a scratch tree."""

    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        # The temp directory may be reported as a short 8.3 name; resolve it, or
        # a resolved link target would not compare equal to ROOT any more.
        self.root = Path(scratch.name).resolve()
        self.wiki = self.root / 'wiki'
        self.extra_files = [self.root / 'README.md', self.root / 'AGENTS.md']
        constants = (('ROOT', self.root), ('WIKI', self.wiki), ('EXTRA_FILES', self.extra_files))
        for name, value in constants:
            patcher = mock.patch.object(check_links, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def write(self, rel, text):
        """Write text with LF line endings whatever the platform uses."""
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode('utf-8'))
        return path

    def write_bytes(self, rel, data):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return path

    def mkdir(self, rel):
        (self.root / rel).mkdir(parents=True, exist_ok=True)

    def issues(self, rel):
        """The issues of one page, with an empty heading cache."""
        return check_links.check_file(self.root / rel, {})


class HeadingsTest(ScratchTree):

    def test_headings_inside_fenced_code_are_ignored(self):
        path = self.write('wiki/a.md', FENCED_PAGE)
        self.assertEqual(check_links.headings(path), {'real', 'also-real'})

    def test_everything_after_an_unclosed_fence_is_ignored(self):
        path = self.write('wiki/a.md', UNCLOSED_FENCE_PAGE)
        self.assertEqual(check_links.headings(path), {'real'})

    def test_closing_hashes_are_removed_from_the_title(self):
        path = self.write('wiki/a.md', '## Title ##\n### Closed ###   \n## C# and F#\n')
        self.assertEqual(check_links.headings(path), {'title', 'closed', 'c-and-f'})

    def test_repeated_headings_get_a_numbered_suffix(self):
        path = self.write('wiki/a.md', '## Foo\n## foo\n## FOO\n## Bar\n')
        self.assertEqual(check_links.headings(path), {'foo', 'foo-1', 'foo-2', 'bar'})

    def test_heading_without_a_slug_takes_no_suffix(self):
        path = self.write('wiki/a.md', '## !!!\n## A\n## A\n')
        self.assertEqual(check_links.headings(path), {'a', 'a-1'})


class LinkResolutionTest(ScratchTree):

    def setUp(self):
        super().setUp()
        self.write('wiki/b.md', '# Top\n\n## Overview\n')
        self.write('wiki/with space.md', '# Spaced\n')
        self.write('wiki/参数.md', '# 参数\n')
        self.write('wiki/data.txt', 'data\n')
        self.mkdir('wiki/sub')

    def test_links_are_resolved_relative_to_the_page(self):
        for name, (page, expected) in LINK_CASES.items():
            with self.subTest(case=name):
                self.write('wiki/a.md', page + '\n')
                self.assertEqual(self.issues('wiki/a.md'), expected)

    def test_link_syntax_inside_code_is_not_checked(self):
        page = 'Use `[x](nope.md)`.\n\n```md\n[x](nope.md)\n```\n'
        self.write('wiki/a.md', page)
        self.assertEqual(self.issues('wiki/a.md'), [])

    def test_headings_of_a_target_are_read_once_per_run(self):
        self.write('wiki/a.md', '[x](b.md#top) [y](b.md#absent)\n')
        cache = {}
        self.assertEqual(check_links.check_file(self.root / 'wiki' / 'a.md', cache),
                         ['missing anchor: b.md#absent'])
        self.assertEqual(cache, {(self.root / 'wiki' / 'b.md'): {'top', 'overview'}})

    def test_external_links_are_ignored(self):
        urls = ('https://example.com/a.md#x', 'http://example.com', 'HTTPS://example.com/A.MD',
                'mailto:someone@example.com', '//example.com/x.md')
        for url in urls:
            with self.subTest(url=url):
                self.write('wiki/a.md', f'[x]({url})\n')
                self.assertEqual(self.issues('wiki/a.md'), [])


class ImageRuleTest(ScratchTree):

    def setUp(self):
        super().setUp()
        self.write_bytes('wiki/images/a.png', PNG)
        self.write_bytes('wiki/images/Logo.PNG', PNG)
        self.write('wiki/notes.txt', 'notes\n')
        self.mkdir('wiki/images/sub')

    def test_image_rules(self):
        for name, (page, expected) in IMAGE_CASES.items():
            with self.subTest(case=name):
                self.write('wiki/a.md', page + '\n')
                self.assertEqual(self.issues('wiki/a.md'), expected)

    def test_missing_image_without_alt_text_is_reported_for_both(self):
        self.write('wiki/a.md', '![](images/missing.png)\n')
        self.assertEqual(self.issues('wiki/a.md'),
                         ['image without alt text: images/missing.png',
                          'missing image target: images/missing.png'])

    def test_known_image_extensions_are_accepted(self):
        for extension in ('png', 'jpg', 'jpeg', 'gif', 'svg', 'webp', 'bmp', 'avif'):
            with self.subTest(extension=extension):
                self.write(f'wiki/images/a.{extension}', '')
                self.write('wiki/a.md', f'![alt](images/a.{extension})\n')
                self.assertEqual(self.issues('wiki/a.md'), [])

    def test_text_link_to_an_image_needs_no_alt_text(self):
        self.write('wiki/a.md', '[](images/a.png)\n')
        self.assertEqual(self.issues('wiki/a.md'), [])


class CommandLineTest(ScratchTree):
    """main() as the CI step calls it, on a scratch tree."""

    def run_tool(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = check_links.main()
        return code, out.getvalue()

    def test_clean_tree_exits_0_and_counts_every_scanned_file(self):
        self.write('wiki/home.md', '# Home\n\n[b](b.md)\n')
        self.write('wiki/b.md', '# B\n')
        self.write('README.md', '[home](wiki/home.md)\n')
        self.write('AGENTS.md', '# AGENTS\n')
        self.assertEqual(self.run_tool(), (0, 'checked 4 files: 0 failures\n'))

    def test_broken_tree_exits_1_and_lists_every_failure_before_the_summary(self):
        self.write('README.md', '[x](nope.md)\n')
        self.write('AGENTS.md', '# AGENTS\n')
        self.write('wiki/a.md', '[y](b.md#nowhere)\n\n![](pic.png)\n')
        self.write_bytes('wiki/pic.png', PNG)
        self.write('wiki/b.md', '# B\n')
        report = ('[FAIL] README.md: missing link target: nope.md\n'
                  '[FAIL] wiki/a.md: missing anchor: b.md#nowhere\n'
                  '[FAIL] wiki/a.md: image without alt text: pic.png\n'
                  'checked 4 files: 3 failure(s)\n')
        self.assertEqual(self.run_tool(), (1, report))

    def test_home_and_pages_in_subdirectories_are_scanned_and_absent_extra_files_not_counted(self):
        self.write('wiki/home.md', '# Home\n')
        self.write('wiki/sub/dir/deep.md', '[x](nope.md)\n')
        code, out = self.run_tool()
        self.assertEqual(code, 1)
        self.assertEqual(out, '[FAIL] wiki/sub/dir/deep.md: missing link target: nope.md\n'
                             'checked 2 files: 1 failure(s)\n')


if __name__ == '__main__':
    unittest.main()
