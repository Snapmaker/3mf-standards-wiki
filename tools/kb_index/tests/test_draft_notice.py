"""Tests for draft_notice.py.

Every page-level test builds a page from explicit bytes, runs the tool on it
and compares the result byte for byte.  Wording, placement and line endings
are all covered that way: the defects this tool had while it was written were
all about bytes (a page mixing CRLF and LF read as one line, a bare CR inside
a line, a quote block ending the file), and none of them shows through a
comparison that only reads text.

Test names read as situation, then expectation.  The notice texts are taken
from the real spec_meta.json, so the tests keep passing when the wording
changes and still exercise the Chinese labels and the full-width colon.

Run with:
  python -m unittest discover -s tools/kb_index/tests
"""

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

TOOLS_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS_DIR))

import draft_notice  # noqa: E402 - the tool imports its sibling build_index the same way

NOTICES = json.loads((TOOLS_DIR / 'spec_meta.json').read_text(encoding='utf-8'))['draft_notice']

KEY = 'wiki/settings/printer/motion_ability/k.md'
OVERVIEW = 'wiki/settings/printer/printer_overview.md'
SOFT = 'wiki/calibration/k.md'
PRESET = 'wiki/preset/p.md'

HEAD = ['# k', '', '> Location: Printer → Motion → Speed']
TAIL = ['', '---', '', '[Mode](../../../general_settings/option_mode.md): `Simple`.  ', '', 'Body.']
CRUMB = '← [Home](../home.md)'
OLD_LINE = b'> Documentation status: Draft (old wording)'


def quoted(rel):
    """The notice block of a page, as bytes."""
    return [line.encode('utf-8') for line in draft_notice.notice_block(rel, NOTICES)]


EN, ZH, SPEC = quoted(KEY), quoted(SOFT), quoted(PRESET)


def crlf(lines):
    return [(line.encode('utf-8'), b'\r\n') for line in lines]


def lf(lines):
    return [(line.encode('utf-8'), b'\n') for line in lines]


def render(pairs):
    return b''.join(line + ending for line, ending in pairs)


def plain(block, ending=b'\r\n'):
    return b''.join(line + ending for line in block)


def text(block):
    return '\n'.join(line.decode('utf-8') for line in block) + '\n'


IN_SYNC = render(crlf(HEAD + [''])) + plain(EN) + render(crlf(TAIL))


class PageCase(unittest.TestCase):
    """Writes pages into a scratch tree and runs sync_page() on them."""

    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.meta = {'specs': {}, 'page_families': {'wiki/calibration': {'status': 'draft'}}}
        self.notices = NOTICES

    def write(self, rel, data):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return path

    def text(self, rel):
        return (self.root / rel).read_bytes().decode('utf-8')

    def sync(self, rel, write=True):
        regex = draft_notice.notice_regex(self.notices)
        return draft_notice.sync_page(self.root / rel, rel, self.meta, self.notices, regex, write)

    def assert_synced(self, rel, before, after, change):
        """Check mode sees ``change`` without writing; a real run gives ``after``; a second run is a no-op."""
        self.write(rel, before)
        self.assertEqual(self.sync(rel, write=False), change)
        self.assertEqual(self.text(rel), before.decode('utf-8'), 'check mode wrote to the page')
        self.assertEqual(self.sync(rel), change)
        self.assertEqual(self.text(rel), after.decode('utf-8'))
        self.assertIsNone(self.sync(rel))
        self.assertEqual(self.text(rel), after.decode('utf-8'), 'a second run changed the page')

    def assert_refused(self, rel, before, message):
        self.write(rel, before)
        with self.assertRaisesRegex(SystemExit, message):
            self.sync(rel)
        self.assertEqual(self.text(rel), before.decode('utf-8'), 'a refused run changed the page')


