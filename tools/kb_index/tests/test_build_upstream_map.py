"""Tests for build_upstream_map.py.

The fixtures copy the markup of the real upstream pages: CRLF line
endings, ``[Variable](built_in_placeholders_variables): `key`.`` lines,
two variable declarations on one line, an H5 under an H4, quoted mkdocs
nav values with spaces in their paths, and pages at the checkout root
while mkdocs.yml names ``docs_dir: docs``.

Nothing here writes into the repository.  Write and check modes run
against a temporary tree with the module path constants patched, so the
committed tools/kb_index/upstream_map.json is never written.  The two
network entry points are replaced for the whole module, so no test can
reach upstream even by accident.  The gap report is covered by its pure
helpers and one offline run.

Test names read as situation, then expectation.

Run with:
  python -m unittest discover -s tools/kb_index/tests
"""

import contextlib
import hashlib
import io
import json
import sys
import tempfile
import unittest
import urllib.parse
from pathlib import Path
from unittest import mock

TOOLS_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS_DIR))

import build_upstream_map as bum  # noqa: E402 - the tool imports its siblings the same way

NETWORK_GUARDS = []


def setUpModule():
    """No test in this module may reach upstream."""
    for name in ('fetch_text', 'fetch_source_commit'):
        guard = mock.patch.object(bum, name, side_effect=AssertionError('a test reached the network'))
        guard.start()
        NETWORK_GUARDS.append(guard)


def tearDownModule():
    for guard in NETWORK_GUARDS:
        guard.stop()
    NETWORK_GUARDS.clear()


BLOB = 'https://github.com/OrcaSlicer/OrcaSlicer_WIKI/blob/main/'
MOTION = 'printer_settings/motion ability/printer_motion_ability.md'
TEMPERATURES = 'material_settings/filament/material_temperatures.md'
LAYER = 'print_settings/quality/quality_settings_layer_height.md'

MKDOCS = '\n'.join([
    'site_name: OrcaSlicer Wiki',
    'docs_dir: docs',
    'nav:',
    '- Home: index.md',
    '- "Printer Settings":',
    '  - "Motion Ability": "' + MOTION + '"',
    '- "Material Settings":',
    '  - Filament:',
    '    - "Material Temperatures": ' + TEMPERATURES,
    '- "Print Settings":',
    '  - Quality:',
    '    - "Layer Height": ' + LAYER,
    'theme:',
    '  name: material',
]) + '\n'

MOTION_INTRO = ('# Motion Ability\n'
                '\n'
                'Settings related to the motion capabilities of the printer.\n'
                '\n'
                '- [Emit limits to G-code](#emit-limits-to-g-code)')
EMIT_TEXT = ('## Emit limits to G-code\n'
             '\n'
             '[Mode](option_mode): `Advanced`.\n'
             '[Variable](built_in_placeholders_variables): `emit_machine_limits_to_gcode`.\n'
             '[Type](option_type#boolean): `Boolean`.\n'
             'If enabled, the machine limits will be emitted to G-code file.')
RESONANCE_TEXT = '## Resonance Compensation\n\nResonance compensations reduce vibrations.'
AVOIDANCE_TEXT = ('### Resonance Avoidance\n'
                  '\n'
                  '[Mode](option_mode): `Advanced` [Variables](built_in_placeholders_variables): '
                  '`resonance_avoidance`, `min_resonance_avoidance_speed`.')
SHAPING_TEXT = ('#### Input Shaping Type\n'
                '\n'
                '[Variable](built_in_placeholders_variables): `input_shaping_type`.\n'
                '\n'
                '##### Default\n'
                '\n'
                '[Variable](built_in_placeholders_variables): `input_shaping_default`.')
SPEED_TEXT = ('## Speed limitation\n'
              '\n'
              '```\n'
              '[Variable]: `in_code`\n'
              '```\n'
              '\n'
              '[Variable](built_in_placeholders_variables): `speed_limit`.')
NOZZLE_TEXT = ('## Nozzle\n'
               '\n'
               '[Variable](built_in_placeholders_variables): `nozzle_temperature`, '
               '`nozzle_temperature_range_low`.')
HEIGHT_TEXT = '## Layer height\n\n[Variable](built_in_placeholders_variables): `layer_height`.'
FIRST_LAYER_TEXT = ('## First layer\n'
                    '\n'
                    '[Variable](built_in_placeholders_variables): `speed_limit`, `speed_limit`, '
                    '`layer_height`.')


def crlf(*lines):
    """Fixture page text with the CRLF line endings of the upstream pages."""
    return '\r\n'.join(lines) + '\r\n'


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def section(heading, anchor, level, vars, text):
    """The record parse_page() is expected to return for one section."""
    return {'heading': heading, 'anchor': anchor, 'level': level, 'vars': vars,
            'text': text, 'sha256': digest(text)}


def record(page, anchor, heading, section_vars, sha):
    """One section record of a key entry, in the shape build_map() emits."""
    return {'upstream_page': page, 'upstream_heading': heading, 'upstream_anchor': anchor,
            'section_vars': section_vars, 'section_sha256': sha,
            'source_url': BLOB + urllib.parse.quote(page, safe='/') + '#' + anchor}


def entry(key, page, anchor, heading, section_vars, sha, *more_sections):
    """A key entry as build_map() emits it; ``more_sections`` become its occurrences."""
    item = {'key': key, **record(page, anchor, heading, section_vars, sha)}
    if more_sections:
        item['occurrences'] = [record(*section) for section in more_sections]
    return item


def upstream_map(entries, **meta_changes):
    """A map whose bookkeeping meta is derived from the entries the way build_map() does."""
    records = [item for e in entries for item in [e] + e.get('occurrences', [])]
    meta = {
        'generated_at': '2026-01-01T00:00:00Z',
        'source_repo': 'https://github.com/OrcaSlicer/OrcaSlicer_WIKI',
        'source_ref': 'main',
        'source_commit': None,
        'upstream_pages': len({item['upstream_page'] for item in records}),
        'upstream_keys': len(entries),
        'mapped_keys': len(entries),
        'duplicate_keys': sum(1 for e in entries if 'occurrences' in e),
        'occurrence_policy': bum.OCCURRENCE_POLICY,
        'section_policy': bum.SECTION_POLICY,
        'section_hash_policy': bum.HASH_POLICY,
    }
    meta.update(meta_changes)
    return {'format_version': bum.FORMAT_VERSION, 'generated_by': bum.GENERATED_BY,
            'meta': meta, 'keys': entries}