class LineEndingsTest(PageCase):

    def test_crlf_page_in_sync_is_left_untouched(self):
        self.write(KEY, IN_SYNC)
        self.assertIsNone(self.sync(KEY))
        self.assertEqual(self.text(KEY), IN_SYNC.decode('utf-8'))

    def test_page_mixing_crlf_and_lf_in_sync_is_left_untouched(self):
        page = render(crlf(HEAD + [''])) + plain(EN) + render(crlf(TAIL[:-1])) + b'Body.\nBody2.\r\n'
        self.write(KEY, page)
        self.assertIsNone(self.sync(KEY))
        self.assertEqual(self.text(KEY), page.decode('utf-8'))

    def test_single_line_notice_becomes_an_alert_and_the_other_lines_keep_their_endings(self):
        before = (render(crlf(HEAD + [''])) + OLD_LINE + b'\r\n'
                  + render(crlf(TAIL[:-1])) + b'Body.\nBody2.\r\n')
        after = render(crlf(HEAD + [''])) + plain(EN) + render(crlf(TAIL[:-1])) + b'Body.\nBody2.\r\n'
        self.assert_synced(KEY, before, after, 'rewritten')

    def test_bare_cr_inside_the_location_line_is_preserved(self):
        location = HEAD[-1].encode('utf-8') + b'\r \xe2\x86\x92 E\r\n\r\n'   # "→ E" after a stray CR
        before = render(crlf(HEAD[:-1])) + location + OLD_LINE + b'\r\n' + render(crlf(TAIL))
        after = render(crlf(HEAD[:-1])) + location + plain(EN) + render(crlf(TAIL))
        self.assert_synced(KEY, before, after, 'rewritten')

    def test_lf_page_carrying_one_crlf_line_is_not_misread(self):
        """Regression: one CRLF line once made the tool split the whole page on CRLF."""
        before = render(lf(HEAD + [''])) + OLD_LINE + b'\r\n' + render(lf(TAIL))
        after = render(lf(HEAD + [''])) + plain(EN, b'\n') + render(lf(TAIL))
        self.assert_synced(KEY, before, after, 'rewritten')


class RefusalTest(PageCase):

    def test_two_status_labels_are_refused_and_the_page_is_left_untouched(self):
        page = IN_SYNC + EN[1].replace(b'Draft.', b'duplicate.') + b'\n'
        self.assert_refused(KEY, page, 'more than one status label')

    def test_notice_glued_to_a_foreign_quote_line_below_is_refused(self):
        page = render(crlf(HEAD + [''])) + plain(EN) + b'> someone else\'s note\r\n' + render(crlf(TAIL))
        self.assert_refused(KEY, page, 'glued to the quote block below')


class RepairTest(PageCase):

    def test_notice_glued_to_the_location_block_is_separated_again(self):
        """The promote subcommand of the key-page skill merges quote blocks; the tool undoes that."""
        before = render(crlf(HEAD + [line.decode('utf-8') for line in EN] + TAIL[:1])) + render(crlf(TAIL[1:]))
        self.assert_synced(KEY, before, IN_SYNC, 'rewritten')

    def test_notice_whose_body_line_was_deleted_is_restored(self):
        self.assert_synced(KEY, render(crlf(HEAD + [''])) + plain(EN[:2]) + render(crlf(TAIL)), IN_SYNC, 'rewritten')

    def test_missing_notice_is_inserted_before_the_rule(self):
        self.assert_synced(KEY, render(crlf(HEAD + TAIL)), IN_SYNC, 'inserted')

    def test_reworded_notice_is_rewritten_in_place(self):
        self.notices = dict(NOTICES, en=[NOTICES['en'][0] + ' Reworded.', 'New body.'])
        reworded = [line.encode('utf-8') for line in draft_notice.notice_block(KEY, self.notices)]
        after = render(crlf(HEAD + [''])) + plain(reworded) + render(crlf(TAIL))
        self.assert_synced(KEY, IN_SYNC, after, 'rewritten')