# Written like the upstream page it mirrors; the text is split into the
# sections listed in MOTION_SECTIONS below.
MOTION_PAGE = crlf(
    '# Motion Ability',
    '',
    'Settings related to the motion capabilities of the printer.',
    '',
    '- [Emit limits to G-code](#emit-limits-to-g-code)',
    '',
    '## Emit limits to G-code',
    '',
    '[Mode](option_mode): `Advanced`.  ',
    '[Variable](built_in_placeholders_variables): `emit_machine_limits_to_gcode`.  ',
    '[Type](option_type#boolean): `Boolean`.  ',
    'If enabled, the machine limits will be emitted to G-code file.',
    '',
    '## Resonance Compensation',
    '',
    'Resonance compensations reduce vibrations.',
    '',
    '### Resonance Avoidance',
    '',
    '[Mode](option_mode): `Advanced` [Variables](built_in_placeholders_variables): '
    '`resonance_avoidance`, `min_resonance_avoidance_speed`.',
    '',
    '#### Input Shaping Type',
    '',
    '[Variable](built_in_placeholders_variables): `input_shaping_type`.',
    '',
    '##### Default',
    '',
    '[Variable](built_in_placeholders_variables): `input_shaping_default`.',
    '',
    '## Speed limitation',
    '',
    '```',
    '[Variable]: `in_code`',
    '```',
    '',
    '[Variable](built_in_placeholders_variables): `speed_limit`.',
)
MOTION_SECTIONS = {
    'motion-ability': section('Motion Ability', 'motion-ability', 1, [], MOTION_INTRO),
    'emit-limits-to-g-code': section('Emit limits to G-code', 'emit-limits-to-g-code', 2,
                                     ['emit_machine_limits_to_gcode'], EMIT_TEXT),
    'resonance-compensation': section('Resonance Compensation', 'resonance-compensation', 2,
                                      [], RESONANCE_TEXT),
    'resonance-avoidance': section('Resonance Avoidance', 'resonance-avoidance', 3,
                                   ['resonance_avoidance', 'min_resonance_avoidance_speed'],
                                   AVOIDANCE_TEXT),
    'input-shaping-type': section('Input Shaping Type', 'input-shaping-type', 4,
                                  ['input_shaping_type', 'input_shaping_default'], SHAPING_TEXT),
    'speed-limitation': section('Speed limitation', 'speed-limitation', 2, ['speed_limit'], SPEED_TEXT),
}
MOTION_OCCURRENCES = [
    ('emit_machine_limits_to_gcode', 'emit-limits-to-g-code'),
    ('resonance_avoidance', 'resonance-avoidance'),
    ('min_resonance_avoidance_speed', 'resonance-avoidance'),
    ('input_shaping_type', 'input-shaping-type'),
    ('input_shaping_default', 'input-shaping-type'),
    ('speed_limit', 'speed-limitation'),
]
TEMPERATURES_PAGE = crlf(
    '# Material Temperatures',
    '',
    '## Nozzle',
    '',
    '[Variable](built_in_placeholders_variables): `nozzle_temperature`, `nozzle_temperature_range_low`.',
)
LAYER_PAGE = crlf(
    '# Layer Height',
    '',
    '## Layer height',
    '',
    '[Variable](built_in_placeholders_variables): `layer_height`.',
    '',
    '## First layer',
    '',
    '[Variable](built_in_placeholders_variables): `speed_limit`, `speed_limit`, `layer_height`.',
)
ALL_KEYS = [
    'emit_machine_limits_to_gcode', 'input_shaping_default', 'input_shaping_type', 'layer_height',
    'min_resonance_avoidance_speed', 'nozzle_temperature', 'nozzle_temperature_range_low',
    'resonance_avoidance', 'speed_limit',
]

# A compact page for the attribution rules: variables before the H1, between
# the H1 and the first H2, repeated in one section, under an H5, and after a
# repeated heading.
ATTRIBUTION_PAGE = [
    'Intro before the title.',
    '[Variable]: `before_h1`',
    '# Title ##',
    '[Variables]: `top_a`, `top_b`',
    '## Speed',
    '',
    '[Variable]: `speed_a`',
    '[Variable]: `speed_a`, `speed_b`',
    '',
    '### Acceleration',
    '[Variable]: `accel_a`',
    '##### Fine',
    '[Variable]: `fine_a`',
    '## Speed',
    '[Variable]: `speed_c`',
]

X, Y = 'print_settings/x.md', 'printer_settings/y.md'
SHA_OLD, SHA_NEW = '1' * 64, '2' * 64


class ScratchTreeCase(unittest.TestCase):
    """Writes fixtures into a temporary tree that disappears with the test."""

    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name).resolve()

    def write(self, path, data):
        path = Path(path)
        if not path.is_absolute():
            path = self.root / path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data if isinstance(data, bytes) else data.encode('utf-8'))
        return path

    def patch_paths(self, **paths):
        """Point module path constants at the scratch tree for the duration of the test."""
        for name, value in paths.items():
            patcher = mock.patch.object(bum, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)


class NavParsingTest(unittest.TestCase):

    def test_settings_pages_are_kept_in_nav_order_and_other_pages_are_skipped(self):
        self.assertEqual(bum.parse_nav(MKDOCS), [MOTION, TEMPERATURES, LAYER])

    def test_a_repeated_nav_entry_is_kept_once_at_its_first_position(self):
        again = '    - "Layer Height": ' + LAYER + '\n'
        mkdocs = MKDOCS.replace(again, again + '    - "Motion again": ' + MOTION + '\n')
        self.assertEqual(bum.parse_nav(mkdocs), [MOTION, TEMPERATURES, LAYER])

    def test_nav_ends_at_the_next_top_level_key(self):
        mkdocs = MKDOCS.replace('theme:\n  name: material\n',
                                'theme:\n  name: material\n  - "Not nav": ' + MOTION + '\n')
        self.assertEqual(bum.parse_nav(mkdocs), [MOTION, TEMPERATURES, LAYER])

    def test_blank_and_comment_lines_inside_the_nav_are_skipped_and_nav_may_carry_a_comment(self):
        mkdocs = MKDOCS.replace('nav:\n', 'nav: # generated\n\n# a comment\n')
        mkdocs = mkdocs.replace('  - Filament:\n', '  - Filament:\n\n    # another comment\n')
        self.assertEqual(bum.parse_nav(mkdocs), [MOTION, TEMPERATURES, LAYER])

    def test_a_missing_nav_or_a_nav_without_settings_pages_is_refused(self):
        cases = {
            'no nav key': (MKDOCS.replace('nav:', 'pages:'), 'mkdocs.yml has no nav: section'),
            'nav without settings pages': ('nav:\n- Home: index.md\n',
                                           'no printer/material/print settings pages found in nav'),
        }
        for name, (mkdocs, message) in cases.items():
            with self.subTest(case=name):
                with self.assertRaises(bum.UpstreamError) as caught:
                    bum.parse_nav(mkdocs)
                self.assertEqual(str(caught.exception), message)