class RemovalTest(PageCase):

    def test_page_of_a_family_marked_reviewed_loses_the_notice_and_its_blank_line(self):
        self.meta['page_families']['wiki/calibration']['status'] = 'reviewed'
        clean = render(crlf(['# k', '', CRUMB] + ['', 'Text.']))
        before = render(crlf(['# k', '', CRUMB] + [''])) + plain(ZH) + render(crlf(['', 'Text.']))
        self.assert_synced(SOFT, before, clean, 'removed')

    def test_clean_page_of_a_family_marked_reviewed_is_left_alone(self):
        self.meta['page_families']['wiki/calibration']['status'] = 'reviewed'
        clean = render(crlf(['# k', '', CRUMB] + ['', 'Text.']))
        self.write(SOFT, clean)
        self.assertIsNone(self.sync(SOFT))
        self.assertEqual(self.text(SOFT), clean.decode('utf-8'))

    def test_specification_marked_reviewed_loses_the_notice_and_its_blank_line(self):
        self.meta['specs'][PRESET] = {'status': 'reviewed'}
        before = '# k\n' + CRUMB + '\n\n' + text(SPEC) + '\nText.\n'
        self.assert_synced(PRESET, before.encode('utf-8'), ('# k\n' + CRUMB + '\n\nText.\n').encode('utf-8'), 'removed')


class PlacementTest(PageCase):

    def test_notice_gets_its_own_paragraph_on_every_page_shape(self):
        cases = {
            'title only, no final newline': (KEY, '# k', '# k\n\n' + text(EN)),
            'title and a blank line': (KEY, '# k\n\n', '# k\n\n' + text(EN)),
            'text right below the title': (KEY, '# k\n\nText.\n', '# k\n\n' + text(EN) + '\nText.\n'),
            'text as the last line, no final newline': (KEY, '# k\nText', '# k\n\n' + text(EN) + '\nText'),
            'breadcrumb with no blank line after it': (SOFT, '# k\n' + CRUMB + '\nText.\n',
                                                       '# k\n' + CRUMB + '\n\n' + text(ZH) + 'Text.\n'),
            'quote block ending the file': (KEY, '# k\n\n> Location: A → B → C\n',
                                            '# k\n\n> Location: A → B → C\n\n' + text(EN)),
            'rule directly below the quote block': (KEY, '# k\n\n> Location: A → B → C\n---\n\n[Mode](x)\n',
                                                    '# k\n\n> Location: A → B → C\n\n' + text(EN) + '\n---\n\n[Mode](x)\n'),
            'unquoted continuation line, then the rule': (
                KEY, '# k\n\n> Location: Printer → Motion → Speed\n → E\n\n---\n\nBody.\n',
                '# k\n\n> Location: Printer → Motion → Speed\n → E\n\n' + text(EN) + '\n---\n\nBody.\n'),
            'no title line': (SOFT, 'Intro line.\n', 'Intro line.\n\n' + text(ZH)),
            'specification page': (PRESET, '# P\n' + CRUMB + '\n\nText.\n',
                                   '# P\n' + CRUMB + '\n\n' + text(SPEC) + '\nText.\n'),
            'overview: quote block, then a heading': (OVERVIEW, '# Overview\n\n> Line one.\n> Line two.\n\n## Group\n',
                                                      '# Overview\n\n> Line one.\n> Line two.\n\n' + text(EN) + '\n## Group\n'),
        }
        for shape, (rel, before, after) in cases.items():
            with self.subTest(shape=shape):
                self.assert_synced(rel, before.encode('utf-8'), after.encode('utf-8'), 'inserted')


class NoticeTextTest(unittest.TestCase):

    def test_page_location_selects_the_notice_text(self):
        for rel, lang in ((KEY, 'en'), (OVERVIEW, 'en'), (SOFT, 'zh'), (PRESET, 'spec')):
            with self.subTest(page=rel):
                self.assertEqual(draft_notice.notice_lines(rel, NOTICES), NOTICES[lang])

    def test_block_starts_with_the_alert_marker(self):
        self.assertEqual(draft_notice.notice_block(KEY, NOTICES)[:1], ['> ' + NOTICES['alert']])


class NoticeRegexTest(unittest.TestCase):

    def setUp(self):
        self.regex = draft_notice.notice_regex(NOTICES)

    def test_every_notice_title_is_matched_with_and_without_bold_markup(self):
        for lang in ('en', 'spec', 'zh'):
            title = NOTICES[lang][0]
            for line in ('> ' + title, '> ' + title.strip('*'), '> **' + title.strip('*') + '**'):
                with self.subTest(lang=lang, line=line):
                    self.assertRegex(line, self.regex)

    def test_marker_body_and_other_labels_are_not_matched(self):
        for line in ('> ' + NOTICES['alert'], '> ' + NOTICES['en'][1], 'text ' + NOTICES['zh'][0], '> **Other label: x**'):
            with self.subTest(line=line):
                self.assertIsNone(self.regex.match(line))


class RecordedStatusTest(unittest.TestCase):

    META = {'specs': {PRESET: {'status': 'draft'}},
            'page_families': {'wiki/calibration': {'status': 'draft'}}}

    def test_specification_page_takes_its_own_recorded_status(self):
        self.meta = dict(self.META, specs={PRESET: {'status': 'reviewed'}})
        self.assertEqual(draft_notice.recorded_status(PRESET, self.meta), 'reviewed')

    def test_page_family_takes_the_family_status(self):
        meta = dict(self.META, page_families={'wiki/calibration': {'status': 'reviewed'}})
        self.assertEqual(draft_notice.recorded_status(SOFT, meta), 'reviewed')

    def test_page_spec_meta_does_not_list_is_unreviewed(self):
        for rel in (KEY, OVERVIEW, 'wiki/home.md'):
            with self.subTest(page=rel):
                self.assertEqual(draft_notice.recorded_status(rel, self.META), draft_notice.build_index.UNREVIEWED_STATUS)


class PageTextTest(unittest.TestCase):
    """Page keeps every line next to the line ending it had."""

    def test_split_and_join_give_back_the_original_whatever_the_endings(self):
        endings = ['', '\n', '\r\n', '\r']
        for first in endings:
            for second in endings:
                for last in endings:
                    original = 'a' + first + 'b' + second + 'c' + last
                    with self.subTest(endings=(repr(first), repr(second), repr(last))):
                        self.assertEqual(draft_notice.Page(original).text(), original)

    def test_new_lines_take_the_ending_of_the_line_before_them(self):
        page = draft_notice.Page('a\r\nb\n')
        page.insert(2, ['x', 'y'])
        self.assertEqual(page.text(), 'a\r\nb\nx\ny\n')

    def test_lines_inserted_at_the_top_take_the_first_ending_of_the_page(self):
        page = draft_notice.Page('a\r\nb\n')
        page.insert(0, ['z'])
        self.assertEqual(page.text(), 'z\r\na\r\nb\n')

    def test_last_line_without_an_ending_gets_one_when_it_is_no_longer_last(self):
        page = draft_notice.Page('a\r\nb')
        page.insert(2, ['x'])
        self.assertEqual(page.text(), 'a\r\nb\r\nx\r\n')

    def test_delete_keeps_the_other_lines_and_their_endings(self):
        page = draft_notice.Page('a\r\nbb\nccc\r\n')
        page.delete(1, 2)
        self.assertEqual(page.text(), 'a\r\nccc\r\n')