class NavItemTest(unittest.TestCase):

    def test_title_and_value_are_split_at_the_first_colon_outside_quotes(self):
        cases = [
            ('- "Mixed Nozzle Sizes": guides/mixed_nozzle_sizes.md',
             ('Mixed Nozzle Sizes', 'guides/mixed_nozzle_sizes.md')),
            ('  - "Motion Ability": "' + MOTION + '"', ('Motion Ability', MOTION)),
            ('  - Retraction: printer_settings/extruder/printer_extruder_retraction.md',
             ('Retraction', 'printer_settings/extruder/printer_extruder_retraction.md')),
            ('- "T: u": v.md  ', ('T: u', 'v.md')),
            ('- T: "x: y.md"', ('T', 'x: y.md')),
            ('- T: v.md # why', ('T', 'v.md')),
            ("- 'It''s': x.md", ("It's", 'x.md')),
        ]
        for line, expected in cases:
            with self.subTest(line=line):
                self.assertEqual(bum.split_nav_item(line), expected)

    def test_lines_that_are_not_an_item_with_a_value_give_nothing(self):
        for line in ('nav:', '- Home', '  - Multimaterial', '-', '', '   ', 'site_name: Wiki'):
            with self.subTest(line=line):
                self.assertIsNone(bum.split_nav_item(line))

    def test_yaml_scalars_are_unquoted_and_lose_unquoted_comments(self):
        cases = [
            (' docs ', 'docs'),
            ('docs # the folder', 'docs'),
            ('a # b # c', 'a'),
            ('#x', '#x'),
            ('"a: b"', 'a: b'),
            ('"a\\tb"', 'a\tb'),
            ('"a # b"', 'a # b'),
            ("'it''s'", "it's"),
            ('', ''),
        ]
        for value, expected in cases:
            with self.subTest(value=value):
                self.assertEqual(bum.yaml_scalar(value), expected)

    def test_only_plain_markdown_paths_below_the_three_settings_folders_pass(self):
        for path in (MOTION, TEMPERATURES, LAYER, 'printer_settings/./a.md'):
            with self.subTest(path=path):
                self.assertTrue(bum.safe_settings_path(path))
        for path in ('', None, 'guides/index/a.md', 'printer_settings/a.txt', 'printer_settings/a.md#x',
                     '/printer_settings/a.md', 'printer_settings/../a.md', 'printer_settings/a/../../b.md',
                     'printer_settings\\a.md', 'printer_settings/a\x00b.md', 'PRINTER_SETTINGS/a.md',
                     'printer_settings.md', 'xprinter_settings/a.md'):
            with self.subTest(path=path):
                self.assertFalse(bum.safe_settings_path(path))

    def test_docs_dir_is_read_only_when_it_is_a_safe_relative_folder(self):
        cases = [
            ('docs_dir: docs\n', 'docs'),
            ('docs_dir: "docs"\n', 'docs'),
            ('docs_dir:  site  # built elsewhere\n', 'site'),
            ('docs_dir: .\n', None),
            ('docs_dir: /var/www\n', None),
            ('docs_dir: C:\\www\n', None),
            ('docs_dir: ../www\n', None),
            ('site_name: Wiki\n', None),
        ]
        for line, expected in cases:
            with self.subTest(line=line):
                self.assertEqual(bum.parse_docs_dir(line), expected)


class HeadingTest(unittest.TestCase):

    def test_heading_markup_is_stripped_to_readable_text(self):
        cases = [
            ('**Speed**', 'Speed'),
            ('[Link](x.md)', 'Link'),
            ('![flag](a.png) Title', 'Title'),
            ('<b>Bold</b> text', 'Bold text'),
            ('`code` and *em*', 'code and em'),
            (' Mixed **forms** ', 'Mixed forms'),
            ('Emit limits to G-code', 'Emit limits to G-code'),
            ('A &amp; B', 'A &amp; B'),
        ]
        for text, expected in cases:
            with self.subTest(heading=text):
                self.assertEqual(bum.clean_heading(text), expected)

    def test_closing_hashes_and_explicit_ids_are_split_from_the_heading(self):
        cases = [
            ('Speed ##', ('Speed', None)),
            ('Speed   ', ('Speed', None)),
            ('Speed {#fast}', ('Speed', 'fast')),
            ('{#only-id}', ('', 'only-id')),
            ('Speed {#  }', ('Speed', None)),
            ('**Bold** {#b}', ('Bold', 'b')),
        ]
        for text, expected in cases:
            with self.subTest(heading=text):
                self.assertEqual(bum.split_heading(text), expected)

    def test_slugs_are_lower_case_kebab_case_keeping_word_characters_and_hyphens(self):
        cases = [
            ('Emit limits to G-code', 'emit-limits-to-g-code'),
            ('Use 3rd-party Print Host', 'use-3rd-party-print-host'),
            ('Tool 1 Position', 'tool-1-position'),
            ('Speed & Feed', 'speed--feed'),
            ('2.4.0 Settings', '240-settings'),
            ('Print_Speed', 'print_speed'),
            ('Prüfung', 'prüfung'),
            ('Nozzle “Diameter”', 'nozzle-diameter'),
            ('C++', 'c'),
            ('a  b', 'a--b'),
            ('  Speed  ', 'speed'),
            ('', ''),
        ]
        for text, expected in cases:
            with self.subTest(heading=text):
                self.assertEqual(bum.slugify(text), expected)

    def test_repeated_slugs_get_a_numbered_suffix_without_touching_other_headings(self):
        seen = {}
        slugs = [bum.unique_slug(slug, seen) for slug in ('speed', 'speed', 'speed', 'accel', 'speed')]
        self.assertEqual(slugs, ['speed', 'speed-1', 'speed-2', 'accel', 'speed-3'])
        self.assertEqual(bum.unique_slug('', {}), '')


class VariableLineTest(unittest.TestCase):

    def test_variable_lines_yield_their_backticked_keys_in_order(self):
        cases = [
            ('[Variable](built_in_placeholders_variables): `emit_machine_limits_to_gcode`.  ',
             ['emit_machine_limits_to_gcode']),
            ('[Variables](built_in_placeholders_variables): `resonance_avoidance`, '
             '`min_resonance_avoidance_speed`.',
             ['resonance_avoidance', 'min_resonance_avoidance_speed']),
            ('[Variable]: `layer_height`', ['layer_height']),
            ('`Advanced` [Variable](option_mode): `a` '
             '[Variables](built_in_placeholders_variables): `b`, `c`', ['a', 'b', 'c']),
            ('[Variable](x): `filament_diameter[extruder_idx]`', ['filament_diameter']),
            ('[Variable](x): `filament_diameter [extruder_idx]`', ['filament_diameter']),
            ('  [Variables] (x): `a`, `b`', ['a', 'b']),
            ('[Variable](x): `a b`, `c.d`, `e-f`, `1x`, `_x`', ['c.d', 'e-f', '1x', '_x']),
        ]
        for line, expected in cases:
            with self.subTest(line=line):
                self.assertEqual(bum.parse_variable_keys(line), expected)

    def test_lines_that_are_not_variable_declarations_yield_nothing(self):
        for line in ('[Type](option_type#boolean): `Boolean`.',
                     '[CLI Example](cli_mode#setting-overrides): `--resonance-avoidance=1`',
                     '[Mode](option_mode): `Advanced`.',
                     '- [Input Shaping](#input-shaping)',
                     '[Variable](x): layer_height',
                     '[variable]: `a`',
                     '> Use the [Variable Layer Height] tool'):
            with self.subTest(line=line):
                self.assertEqual(bum.parse_variable_keys(line), [])

    def test_bracket_suffixes_are_stripped_and_odd_key_shapes_are_dropped(self):
        cases = [
            (' layer_height ', 'layer_height'),
            ('filament_diameter[extruder_idx]', 'filament_diameter'),
            ('x.y-z', 'x.y-z'),
            ('1x', '1x'),
            ('_x', '_x'),
            ('a[1]b', None),
            ('', None),
            ('-x', None),
            ('.x', None),
            ('a b', None),
            ('[extruder_idx]', None),
        ]
        for raw, expected in cases:
            with self.subTest(raw=raw):
                self.assertEqual(bum.normalise_key(raw), expected)