class PagePathsTest(unittest.TestCase):

    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        root = Path(scratch.name).resolve()
        for rel in ('wiki/home.md', 'wiki/a.md', 'wiki/sub/b.md', 'notes.md'):
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            (root / rel).write_bytes(b'# x\n')
        patcher = mock.patch.object(draft_notice, 'WIKI', root / 'wiki')
        patcher.start()
        self.addCleanup(patcher.stop)
        self.root = root

    def test_wiki_pages_under_the_given_paths_are_listed_and_home_is_skipped(self):
        default = draft_notice.page_paths([])
        directory = draft_notice.page_paths([self.root / 'wiki' / 'sub'])
        single = draft_notice.page_paths([self.root / 'wiki' / 'a.md'])
        self.assertEqual([rel for _, rel in default], ['wiki/a.md', 'wiki/sub/b.md'])
        self.assertEqual([rel for _, rel in directory], ['wiki/sub/b.md'])
        self.assertEqual([rel for _, rel in single], ['wiki/a.md'])

    def test_a_file_outside_wiki_is_refused(self):
        with self.assertRaisesRegex(SystemExit, 'not a wiki page'):
            draft_notice.page_paths([self.root / 'notes.md'])

    def test_a_missing_path_is_refused(self):
        with self.assertRaisesRegex(SystemExit, 'no such path'):
            draft_notice.page_paths([self.root / 'nowhere'])


class CommandLineTest(unittest.TestCase):
    """main() as the CI step calls it, on a scratch tree."""

    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        root = Path(scratch.name).resolve()
        self.wiki = root / 'wiki'
        (self.wiki / 'calibration').mkdir(parents=True)
        self.page = self.wiki / 'calibration' / 'k.md'
        self.meta_path = root / 'spec_meta.json'
        self.write_meta()
        for name, value in (('WIKI', self.wiki), ('SPEC_META', self.meta_path)):
            patcher = mock.patch.object(draft_notice, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def write_meta(self, calibration='draft'):
        meta = {'specs': {}, 'page_families': {'wiki/calibration': {'status': calibration}}, 'draft_notice': NOTICES}
        self.meta_path.write_text(json.dumps(meta, ensure_ascii=False), encoding='utf-8')

    def run_tool(self, *argv):
        out = io.StringIO()
        with mock.patch.object(sys, 'argv', ['draft_notice.py', *argv]), contextlib.redirect_stdout(out):
            code = draft_notice.main()
        return code, out.getvalue()

    def test_check_reports_a_missing_notice_and_leaves_the_page_alone(self):
        self.page.write_bytes(b'# k\n\nText.\n')
        code, out = self.run_tool('--check')
        self.assertEqual(code, 1)
        self.assertIn('[FAIL] wiki/calibration/k.md: draft notice is missing', out)
        self.assertEqual(self.page.read_bytes(), b'# k\n\nText.\n')

    def test_sync_writes_the_notice_after_which_check_passes_and_sync_is_a_no_op(self):
        self.page.write_bytes(b'# k\n\nText.\n')
        code, out = self.run_tool()
        self.assertEqual(code, 0)
        self.assertIn('updated 1 page(s): inserted 1, rewritten 0, removed 0', out)
        self.assertEqual(self.page.read_bytes(), b'# k\n\n' + b'\n'.join(ZH) + b'\n\nText.\n')
        code, out = self.run_tool('--check')
        self.assertEqual(code, 0)
        self.assertIn('draft notices are in sync: 1 pages', out)
        code, out = self.run_tool()
        self.assertEqual(code, 0)
        self.assertIn('nothing to update: 1 pages', out)

    def test_check_reports_a_notice_on_a_page_whose_family_is_reviewed(self):
        self.page.write_bytes(b'# k\n\n' + b'\n'.join(ZH) + b'\n\nText.\n')
        self.write_meta(calibration='reviewed')
        code, out = self.run_tool('--check')
        self.assertEqual(code, 1)
        self.assertIn('draft notice present although the recorded status is not draft', out)

    def test_home_is_not_counted(self):
        (self.wiki / 'home.md').write_bytes(b'# Home\n')
        self.page.write_bytes(b'# k\n\nText.\n')
        code, out = self.run_tool('--check')
        self.assertEqual(code, 1)
        self.assertIn('checked 1 pages: 1 failure(s)', out)


if __name__ == '__main__':
    unittest.main()