class SourceUrlTest(unittest.TestCase):

    def test_url_quotes_the_page_and_appends_the_quoted_anchor(self):
        self.assertEqual(bum.source_url(MOTION, 'speed-limitation'),
                         BLOB + 'printer_settings/motion%20ability/printer_motion_ability.md#speed-limitation')
        self.assertEqual(bum.source_url(LAYER, ''), BLOB + LAYER)
        self.assertEqual(bum.source_url('material_settings/filament/a.md', 'prüfung'),
                         BLOB + 'material_settings/filament/a.md#pr%C3%BCfung')


class SectionTextTest(unittest.TestCase):

    def test_trailing_whitespace_and_a_blank_tail_are_stripped_while_inner_blank_lines_stay(self):
        self.assertEqual(bum.normalise_section(['## A  ', 'text\t', '', 'more  ', '', ''], 0, 6),
                         '## A\ntext\n\nmore')
        self.assertEqual(bum.normalise_section(['', '  ', 'x'], 0, 3), '\n\nx')
        self.assertEqual(bum.normalise_section(['## A'], 0, 1), '## A')

    def test_hash_is_the_sha256_of_the_utf8_text(self):
        self.assertEqual(bum.sha256_text('abc'),
                         'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad')
        self.assertEqual(bum.sha256_text(''),
                         'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855')


class PageParsingTest(unittest.TestCase):

    def test_headings_get_their_level_line_and_a_unique_slug_and_fenced_lines_are_skipped(self):
        lines = [
            '# Title',
            '## Speed',
            '### Sub ##',
            '## Speed',
            '```python',
            '# not a heading',
            '## nor this',
            '```',
            '~~~text',
            '### fenced with tildes',
            '~~~',
            '#### Deep ####',
            '##### Five',
            '###### Six',
            '####### Seven is too deep',
            '#hashtag',
            ' ## indented is not a heading',
            '## `Code` **bold** and [a link](x.md)',
            '## Fast {#fast}',
            '## Quick {#fast}',
        ]
        self.assertEqual(bum.iter_headings(lines), [
            {'line': 0, 'level': 1, 'heading': 'Title', 'anchor': 'title'},
            {'line': 1, 'level': 2, 'heading': 'Speed', 'anchor': 'speed'},
            {'line': 2, 'level': 3, 'heading': 'Sub', 'anchor': 'sub'},
            {'line': 3, 'level': 2, 'heading': 'Speed', 'anchor': 'speed-1'},
            {'line': 11, 'level': 4, 'heading': 'Deep', 'anchor': 'deep'},
            {'line': 12, 'level': 5, 'heading': 'Five', 'anchor': 'five'},
            {'line': 13, 'level': 6, 'heading': 'Six', 'anchor': 'six'},
            {'line': 17, 'level': 2, 'heading': 'Code bold and a link', 'anchor': 'code-bold-and-a-link'},
            {'line': 18, 'level': 2, 'heading': 'Fast', 'anchor': 'fast'},
            {'line': 19, 'level': 2, 'heading': 'Quick', 'anchor': 'fast-1'},
        ])

    def test_an_unclosed_fence_hides_every_heading_after_it(self):
        self.assertEqual([heading['anchor'] for heading in bum.iter_headings(['# A', '   ```', '# B'])], ['a'])

    def test_a_page_is_split_into_sections_with_normalized_text_and_hash(self):
        sections, occurrences = bum.parse_page(MOTION_PAGE)
        self.assertEqual(sections, MOTION_SECTIONS)
        self.assertEqual(occurrences, MOTION_OCCURRENCES)

    def test_variables_go_to_the_section_they_sit_in_whatever_sits_between(self):
        sections, occurrences = bum.parse_page(crlf(*ATTRIBUTION_PAGE))
        self.assertEqual(sections, {
            '': section('', '', 0, ['before_h1'], 'Intro before the title.\n[Variable]: `before_h1`'),
            'title': section('Title', 'title', 1, ['top_a', 'top_b'],
                             '# Title ##\n[Variables]: `top_a`, `top_b`'),
            'speed': section('Speed', 'speed', 2, ['speed_a', 'speed_b'],
                             '## Speed\n\n[Variable]: `speed_a`\n[Variable]: `speed_a`, `speed_b`'),
            'acceleration': section('Acceleration', 'acceleration', 3, ['accel_a', 'fine_a'],
                                    '### Acceleration\n[Variable]: `accel_a`\n##### Fine\n'
                                    '[Variable]: `fine_a`'),
            'speed-1': section('Speed', 'speed-1', 2, ['speed_c'], '## Speed\n[Variable]: `speed_c`'),
        })
        self.assertEqual(occurrences, [
            ('before_h1', ''), ('top_a', 'title'), ('top_b', 'title'),
            ('speed_a', 'speed'), ('speed_a', 'speed'), ('speed_b', 'speed'),
            ('accel_a', 'acceleration'), ('fine_a', 'acceleration'), ('speed_c', 'speed-1'),
        ])

    def test_crlf_and_trailing_whitespace_change_neither_the_sections_nor_the_hashes(self):
        """The hash policy: CRLF and trailing whitespace never count as a prose change."""
        clean = bum.parse_page('\n'.join(ATTRIBUTION_PAGE) + '\n')
        padded = bum.parse_page(crlf(*[line + '  ' if line else '\t' for line in ATTRIBUTION_PAGE]))
        self.assertEqual(padded, clean)
        # The anonymous section is created last, so the texts are compared by anchor.
        self.assertEqual({anchor: item['text'] for anchor, item in padded[0].items()}, {
            '': 'Intro before the title.\n[Variable]: `before_h1`',
            'title': '# Title ##\n[Variables]: `top_a`, `top_b`',
            'speed': '## Speed\n\n[Variable]: `speed_a`\n[Variable]: `speed_a`, `speed_b`',
            'acceleration': '### Acceleration\n[Variable]: `accel_a`\n##### Fine\n[Variable]: `fine_a`',
            'speed-1': '## Speed\n[Variable]: `speed_c`'})

    def test_variables_before_any_heading_get_an_anonymous_section_holding_the_page_text(self):
        sections, occurrences = bum.parse_page('Intro.\n[Variable]: `a`\n\n')
        self.assertEqual(sections, {'': section('', '', 0, ['a'], 'Intro.\n[Variable]: `a`')})
        self.assertEqual(occurrences, [('a', '')])

    def test_a_page_without_variables_still_lists_its_sections(self):
        sections, occurrences = bum.parse_page('# T\n\n## A\n\ntext\n\n## B\n')
        self.assertEqual([(item['anchor'], item['text']) for item in sections.values()],
                         [('t', '# T'), ('a', '## A\n\ntext'), ('b', '## B')])
        self.assertEqual([item['vars'] for item in sections.values()], [[], [], []])
        self.assertEqual(occurrences, [])


class BuildMapTest(unittest.TestCase):

    PAGES = [(MOTION, MOTION_PAGE), (TEMPERATURES, TEMPERATURES_PAGE), (LAYER, LAYER_PAGE)]

    def setUp(self):
        self.upstream_map = bum.build_map(self.PAGES, None)
        self.by_key = {entry['key']: entry for entry in self.upstream_map['keys']}

    def test_keys_are_sorted_and_the_first_page_in_nav_order_supplies_the_top_level_record(self):
        """The printer page comes first in the nav although print_settings sorts first."""
        self.assertEqual(list(self.by_key), ALL_KEYS)
        self.assertEqual(list(self.upstream_map), ['format_version', 'generated_by', 'meta', 'keys'])
        self.assertEqual(self.by_key['speed_limit'], {
            'key': 'speed_limit',
            **record(MOTION, 'speed-limitation', 'Speed limitation', ['speed_limit'], digest(SPEED_TEXT)),
            'occurrences': [record(LAYER, 'first-layer', 'First layer',
                                   ['speed_limit', 'layer_height'], digest(FIRST_LAYER_TEXT))],
        })
        self.assertEqual(self.by_key['speed_limit']['source_url'],
                         BLOB + 'printer_settings/motion%20ability/printer_motion_ability.md#speed-limitation')

    def test_h5_content_stays_with_its_parent_section_and_repeated_mentions_collapse(self):
        self.assertEqual(self.by_key['input_shaping_type'], {
            'key': 'input_shaping_type',
            **record(MOTION, 'input-shaping-type', 'Input Shaping Type',
                     ['input_shaping_type', 'input_shaping_default'], digest(SHAPING_TEXT))})
        self.assertNotIn('occurrences', self.by_key['input_shaping_type'])
        self.assertNotIn('in_code', self.by_key)

    def test_a_key_mentioned_twice_in_one_section_gets_one_record_there_and_later_ones_elsewhere(self):
        first_layer = record(LAYER, 'first-layer', 'First layer', ['speed_limit', 'layer_height'],
                             digest(FIRST_LAYER_TEXT))
        self.assertEqual(self.by_key['layer_height'], {
            'key': 'layer_height',
            # The page title owns the slug "layer-height"; the H2 of the same name gets "-1".
            **record(LAYER, 'layer-height-1', 'Layer height', ['layer_height'], digest(HEIGHT_TEXT)),
            'occurrences': [first_layer]})
        self.assertEqual(self.by_key['speed_limit']['occurrences'], [first_layer])
        self.assertEqual(self.by_key['nozzle_temperature'], {
            'key': 'nozzle_temperature',
            **record(TEMPERATURES, 'nozzle', 'Nozzle',
                     ['nozzle_temperature', 'nozzle_temperature_range_low'], digest(NOZZLE_TEXT))})
        self.assertNotIn('occurrences', self.by_key['nozzle_temperature'])

    def test_meta_counts_pages_and_keys_and_carries_the_policies(self):
        meta = dict(self.upstream_map['meta'])
        generated_at = meta.pop('generated_at')
        self.assertRegex(generated_at, r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$')
        self.assertEqual(self.upstream_map['format_version'], '0.2')
        self.assertEqual(self.upstream_map['generated_by'], 'tools/kb_index/build_upstream_map.py')
        self.assertEqual(meta, {
            'source_repo': 'https://github.com/OrcaSlicer/OrcaSlicer_WIKI',
            'source_ref': 'main',
            'source_commit': None,
            'upstream_pages': 3,
            'upstream_keys': 9,
            'mapped_keys': 9,
            'duplicate_keys': 2,
            'occurrence_policy': bum.OCCURRENCE_POLICY,
            'section_policy': bum.SECTION_POLICY,
            'section_hash_policy': bum.HASH_POLICY,
        })

    def test_a_page_set_without_any_key_is_refused_as_a_markup_change(self):
        with self.assertRaises(bum.UpstreamError) as caught:
            bum.build_map([(LAYER, '# Layer Height\n\nNo variables here.\n')], None)
        self.assertEqual(str(caught.exception), 'no setting keys parsed; upstream markup may have changed')

    def test_render_round_trips_through_json(self):
        text = bum.render(self.upstream_map)
        self.assertTrue(text.endswith('\n'))
        self.assertEqual(json.loads(text), self.upstream_map)


class CheckoutCase(ScratchTreeCase):
    """An offline OrcaSlicer_WIKI checkout laid out like the real one: pages at the root."""

    PAGES = {MOTION: MOTION_PAGE, TEMPERATURES: TEMPERATURES_PAGE, LAYER: LAYER_PAGE}

    def setUp(self):
        super().setUp()
        self.checkout = self.make_checkout()

    def make_checkout(self, name='OrcaSlicer_WIKI', mkdocs=MKDOCS, pages=None):
        checkout = self.root / name
        checkout.mkdir(parents=True)
        self.write(checkout / 'mkdocs.yml', mkdocs)
        for page, text in (self.PAGES if pages is None else pages).items():
            self.write(checkout / page, text)
        return checkout

    @staticmethod
    def load(checkout):
        return bum.load_pages_offline(checkout)


class OfflineLoadingTest(CheckoutCase):

    def test_pages_are_read_in_nav_order_with_crlf_normalised_and_no_commit(self):
        pages, commit = self.load(self.checkout)
        self.assertEqual(pages, [(page, text.replace('\r\n', '\n')) for page, text in self.PAGES.items()])
        self.assertIsNone(commit)

    def test_pages_are_looked_up_at_the_root_then_under_docs_dir_then_under_docs(self):
        cases = {
            'pages under docs/': (MKDOCS, 'docs'),
            'pages under a custom docs_dir': (MKDOCS.replace('docs_dir: docs', 'docs_dir: "site"'), 'site'),
            'pages under docs/ without a docs_dir setting': (MKDOCS.replace('docs_dir: docs\n', ''), 'docs'),
        }
        for name, (mkdocs, folder) in cases.items():
            with self.subTest(layout=name):
                checkout = self.make_checkout(name.replace(' ', '_').replace('/', ''), mkdocs)
                for page in self.PAGES:
                    moved = checkout / folder / page
                    moved.parent.mkdir(parents=True)
                    (checkout / page).rename(moved)
                pages, _commit = self.load(checkout)
                self.assertEqual([page for page, _text in pages], list(self.PAGES))

    def test_the_checkout_root_wins_over_the_same_page_under_docs(self):
        (self.checkout / 'docs').mkdir()
        for page in self.PAGES:
            self.write(self.checkout / 'docs' / page, '# copy under docs\n')
        pages, _commit = self.load(self.checkout)
        self.assertEqual([text for _page, text in pages],
                         [text.replace('\r\n', '\n') for text in self.PAGES.values()])

    def test_a_file_outside_the_checkout_is_never_used(self):
        outside = self.write(self.root / 'outside.md', '# outside\n')
        self.assertEqual(bum.resolve_offline_page(self.checkout, None, '../outside.md'), None)
        self.assertTrue(outside.is_file())

    def test_missing_pages_are_listed_in_nav_order(self):
        (self.checkout / LAYER).unlink()
        (self.checkout / MOTION).unlink()
        with self.assertRaises(bum.UpstreamError) as caught:
            self.load(self.checkout)
        self.assertEqual(str(caught.exception),
                         'offline checkout is missing 2 page(s): ' + MOTION + ', ' + LAYER)

    def test_a_missing_checkout_or_one_without_mkdocs_is_refused(self):
        with self.assertRaises(bum.UpstreamError) as caught:
            self.load(self.root / 'nowhere')
        self.assertEqual(str(caught.exception),
                         f'offline checkout is not a directory: {self.root / "nowhere"}')
        (self.checkout / 'mkdocs.yml').unlink()
        with self.assertRaises(bum.UpstreamError) as caught:
            self.load(self.checkout)
        self.assertEqual(str(caught.exception),
                         f'offline checkout has no mkdocs.yml: {self.checkout / "mkdocs.yml"}')

    def test_a_page_that_is_not_utf8_is_refused_with_its_path(self):
        path = self.checkout / LAYER
        path.write_bytes(b'\xff\xfe\x00k\x00')
        with self.assertRaises(bum.UpstreamError) as caught:
            self.load(self.checkout)
        self.assertTrue(str(caught.exception).startswith(f'cannot read {path}: '), str(caught.exception))


class MapComparisonTest(unittest.TestCase):
    """compare_maps() on hand-built maps: one rule per test, exact wording."""

    LAYER_HEIGHT = entry('layer_height', X, 's', 'Layer height', ['layer_height'], SHA_OLD)

    def test_identical_maps_show_no_drift_whatever_the_timestamp_or_the_unknown_commit(self):
        stored = upstream_map([self.LAYER_HEIGHT])
        fresh = upstream_map([self.LAYER_HEIGHT], generated_at='2027-01-01T00:00:00Z')
        self.assertEqual(bum.compare_maps(stored, fresh), [])
        self.assertEqual(bum.compare_maps(stored, upstream_map([self.LAYER_HEIGHT], source_commit='a' * 40)), [])
        self.assertEqual(bum.compare_maps(upstream_map([self.LAYER_HEIGHT], source_commit='a' * 40), fresh), [])

    def test_header_and_meta_drift_is_reported_field_by_field(self):
        stored = upstream_map([self.LAYER_HEIGHT], source_commit='a' * 40)
        fresh = upstream_map([self.LAYER_HEIGHT], source_commit='b' * 40, source_ref='master')
        fresh['format_version'] = '0.3'
        self.assertEqual(bum.compare_maps(stored, fresh), [
            "format_version: '0.2' -> '0.3'",
            "meta.source_ref: 'main' -> 'master'",
            'meta.source_commit: %s -> %s' % ('a' * 40, 'b' * 40),
        ])

    def test_a_key_added_in_a_new_section_and_a_key_removed_with_its_section_are_listed(self):
        lone = entry('lone_key', X, 't', 'Other', ['lone_key'], SHA_OLD)
        self.assertEqual(bum.compare_maps(
            upstream_map([self.LAYER_HEIGHT]),
            upstream_map([self.LAYER_HEIGHT, lone])), [
            'meta.upstream_keys: 1 -> 2',
            'meta.mapped_keys: 1 -> 2',
            'added keys (1): lone_key',
            'added sections (1): print_settings/x.md#t',
        ])
        self.assertEqual(bum.compare_maps(
            upstream_map([self.LAYER_HEIGHT, lone]),
            upstream_map([self.LAYER_HEIGHT])), [
            'meta.upstream_keys: 2 -> 1',
            'meta.mapped_keys: 2 -> 1',
            'removed keys (1): lone_key',
            'removed sections (1): print_settings/x.md#t',
        ])

    def test_a_key_added_to_or_removed_from_a_shared_section_is_listed_with_the_text_change(self):
        before = upstream_map([self.LAYER_HEIGHT])
        shared = entry('layer_height', X, 's', 'Layer height', ['layer_height', 'new_key'], SHA_NEW)
        after = upstream_map([shared,
                              entry('new_key', X, 's', 'Layer height', ['layer_height', 'new_key'], SHA_NEW)])
        self.assertEqual(bum.compare_maps(before, after), [
            'meta.upstream_keys: 1 -> 2',
            'meta.mapped_keys: 1 -> 2',
            'added keys (1): new_key',
            'section variable changes (1):\n    print_settings/x.md#s: added [new_key]; removed []',
            'section prose changes (1):\n    print_settings/x.md#s (keys: layer_height, new_key): '
            'section text changed (111111111111 -> 222222222222)',
        ])
        self.assertEqual(bum.compare_maps(after, before), [
            'meta.upstream_keys: 2 -> 1',
            'meta.mapped_keys: 2 -> 1',
            'removed keys (1): new_key',
            'section variable changes (1):\n    print_settings/x.md#s: added []; removed [new_key]',
            'section prose changes (1):\n    print_settings/x.md#s (keys: layer_height): '
            'section text changed (222222222222 -> 111111111111)',
        ])

    def test_long_key_lists_are_cut_after_twelve_names(self):
        many = [entry(f'key{number:02d}', X, 't', 'Other', [f'key{number:02d}'], SHA_NEW)
                for number in range(13)]
        self.assertEqual(bum.compare_maps(
            upstream_map([self.LAYER_HEIGHT]),
            upstream_map([self.LAYER_HEIGHT, *many])), [
            'meta.upstream_keys: 1 -> 14',
            'meta.mapped_keys: 1 -> 14',
            'added keys (13): ' + ', '.join(f'key{number:02d}' for number in range(12)) + ' ... (+1)',
            'added sections (1): print_settings/x.md#t',
        ])

    def test_a_key_moving_to_another_section_of_the_same_page_is_a_move_with_its_traces(self):
        retraction = entry('retraction_length', X, 't', 'Retraction', ['retraction_length'], SHA_OLD)
        moved = entry('layer_height', X, 't', 'Retraction', ['retraction_length', 'layer_height'], SHA_NEW)
        self.assertEqual(bum.compare_maps(
            upstream_map([self.LAYER_HEIGHT, retraction]),
            upstream_map([moved, entry('retraction_length', X, 't', 'Retraction',
                                       ['retraction_length', 'layer_height'], SHA_NEW)])), [
            'key moves (1):\n    layer_height: upstream_heading: \'Layer height\' -> \'Retraction\'; '
            'upstream_anchor: \'s\' -> \'t\'; '
            "occurrences: ['print_settings/x.md#s'] -> ['print_settings/x.md#t']",
            'removed sections (1): print_settings/x.md#s',
            'section variable changes (1):\n    print_settings/x.md#t: added [layer_height]; removed []',
            'section prose changes (1):\n    print_settings/x.md#t (keys: retraction_length): '
            'section text changed (111111111111 -> 222222222222)',
        ])

    def test_a_key_moving_to_another_page_is_a_move_that_adds_and_removes_sections(self):
        self.assertEqual(bum.compare_maps(
            upstream_map([self.LAYER_HEIGHT]),
            upstream_map([entry('layer_height', Y, 's', 'Layer height', ['layer_height'], SHA_NEW)])), [
            "key moves (1):\n    layer_height: upstream_page: 'print_settings/x.md' -> 'printer_settings/y.md'; "
            "occurrences: ['print_settings/x.md#s'] -> ['printer_settings/y.md#s']",
            'added sections (1): printer_settings/y.md#s',
            'removed sections (1): print_settings/x.md#s',
        ])

    def test_a_heading_change_under_an_explicit_id_is_a_move_that_names_no_prose_change(self):
        """The section text changed too, but its only key moved, so no prose line names it."""
        self.assertEqual(bum.compare_maps(
            upstream_map([self.LAYER_HEIGHT]),
            upstream_map([entry('layer_height', X, 's', 'Layer Height', ['layer_height'], SHA_NEW)])), [
            "key moves (1):\n    layer_height: upstream_heading: 'Layer height' -> 'Layer Height'",
        ])

    def test_a_key_gaining_a_second_section_is_reported_through_its_occurrences(self):
        again = entry('layer_height', X, 's', 'Layer height', ['layer_height'], SHA_OLD,
                      (X, 't', 'Other', ['layer_height'], SHA_NEW))
        self.assertEqual(bum.compare_maps(upstream_map([self.LAYER_HEIGHT]), upstream_map([again])), [
            'meta.duplicate_keys: 0 -> 1',
            "key moves (1):\n    layer_height: occurrences: ['print_settings/x.md#s'] -> "
            "['print_settings/x.md#s', 'print_settings/x.md#t']",
            'added sections (1): print_settings/x.md#t',
        ])

    def test_a_variable_order_change_is_told_apart_from_added_or_removed_variables(self):
        first = entry('a', X, 's', 'S', ['a', 'b'], SHA_OLD)
        second = entry('b', X, 's', 'S', ['a', 'b'], SHA_OLD)
        reordered = [entry('a', X, 's', 'S', ['b', 'a'], SHA_OLD),
                     entry('b', X, 's', 'S', ['b', 'a'], SHA_OLD)]
        self.assertEqual(bum.compare_maps(upstream_map([first, second]), upstream_map(reordered)), [
            'section variable changes (1):\n    print_settings/x.md#s: variable order changed',
        ])

    def test_a_text_change_alone_is_reported_for_the_keys_that_stayed(self):
        before = upstream_map([self.LAYER_HEIGHT])
        after = upstream_map([entry('layer_height', X, 's', 'Layer height', ['layer_height'], SHA_NEW)])
        self.assertEqual(bum.compare_maps(before, after), [
            'section prose changes (1):\n    print_settings/x.md#s (keys: layer_height): '
            'section text changed (111111111111 -> 222222222222)',
        ])
        anonymous = upstream_map([entry('before_title', X, '', '', ['before_title'], SHA_NEW)])
        self.assertEqual(bum.compare_maps(
            upstream_map([entry('before_title', X, '', '', ['before_title'], SHA_OLD)]), anonymous), [
            'section prose changes (1):\n    print_settings/x.md (keys: before_title): '
            'section text changed (111111111111 -> 222222222222)',
        ])

    def test_every_section_with_a_text_change_is_listed_in_page_and_anchor_order(self):
        def maps(sha_s, sha_t):
            return upstream_map([
                entry('retraction_length', X, 't', 'Retraction', ['retraction_length'], sha_t),
                entry('layer_height', X, 's', 'Layer height', ['layer_height'], sha_s)])
        self.assertEqual(bum.compare_maps(maps(SHA_OLD, 'b' * 64), maps(SHA_NEW, 'c' * 64)), [
            'section prose changes (2):\n'
            '    print_settings/x.md#s (keys: layer_height): '
            'section text changed (111111111111 -> 222222222222)\n'
            '    print_settings/x.md#t (keys: retraction_length): '
            'section text changed (bbbbbbbbbbbb -> cccccccccccc)',
        ])

    def test_a_section_hash_missing_on_one_side_is_not_a_text_change(self):
        stored = upstream_map([entry('layer_height', X, 's', 'Layer height', ['layer_height'], None)])
        self.assertEqual(bum.compare_maps(stored, upstream_map([self.LAYER_HEIGHT])), [])
        self.assertEqual(bum.compare_maps(upstream_map([self.LAYER_HEIGHT]), stored), [])

    def test_stored_entries_without_a_key_are_ignored(self):
        stored = upstream_map([self.LAYER_HEIGHT])
        stored['keys'] = ['not an entry', {'upstream_page': X}, self.LAYER_HEIGHT]
        self.assertEqual(bum.compare_maps(stored, upstream_map([self.LAYER_HEIGHT])), [])

    def test_sections_are_rebuilt_from_the_records_so_that_the_first_filled_one_wins(self):
        sections = bum.collect_sections([
            entry('a', X, 's', 'S', [], None),
            entry('b', X, 's', 'S', ['a', 'b'], SHA_OLD),
        ])
        self.assertEqual(sections, {(X, 's'): {'vars': ['a', 'b'], 'sha256': SHA_OLD}})

    def test_section_keys_count_a_key_once_per_section_even_when_it_repeats_it(self):
        keys = bum.collect_section_keys([
            entry('a', X, 's', 'S', ['a', 'b'], SHA_OLD, (Y, 'u', 'U', ['a'], SHA_OLD)),
            entry('b', X, 's', 'S', ['a', 'b'], SHA_OLD, (X, 's', 'S', ['a', 'b'], SHA_OLD)),
        ])
        self.assertEqual(keys, {(X, 's'): ['a', 'b'], (Y, 'u'): ['a']})


class StoredMapTest(ScratchTreeCase):

    def test_a_missing_unreadable_or_malformed_map_is_refused_with_its_path(self):
        path = self.root / 'upstream_map.json'
        with self.assertRaises(bum.UpstreamError) as caught:
            bum.load_stored(path)
        self.assertEqual(str(caught.exception), f'upstream map missing: {path}')
        for data in (b'{not json', b'{"keys": "no list"}', b'[1, 2]', b'{"format_version": "0.2"}'):
            with self.subTest(data=data):
                self.write(path, data)
                with self.assertRaises(bum.UpstreamError) as caught:
                    bum.load_stored(path)
                message = str(caught.exception)
                self.assertTrue(
                    message == f'malformed upstream map: {path}'
                    or message.startswith(f'cannot read {path}: '), message)

    def test_a_well_formed_map_is_returned_as_parsed(self):
        path = self.write(self.root / 'upstream_map.json', json.dumps(upstream_map([])))
        self.assertEqual(bum.load_stored(path), upstream_map([]))


class CommandLineTest(CheckoutCase):
    """main() as the maintainer calls it offline, on a scratch tree with the output path patched."""

    def setUp(self):
        super().setUp()
        self.stored = self.root / 'tools' / 'kb_index' / 'upstream_map.json'
        self.patch_paths(ROOT=self.root, OUT_PATH=self.stored)

    def run_tool(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(sys, 'argv', ['build_upstream_map.py', *argv]), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = bum.main()
        return code, out.getvalue(), err.getvalue()

    def test_build_writes_the_map_and_prints_its_relative_path_and_the_counts(self):
        code, out, err = self.run_tool('--offline', str(self.checkout))
        self.assertEqual((code, out, err),
                         (0, 'wrote tools/kb_index/upstream_map.json pages: 3 keys: 9\n', ''))
        stored = json.loads(self.stored.read_text(encoding='utf-8'))
        self.assertEqual([item['key'] for item in stored['keys']], ALL_KEYS)
        self.assertTrue(self.stored.read_bytes().endswith(b'\n'))

    def test_check_passes_after_a_build_and_leaves_the_file_alone(self):
        self.run_tool('--offline', str(self.checkout))
        before = self.stored.read_bytes()
        code, out, err = self.run_tool('--check', '--offline', str(self.checkout))
        self.assertEqual((code, out, err), (0, 'upstream map is up to date: 3 pages, 9 keys\n', ''))
        self.assertEqual(self.stored.read_bytes(), before)

    def test_check_reports_a_prose_change_and_never_rewrites_the_map(self):
        self.run_tool('--offline', str(self.checkout))
        before = self.stored.read_bytes()
        changed = MOTION_PAGE.replace('will be emitted', 'are emitted')
        self.write(self.checkout / MOTION, changed)
        code, out, err = self.run_tool('--check', '--offline', str(self.checkout))
        new_text = EMIT_TEXT.replace('will be emitted', 'are emitted')
        self.assertEqual((code, err), (1, ''))
        self.assertEqual(out.splitlines(), [
            'upstream map drift detected:',
            '  section prose changes (1):',
            '    ' + MOTION + '#emit-limits-to-g-code (keys: emit_machine_limits_to_gcode): '
            'section text changed (%s -> %s)' % (digest(EMIT_TEXT)[:12], digest(new_text)[:12]),
            'run python tools/kb_index/build_upstream_map.py to regenerate',
        ])
        self.assertEqual(self.stored.read_bytes(), before)

    def test_check_without_a_stored_map_fails_on_stderr(self):
        code, out, err = self.run_tool('--check', '--offline', str(self.checkout))
        self.assertEqual((code, out, err), (1, '', f'error: upstream map missing: {self.stored}\n'))
        self.assertFalse(self.stored.exists())

    def test_a_missing_checkout_is_refused_on_stderr(self):
        nowhere = self.root / 'nowhere'
        code, out, err = self.run_tool('--offline', str(nowhere))
        self.assertEqual((code, out, err),
                         (1, '', f'error: offline checkout is not a directory: {nowhere.resolve()}\n'))
        self.assertFalse(self.stored.exists())

    def test_ours_and_output_need_the_gap_report_mode(self):
        for argv in (('--ours', str(self.root)), ('--output', str(self.root / 'gap.md'))):
            with self.subTest(argv=argv):
                with self.assertRaises(SystemExit) as caught:
                    self.run_tool(*argv)
                self.assertEqual(caught.exception.code, 2)


class GapReportTest(ScratchTreeCase):
    """--gap-report: the screening helpers, then one report on a scratch tree."""

    HEIGHT_SECTION = ('## Layer height\n\nThe layer height your printer uses.\n'
                      '[Variable](built_in_placeholders_variables): `layer_height`.')
    FIRST_LAYER_SECTION = ('## First layer height\n\nA different layer height for the first layer.\n'
                           '[Variable](built_in_placeholders_variables): `first_layer_height`.')
    REPORT = '\n'.join([
        '# Upstream settings gap report',
        '',
        '- Upstream: `OrcaSlicer_WIKI` @ `main` (commit: `unknown`)',
        '- Local settings root: `wiki/settings` (2 pages)',
        '- Mapped upstream sections: 2',
        '- Coverage: literal 7-word-shingle containment (a screening metric, not semantic proof)',
        '- Ours words: longest corresponding local key page; coverage is measured against that same page',
        '- Multi-key sections: only the longest page is scored above; shared text on the other pages '
        'counts only in union coverage',
        '',
        '## Section coverage (worst first)',
        '',
        '| Coverage | Key(s) | Upstream page#anchor | Upstream words | Ours words | Local page | Placeholder |',
        '|---:|---|---|---:|---:|---|---|',
        '| 0.0% | `first_layer_height` | ' + LAYER + '#first-layer-height | 14 | 8 | '
        'wiki/settings/process/quality/first_layer_height.md | yes |',
        # The page title already owns the slug "layer-height", so the H2 gets the -1 suffix.
        '| 100.0% | `layer_height` | ' + LAYER + '#layer-height-1 | 11 | 14 | '
        'wiki/settings/process/quality/layer_height.md | no |',
        '',
        '## Union coverage',
        '',
        'Sections below 50% when their shingles are checked against the union of all local settings '
        'pages (shared reference pages count): 1 of 2.',
        '',
        '| Union coverage | Key(s) | Upstream page#anchor |',
        '|---:|---|---|',
        '| 0.0% | `first_layer_height` | ' + LAYER + '#first-layer-height |',
    ]) + '\n'

    def setUp(self):
        super().setUp()
        self.patch_paths(ROOT=self.root)
        checkout = self.root / 'OrcaSlicer_WIKI'
        page = '# Layer Height\n\n' + self.HEIGHT_SECTION + '\n\n' + self.FIRST_LAYER_SECTION + '\n'
        self.write(checkout / 'mkdocs.yml', 'nav:\n- "Layer Height": ' + LAYER + '\n')
        self.write(checkout / LAYER, page)
        self.ours = self.root / 'wiki' / 'settings'
        self.write(self.ours / 'process/quality/layer_height.md',
                   self.HEIGHT_SECTION + '\n\nLocal extra words.\n')
        self.write(self.ours / 'process/quality/first_layer_height.md',
                   '# first_layer_height\n\n> Status: placeholder\n\n> Visibility: basic\n\nNothing else here.\n')
        self.checkout = checkout

    def run_tool(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(sys, 'argv', ['build_upstream_map.py', *argv]), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = bum.main()
        return code, out.getvalue(), err.getvalue()

    def test_shingles_are_lower_case_word_n_grams(self):
        self.assertEqual(bum.shingle_set(''), set())
        self.assertEqual(bum.shingle_set('One two THREE'), {('one', 'two', 'three')})
        self.assertEqual(bum.shingle_set('a b c d e f g h'),
                         {('a', 'b', 'c', 'd', 'e', 'f', 'g'), ('b', 'c', 'd', 'e', 'f', 'g', 'h')})

    def test_word_count_keeps_hyphenated_words_and_contractions_together(self):
        self.assertEqual(bum.word_count("E-mail don't stop; it's one-stop, two"), 6)
        self.assertEqual(bum.word_count(''), 0)

    def test_coverage_is_complete_without_upstream_shingles_and_the_shared_fraction_otherwise(self):
        self.assertEqual(bum.coverage_fraction(set(), {('x',)}), 1.0)
        self.assertEqual(bum.coverage_fraction({('a',) * 7, ('b',) * 7}, {('a',) * 7}), 0.5)

    def test_pipe_and_newline_are_escaped_in_table_cells(self):
        self.assertEqual(bum.markdown_cell('a|b\nc'), 'a\\|b c')

    def test_the_longest_local_page_is_selected_and_the_path_breaks_ties(self):
        def page(display, words):
            return {'path': Path(display), 'display': display, 'words': words, 'shingles': set(),
                    'placeholder': False}
        index = {'a': page('wiki/settings/a.md', 10), 'b': page('wiki/settings/b.md', 30),
                 'c': page('wiki/settings/c2.md', 30), 'd': page('wiki/settings/c1.md', 30)}
        self.assertEqual(bum.select_local_page(['A', 'b', 'unknown'], index)['display'],
                         'wiki/settings/b.md')
        self.assertEqual(bum.select_local_page(['c', 'd'], index)['display'], 'wiki/settings/c1.md')
        self.assertIsNone(bum.select_local_page(['unknown'], index))

    def test_report_scores_each_section_against_its_longest_local_page_and_lists_the_rest(self):
        code, out, err = self.run_tool('--offline', str(self.checkout), '--gap-report',
                                       '--ours', str(self.ours))
        self.assertEqual((code, out, err), (0, self.REPORT, ''))
        self.assertFalse((self.root / 'tools' / 'kb_index' / 'upstream_map.json').exists())

    def test_output_sends_the_report_to_a_file(self):
        target = self.root / 'reports' / 'gap.md'
        code, out, err = self.run_tool('--offline', str(self.checkout), '--gap-report',
                                       '--ours', str(self.ours), '--output', str(target))
        self.assertEqual((code, out, err), (0, f'wrote {target}\n', ''))
        self.assertEqual(target.read_text(encoding='utf-8'), self.REPORT)


if __name__ == '__main__':
    unittest.main()
