"""Tests for build_index.py.

The tests of the pure parsers feed them strings.  Every test that touches
files builds a small tree of its own in a scratch directory and points the
module's path constants (ROOT, INDEX_PATH, GCODE_FIELDS, OVERVIEWS) at it, so
index/kb_index.json of the repository is never rebuilt here and the
expectations do not depend on the content or the line endings of the real wiki
pages.

Pages are always written with LF line endings whatever the platform uses.  The
one place where the platform could leak into the output, the written index
file, is compared byte for byte.

Test names read as situation, then expectation.  The parser tests are pure unit
tests; the tree-based ones add a handful of files in a scratch directory, which
is still local I/O of a few milliseconds.

Run with:
  python -m unittest discover -s tools/kb_index/tests
"""

import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

TOOLS_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS_DIR))

import build_index  # noqa: E402 - the tool has to be importable from its directory

# Where the tool points when nothing is patched.  ScratchTree asserts that its
# patches really moved the constants away from these.
REAL_ROOT = build_index.ROOT
REAL_INDEX_PATH = build_index.INDEX_PATH

NORMALIZE_CASES = {
    'words are folded and joined by one space': ('Layer  Height', 'layer height'),
    'a tab counts as whitespace': ('Layer\tHeight', 'layer height'),
    'outer whitespace is dropped': ('  mm  ', 'mm'),
    'punctuation is dropped without leaving a space': ('v1.2-beta', 'v12beta'),
    'underscore is dropped': ('required_nozzle_HRC', 'requirednozzlehrc'),
    'symbols are dropped': ('≥ 0 mm', '0 mm'),
    'cjk is kept': ('首层 层高', '首层 层高'),
}

SLUG_CASES = {
    'words': ('Layer height', 'layer-height'),
    'punctuation is dropped': ('1.1 部件', '11-部件'),
    'several spaces keep a hyphen each': ('A  B', 'a--b'),
    'underscore and hyphen survive': ('sparse_infill_pattern-v2', 'sparse_infill_pattern-v2'),
    'cjk is kept': ('五层版本标识', '五层版本标识'),
    'link keeps its text': ('See [the spec](3mf_standard.md)', 'see-the-spec'),
    'code marks are removed': ('`first_layer_height` 字段', 'first_layer_height-字段'),
    'emphasis marks are removed': ('**Bold** title', 'bold-title'),
    'html tags are removed': ('a <a id="x">link</a>', 'a-link'),
    'outer whitespace is ignored': ('  Padded  ', 'padded'),
}

META_LINES = [
    '[Mode](../../../general_settings/option_mode.md): `Simple`',
    '[Variable](../../../developer_reference/built_in_placeholders_variables.md): `layer_height`',
    '[Type](../../../general_settings/option_type.md#integer-float-percentage): `Float`',
    '[Default](../../../general_settings/option_type.md#default-value): `0.2`',
    '[Unit](../../../general_settings/option_type.md#unit): `mm`',
    '[Range](../../../general_settings/option_type.md#range): `≥ 0`',
    '[Aliases](x): `layer_height, first_layer_height`',
    '[Options](../../../general_settings/option_type.md#choice): `0%, 10%, 25%`',
    '[CLI Example](../../../cli/cli_mode.md#setting-overrides): `--initial-layer-print-height=1`',
]
# A key page ends every field line with a period and a two-space hard line break.
META_PAGE = '# k\n\n' + ''.join(line + '.  \n' for line in META_LINES)

META_EXPECTED = {
    'mode': 'Simple', 'variable': 'layer_height', 'type': 'Float', 'default': '0.2',
    'unit': 'mm', 'range': '≥ 0', 'aliases': 'layer_height, first_layer_height',
    'options': '0%, 10%, 25%', 'cli_example': '--initial-layer-print-height=1',
}

OUTLINE_PAGE = '''# Title

## Retract

### Length

```python
## Not a heading
### Nor this
```

#### Too deep

## `Speed`

## Retract
'''

OUTLINE_EXPECTED = [
    {'level': 2, 'title': 'Retract', 'anchor': 'retract'},
    {'level': 3, 'title': 'Length', 'anchor': 'length'},
    {'level': 2, 'title': 'Speed', 'anchor': 'speed'},
    {'level': 2, 'title': 'Retract', 'anchor': 'retract-1'},
]


class NormalizeAndSlugTest(unittest.TestCase):
    """normalize() and github_slug() on strings only."""

    def test_normalize_folds_case_and_keeps_letters_digits_and_single_spaces(self):
        for name, (text, expected) in NORMALIZE_CASES.items():
            with self.subTest(case=name):
                self.assertEqual(build_index.normalize(text), expected)

    def test_slug_becomes_a_lower_case_anchor(self):
        for name, (text, slug) in SLUG_CASES.items():
            with self.subTest(case=name):
                self.assertEqual(build_index.github_slug(text), slug)

    def test_text_without_letters_or_digits_has_no_slug(self):
        for text in ('', '   ', '!!!', '???', '🚧'):
            with self.subTest(text=text):
                self.assertEqual(build_index.github_slug(text), '')


class LocationTest(unittest.TestCase):
    """parse_location() on page text."""

    def test_page_without_a_location_line_gives_no_fields(self):
        for text in ('# k\n\nBody.\n', '> Location:\n', 'Location: Printer → Motion\n'):
            with self.subTest(text=text):
                self.assertEqual(build_index.parse_location(text), {})

    def test_up_to_three_segments_fill_tab_group_and_label(self):
        cases = {
            'one segment': ('Printer', {'tab': 'Printer'}),
            'two segments': ('Printer → Motion', {'tab': 'Printer', 'group': 'Motion'}),
            'three segments': ('Printer → Motion → Speed',
                               {'tab': 'Printer', 'group': 'Motion', 'ui_label': 'Speed'}),
        }
        for name, (location, expected) in cases.items():
            with self.subTest(case=name):
                self.assertEqual(build_index.parse_location(f'# k\n\n> Location: {location}\n'), expected)

    def test_from_four_segments_on_the_third_is_the_ui_block_and_the_last_the_label(self):
        cases = {
            'four segments': ('Printer → Motion → Speed → Acceleration',
                              {'tab': 'Printer', 'group': 'Motion', 'ui_block': 'Speed',
                               'ui_label': 'Acceleration'}),
            'five segments': ('Process → Quality → Layer height → Panel → Layer Height',
                              {'tab': 'Process', 'group': 'Quality', 'ui_block': 'Layer height',
                               'ui_label': 'Layer Height'}),
        }
        for name, (location, expected) in cases.items():
            with self.subTest(case=name):
                self.assertEqual(build_index.parse_location(f'> Location: {location}\n'), expected)

    def test_spaces_around_the_arrows_are_ignored(self):
        self.assertEqual(build_index.parse_location('> Location: Printer →Motion→   Speed\n'),
                         {'tab': 'Printer', 'group': 'Motion', 'ui_label': 'Speed'})

    def test_only_the_first_location_line_counts(self):
        text = '> Location: Printer → Motion\n> Location: Process\n'
        self.assertEqual(build_index.parse_location(text), {'tab': 'Printer', 'group': 'Motion'})

    def test_line_endings_do_not_change_the_fields(self):
        expected = {'tab': 'Printer', 'group': 'Motion', 'ui_label': 'Speed'}
        for ending in ('\n', '\r\n'):
            with self.subTest(ending=repr(ending)):
                text = ending.join(['> Location: Printer → Motion → Speed', '> Location: Other', ''])
                self.assertEqual(build_index.parse_location(text), expected)


class MetadataTest(unittest.TestCase):
    """parse_metadata() on page text."""

    def metadata(self, lines):
        return build_index.parse_metadata('# k\n\n' + '\n'.join(lines) + '\n')

    def test_key_page_header_lines_are_parsed_field_by_field(self):
        self.assertEqual(build_index.parse_metadata(META_PAGE), META_EXPECTED)

    def test_trailing_period_is_removed_once(self):
        self.assertEqual(self.metadata(['[Unit](x): in.', '[Range](x): 0..1', '[Type](x): a..']),
                         {'unit': 'in', 'range': '0..1', 'type': 'a.'})

    def test_backticks_around_the_value_are_removed(self):
        self.assertEqual(self.metadata(['[Type](x): `Float`', '[Mode](x): ``Advanced``']),
                         {'type': 'Float', 'mode': 'Advanced'})

    def test_a_line_that_does_not_start_with_the_label_is_not_metadata(self):
        for line in ('Use [Mode](x) here.', 'Text [Mode](x): `Simple`.', '- [Mode](x): `Simple`.',
                     'See the [Mode](x) field.'):
            with self.subTest(line=line):
                self.assertEqual(self.metadata([line]), {})

    def test_unknown_or_relabelled_labels_are_ignored(self):
        self.assertEqual(self.metadata(['[See also](x): y', '[mode](x): `Simple`.', '[Mode](x): y']),
                         {'mode': 'y'})

    def test_empty_value_is_not_recorded(self):
        self.assertEqual(self.metadata(['[Unit](x): ``', '[Type](x): .', '[Mode](x): `Simple`.']),
                         {'mode': 'Simple'})


class OutlineTest(unittest.TestCase):
    """parse_outline() on page text."""

    def test_levels_two_and_three_are_kept_and_fenced_code_is_ignored(self):
        self.assertEqual(build_index.parse_outline(OUTLINE_PAGE), OUTLINE_EXPECTED)

    def test_repeated_titles_get_a_numbered_suffix(self):
        self.assertEqual(build_index.parse_outline('## A\n## a\n## A\n## B\n'),
                         [{'level': 2, 'title': 'A', 'anchor': 'a'},
                          {'level': 2, 'title': 'a', 'anchor': 'a-1'},
                          {'level': 2, 'title': 'A', 'anchor': 'a-2'},
                          {'level': 2, 'title': 'B', 'anchor': 'b'}])

    def test_title_without_letters_or_digits_is_skipped_and_takes_no_suffix(self):
        self.assertEqual(build_index.parse_outline('## !!!\n## A\n## A\n'),
                         [{'level': 2, 'title': 'A', 'anchor': 'a'},
                          {'level': 2, 'title': 'A', 'anchor': 'a-1'}])

    def test_everything_after_an_unclosed_fence_is_ignored(self):
        self.assertEqual(build_index.parse_outline('## Before\n```\n## After\n'),
                         [{'level': 2, 'title': 'Before', 'anchor': 'before'}])

    def test_line_endings_do_not_change_the_outline(self):
        crlf_page = OUTLINE_PAGE.replace('\n', '\r\n')
        self.assertEqual(build_index.parse_outline(crlf_page), OUTLINE_EXPECTED)


OVERVIEW_PAGES = ['wiki/settings/printer/printer_overview.md',
                  'wiki/settings/filament/filament_overview.md',
                  'wiki/settings/process/process_overview.md']
# How each overview links to the key page of the tests, relative to itself.
KEY_TARGETS = ['k.md', '../printer/k.md', '../printer/k.md']
KEY_PAGE = 'wiki/settings/printer/k.md'
OTHER_PAGE = 'wiki/settings/process/p.md'
GCODE_PAGE = 'wiki/specification/gcode.3mf/gcode_3mf_interaction_fields.md'


class ScratchTree(unittest.TestCase):
    """Points the module's path constants at a scratch tree."""

    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        # The temp directory may be reported as a short 8.3 name; resolve it so
        # that paths derived from ROOT and resolved link targets compare equal.
        self.root = Path(scratch.name).resolve()
        self.index_path = self.root / 'index' / 'kb_index.json'
        self.overviews = [self.root / rel for rel in OVERVIEW_PAGES]
        constants = (('ROOT', self.root), ('INDEX_PATH', self.index_path),
                     ('GCODE_FIELDS', self.root / GCODE_PAGE), ('OVERVIEWS', self.overviews))
        for name, value in constants:
            patcher = mock.patch.object(build_index, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.assertNotEqual(build_index.ROOT, REAL_ROOT)
        self.assertNotEqual(build_index.INDEX_PATH, REAL_INDEX_PATH)

    def write(self, rel, text):
        """Write text with LF line endings whatever the platform uses."""
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode('utf-8'))
        return path


class IdTest(ScratchTree):

    def test_setting_id_is_the_dotted_path_below_the_settings_directory(self):
        path = self.root / 'wiki/settings/printer/motion_ability/k.md'
        self.assertEqual(build_index.setting_id(path), 'setting.printer.motion_ability.k')

    def test_spec_id_separates_specification_pages_from_preset_pages(self):
        specification = self.root / 'wiki/specification/gcode.3mf/gcode_standard.md'
        preset = self.root / 'wiki/preset/configuration_files.md'
        self.assertEqual(build_index.spec_id(specification), 'spec.gcode.3mf.gcode_standard')
        self.assertEqual(build_index.spec_id(preset), 'spec.preset.configuration_files')

    def test_page_and_topic_ids_are_the_dotted_paths_below_wiki_and_settings(self):
        page = self.root / 'wiki/calibration/temp_calib.md'
        topic = self.root / 'wiki/settings/process/infill_patterns_reference.md'
        self.assertEqual(build_index.page_id(page), 'page.calibration.temp_calib')
        self.assertEqual(build_index.setting_topic_id(topic), 'setting_topic.process.infill_patterns_reference')


class OverviewTest(ScratchTree):
    """parse_overviews() on overview pages written for the test."""

    def setUp(self):
        super().setUp()
        # The tool reads every overview page; the tests fill in the ones they use.
        for rel in OVERVIEW_PAGES:
            self.write(rel, '# Overview\n')

    def line(self, index, marker, label='Skirt'):
        """An entry of overview ``index`` for the key page, with an optional label."""
        line = f'- {marker} [`k`]({KEY_TARGETS[index]})'
        return f'{line} ({label})' if label else line

    def write_overview(self, index, lines):
        self.write(OVERVIEW_PAGES[index], '# Overview\n\n' + '\n'.join(lines) + '\n')

    def test_marker_decides_the_status_of_the_target_page(self):
        for marker, status in (('✅', 'complete'), ('🚧', 'placeholder'), ('🔗', 'cross_reference')):
            with self.subTest(marker=marker):
                self.write_overview(0, [self.line(0, marker)])
                self.assertEqual(build_index.parse_overviews(), ({KEY_PAGE: status}, {KEY_PAGE: 'Skirt'}))

    def test_label_after_the_link_is_the_group_even_with_punctuation_inside(self):
        label = 'Basic information; see the note (second part)'
        self.write_overview(0, [f'- ✅ [`other_name`](k.md) ({label})'])
        self.assertEqual(build_index.parse_overviews(), ({KEY_PAGE: 'complete'}, {KEY_PAGE: label}))

    def test_cross_reference_after_a_real_entry_does_not_overwrite_it(self):
        cross = 'same as the Others page, cross-reference'
        self.write_overview(0, [self.line(0, '✅'), self.line(0, '🔗', cross)])
        self.assertEqual(build_index.parse_overviews(), ({KEY_PAGE: 'complete'}, {KEY_PAGE: 'Skirt'}))

    def test_cross_reference_before_a_real_entry_is_replaced_by_it(self):
        cross = 'same as the Others page, cross-reference'
        self.write_overview(0, [self.line(0, '🔗', cross), self.line(0, '✅')])
        self.assertEqual(build_index.parse_overviews(), ({KEY_PAGE: 'complete'}, {KEY_PAGE: 'Skirt'}))

    def test_order_of_the_overview_files_does_not_matter(self):
        self.write_overview(0, [self.line(0, '✅')])
        self.write_overview(1, [self.line(1, '🔗', 'Motion, cross-reference')])
        forward = build_index.parse_overviews()
        with mock.patch.object(build_index, 'OVERVIEWS', list(reversed(self.overviews))):
            backward = build_index.parse_overviews()
        self.assertEqual(forward, ({KEY_PAGE: 'complete'}, {KEY_PAGE: 'Skirt'}))
        self.assertEqual(backward, forward)

    def test_first_entry_counts_when_a_page_is_listed_twice(self):
        self.write_overview(0, [self.line(0, '✅', 'Skirt'), self.line(0, '🚧', 'Others')])
        self.assertEqual(build_index.parse_overviews(), ({KEY_PAGE: 'complete'}, {KEY_PAGE: 'Skirt'}))

    def test_entry_without_a_label_sets_the_status_but_no_group(self):
        self.write_overview(0, [self.line(0, '✅', label=None)])
        self.assertEqual(build_index.parse_overviews(), ({KEY_PAGE: 'complete'}, {}))

    def test_lines_that_are_not_entries_are_ignored(self):
        self.write_overview(0, ['# Overview', '', '- [k](k.md)', '- ✗ [`k`](k.md) (Skirt)',
                               '| ✅ [`k`](k.md) | Skirt |', '- ✅ [`k`] (k.md) (Skirt)'])
        self.assertEqual(build_index.parse_overviews(), ({}, {}))


GCODE_TABLE_PAGE = '''# Interaction fields

## 1 字段总表

| 嵌入名 | 设置键 | 取值 |
|---|---|---|
| `before_section` | [k](../../settings/printer/k.md) | ignored |

### 3.3 嵌入名字段

| 嵌入名 | 设置键 | 取值 |
|---|---|---|
| `k_embedded` | [k](../../settings/printer/k.md) | 本键值 |
| `p_first` | [p](../../settings/process/p.md) | first row |
| `p_from_map` | [p](../../settings/process/p.md) | later row wins |
| `bed` | [板温族各键](../../settings/process/p.md) | 跨槽位取最大 |

### 3.4 元数据字段

| 字段 | 语义 | 说明 |
|---|---|---|
| `after_section` | [p](../../settings/process/p.md) | ignored |
'''


class GcodeMappingTest(ScratchTree):
    """parse_gcode_mappings() on an interaction-fields page written for the test."""

    def test_rows_of_section_33_map_the_page_path_to_the_embedded_name(self):
        self.write(GCODE_PAGE, GCODE_TABLE_PAGE)
        self.assertEqual(build_index.parse_gcode_mappings(),
                         {KEY_PAGE: 'k_embedded', OTHER_PAGE: 'p_from_map'})

    def test_page_without_section_33_gives_no_mappings(self):
        self.write(GCODE_PAGE, '# Fields\n\n### 3.4 元数据字段\n\n| `x` | [k](../../settings/printer/k.md) | y |\n')
        self.assertEqual(build_index.parse_gcode_mappings(), {})

    def test_row_without_an_embedded_name_in_backticks_is_ignored(self):
        rows = ('### 3.3 嵌入名字段\n\n'
                '| `` | [k](../../settings/printer/k.md) | y |\n'
                '| k | [k](../../settings/printer/k.md) | y |\n')
        self.write(GCODE_PAGE, rows)
        self.assertEqual(build_index.parse_gcode_mappings(), {})


KEY_TEXT = '''# k

> Location: Printer → Motion → Speed → Acceleration

[Mode](../../../general_settings/option_mode.md): `Advanced`.
[Variable](../../../developer_reference/built_in_placeholders_variables.md): `k`.
[Unit](../../../general_settings/option_type.md#unit): `mm/s`.
'''

MAPPING_REF = GCODE_PAGE + '#33-嵌入名字段'


class SettingEntryTest(ScratchTree):
    """build_setting_entry() on a key page written for the test."""

    def setUp(self):
        super().setUp()
        self.path = self.write(KEY_PAGE, KEY_TEXT)

    def build(self, text=None, status_by_path=None, group_by_path=None, gcode_map=None, search_terms=None):
        path = self.path if text is None else self.write(KEY_PAGE, text)
        return build_index.build_setting_entry(path, status_by_path or {}, group_by_path or {},
                                               gcode_map or {}, search_terms or {})

    def with_line(self, line):
        """KEY_TEXT with one more quote line under the location."""
        return KEY_TEXT.replace('\n\n[Mode]', '\n' + line + '\n\n[Mode]')

    def test_entry_lists_ids_location_and_metadata(self):
        self.assertEqual(self.build(), {
            'id': 'setting.printer.k', 'kind': 'setting', 'path': KEY_PAGE, 'lang': 'en', 'key': 'k',
            'tab': 'Printer', 'group': 'Motion', 'ui_block': 'Speed', 'ui_label': 'Acceleration',
            'mode': 'Advanced', 'variable': 'k', 'unit': 'mm/s', 'status': 'unknown'})

    def test_status_comes_from_the_overview_and_is_unknown_for_a_page_missing_there(self):
        self.assertEqual(self.build()['status'], 'unknown')
        for status in ('complete', 'placeholder', 'cross_reference'):
            with self.subTest(status=status):
                self.assertEqual(self.build(status_by_path={KEY_PAGE: status})['status'], status)

    def test_status_line_on_the_page_wins_over_the_overview(self):
        for page_status, expected in (('placeholder', 'placeholder'), ('cross-reference', 'cross_reference')):
            with self.subTest(page_status=page_status):
                entry = self.build(self.with_line(f'> Status: {page_status}'), status_by_path={KEY_PAGE: 'complete'})
                self.assertEqual(entry['status'], expected)

    def test_overview_group_is_the_label_of_the_overview_entry(self):
        self.assertEqual(self.build(group_by_path={KEY_PAGE: 'Motion'})['overview_group'], 'Motion')
        self.assertNotIn('overview_group', self.build())

    def test_search_terms_are_looked_up_by_key_and_then_by_variable(self):
        self.assertEqual(self.build(search_terms={'k': ['键K']})['search_terms'], ['键K'])
        by_variable = KEY_TEXT.replace('`k`.', '`required_nozzle_HRC`.')
        terms = {'k': ['键K'], 'required_nozzle_hrc': ['喷嘴硬度']}
        self.assertEqual(self.build(by_variable, search_terms=terms)['search_terms'], ['键K'])
        self.assertEqual(self.build(by_variable, search_terms={'required_nozzle_hrc': ['喷嘴硬度']})['search_terms'],
                         ['喷嘴硬度'])
        self.assertNotIn('search_terms', self.build())

    def test_gcode_name_on_the_page_wins_over_the_mapping_table(self):
        text = self.with_line('> G-code embedded name: `k_page` (a note).')
        entry = self.build(text, gcode_map={KEY_PAGE: 'k_table'})
        self.assertEqual((entry['gcode_name'], entry['mapping_ref']), ('k_page', MAPPING_REF))

    def test_gcode_name_comes_from_the_mapping_table_when_the_page_has_none(self):
        entry = self.build(gcode_map={KEY_PAGE: 'k_table'})
        self.assertEqual((entry['gcode_name'], entry['mapping_ref']), ('k_table', MAPPING_REF))

    def test_page_without_any_gcode_name_gets_neither_field(self):
        entry = self.build()
        self.assertNotIn('gcode_name', entry)
        self.assertNotIn('mapping_ref', entry)


SPEC_META = {'family': '3mf', 'version': '1.0', 'status': 'reviewed', 'scope': '包结构'}
SPEC_PAGE = 'wiki/specification/3mf/s.md'
SPEC_TEXT = '''#  工程文件规范

← [Wiki 首页](../../home.md)

## 1 包结构

### 1.1 部件

## 2 版本
'''
TOPIC_PAGE = 'wiki/settings/process/overrides_reference.md'
TOPIC_TEXT = '''# Setting overrides

## Retract

### Length

```python
## Not a heading
```

## Speed
'''


class OtherEntryTest(ScratchTree):
    """build_spec_entry(), build_topic_entry() and build_page_entry()."""

    def test_spec_entry_carries_the_recorded_metadata_and_the_outline(self):
        path = self.write(SPEC_PAGE, SPEC_TEXT)
        self.assertEqual(build_index.build_spec_entry(path, SPEC_META), {
            'id': 'spec.3mf.s', 'kind': 'specification', 'path': SPEC_PAGE, 'lang': 'zh',
            'title': '工程文件规范', 'family': '3mf', 'version': '1.0', 'status': 'reviewed', 'scope': '包结构',
            'outline': [{'level': 2, 'title': '1 包结构', 'anchor': '1-包结构'},
                        {'level': 3, 'title': '1.1 部件', 'anchor': '11-部件'},
                        {'level': 2, 'title': '2 版本', 'anchor': '2-版本'}]})

    def test_spec_page_without_a_title_gets_an_empty_one_and_no_outline(self):
        path = self.write(SPEC_PAGE, 'Text only.\n')
        entry = build_index.build_spec_entry(path, SPEC_META)
        self.assertEqual((entry['title'], entry['outline']), ('', []))

    def test_preset_page_is_a_preset_entry(self):
        path = self.write('wiki/preset/c.md', '# configuration_files\n')
        entry = build_index.build_spec_entry(path, dict(SPEC_META, family='preset'))
        self.assertEqual((entry['id'], entry['kind']), ('spec.preset.c', 'preset'))

    def test_topic_entry_is_an_unreviewed_draft_with_its_own_title_and_terms(self):
        path = self.write(TOPIC_PAGE, TOPIC_TEXT)
        self.assertEqual(build_index.build_topic_entry(path, {'overrides_reference': ['覆盖']}), {
            'id': 'setting_topic.process.overrides_reference', 'kind': 'setting_topic', 'path': TOPIC_PAGE,
            'lang': 'en', 'title': 'Setting overrides', 'family': 'settings', 'status': 'draft',
            'outline': [{'level': 2, 'title': 'Retract', 'anchor': 'retract'},
                        {'level': 3, 'title': 'Length', 'anchor': 'length'},
                        {'level': 2, 'title': 'Speed', 'anchor': 'speed'}],
            'search_terms': ['覆盖']})

    def test_topic_page_without_a_title_is_named_after_its_file(self):
        path = self.write(TOPIC_PAGE, 'Text.\n')
        entry = build_index.build_topic_entry(path, {})
        self.assertEqual((entry['title'], entry['status']), ('overrides_reference', 'draft'))
        self.assertNotIn('search_terms', entry)

    def test_page_entry_is_a_draft_unless_its_family_says_otherwise(self):
        path = self.write('wiki/calibration/a.md', '# A\n')
        self.assertEqual(build_index.build_page_entry(path, {'family': 'calibration'}), {
            'id': 'page.calibration.a', 'kind': 'page', 'path': 'wiki/calibration/a.md', 'lang': 'zh',
            'title': 'A', 'family': 'calibration', 'status': 'draft', 'outline': []})
        reviewed = build_index.build_page_entry(path, {'family': 'calibration', 'status': 'reviewed'})
        self.assertEqual(reviewed['status'], 'reviewed')

    def test_page_entry_speaks_zh_and_has_no_scope_unless_its_family_says_otherwise(self):
        path = self.write('wiki/calibration/a.md', '# A\n')
        described = build_index.build_page_entry(path, {'family': 'calibration', 'lang': 'en', 'scope': '范围'})
        self.assertEqual((described['lang'], described['scope']), ('en', '范围'))


INDEX_REL = 'index/kb_index.json'
OTHER_TEXT = ('# p\n\n> Location: Process\n> Status: placeholder\n'
              '> G-code embedded name: `p_embedded`\n\nBody.\n')
SEARCH_TERMS = {'k': ['键K'], 'p': ['键P']}
SPEC_META_JSON = {
    'field_dictionary': 'index/field_dictionary.json',
    'known_gaps': ['gap one'],
    'page_families': {'wiki/calibration': {'family': 'calibration', 'status': 'draft', 'lang': 'zh'}},
    'specs': {
        SPEC_PAGE: {'family': '3mf', 'version': '1.0', 'status': 'draft', 'scope': '包结构'},
        'wiki/preset/c.md': {'family': 'preset', 'version': '1.0', 'status': 'reviewed', 'scope': '预设命名'},
    },
}
TREE = {
    'wiki/home.md': '# Home\n',
    OVERVIEW_PAGES[0]: '# Printer overview\n\n- ✅ [`k`](k.md) (Motion)\n',
    OVERVIEW_PAGES[1]: ('# Filament overview\n\n'
                        '- 🔗 [`k`](../printer/k.md) (Motion, cross-reference)\n'
                        '- 🔗 [`p`](../process/p.md) (Speed, cross-reference)\n'),
    OVERVIEW_PAGES[2]: '# Process overview\n\n- ✅ [`p`](p.md) (Special)\n',
    KEY_PAGE: KEY_TEXT,
    OTHER_PAGE: OTHER_TEXT,
    'wiki/settings/process/notes.md': '# notes\n',
    TOPIC_PAGE: TOPIC_TEXT,
    SPEC_PAGE: SPEC_TEXT,
    'wiki/preset/c.md': '# configuration_files\n\nText without headings.\n',
    GCODE_PAGE: GCODE_TABLE_PAGE,
    'wiki/calibration/a.md': '# Temp calibration\n\n## Steps\n',
    'wiki/calibration/b.md': '# Flow ratio\n',
    'wiki/calibration/sub/c.md': '# Not indexed\n',
}
EXPECTED_INDEX = {
    'format_version': '0.1',
    'generated_by': 'tools/kb_index/build_index.py',
    'language': 'zh-CN',
    'entrypoint': 'wiki/home.md',
    'read_order': ['README.md', 'AGENTS.md', 'wiki/home.md'],
    'field_dictionary': 'index/field_dictionary.json',
    'known_gaps': ['gap one'],
    'entries': [
        {'id': 'page.calibration.a', 'kind': 'page', 'path': 'wiki/calibration/a.md', 'lang': 'zh',
         'title': 'Temp calibration', 'family': 'calibration', 'status': 'draft',
         'outline': [{'level': 2, 'title': 'Steps', 'anchor': 'steps'}]},
        {'id': 'page.calibration.b', 'kind': 'page', 'path': 'wiki/calibration/b.md', 'lang': 'zh',
         'title': 'Flow ratio', 'family': 'calibration', 'status': 'draft', 'outline': []},
        {'id': 'setting.printer.k', 'kind': 'setting', 'path': KEY_PAGE, 'lang': 'en', 'key': 'k',
         'tab': 'Printer', 'group': 'Motion', 'ui_block': 'Speed', 'ui_label': 'Acceleration',
         'mode': 'Advanced', 'variable': 'k', 'unit': 'mm/s', 'overview_group': 'Motion',
         'status': 'complete', 'search_terms': ['键K'], 'gcode_name': 'k_embedded', 'mapping_ref': MAPPING_REF},
        {'id': 'setting.process.p', 'kind': 'setting', 'path': OTHER_PAGE, 'lang': 'en', 'key': 'p',
         'tab': 'Process', 'overview_group': 'Special', 'status': 'placeholder', 'search_terms': ['键P'],
         'gcode_name': 'p_embedded', 'mapping_ref': MAPPING_REF},
        {'id': 'setting_topic.process.overrides_reference', 'kind': 'setting_topic', 'path': TOPIC_PAGE,
         'lang': 'en', 'title': 'Setting overrides', 'family': 'settings', 'status': 'draft',
         'outline': [{'level': 2, 'title': 'Retract', 'anchor': 'retract'},
                     {'level': 3, 'title': 'Length', 'anchor': 'length'},
                     {'level': 2, 'title': 'Speed', 'anchor': 'speed'}]},
        {'id': 'spec.3mf.s', 'kind': 'specification', 'path': SPEC_PAGE, 'lang': 'zh',
         'title': '工程文件规范', 'family': '3mf', 'version': '1.0', 'status': 'draft', 'scope': '包结构',
         'outline': [{'level': 2, 'title': '1 包结构', 'anchor': '1-包结构'},
                     {'level': 3, 'title': '1.1 部件', 'anchor': '11-部件'},
                     {'level': 2, 'title': '2 版本', 'anchor': '2-版本'}]},
        {'id': 'spec.preset.c', 'kind': 'preset', 'path': 'wiki/preset/c.md', 'lang': 'zh',
         'title': 'configuration_files', 'family': 'preset', 'version': '1.0', 'status': 'reviewed',
         'scope': '预设命名', 'outline': []},
    ],
}


class IndexTree(ScratchTree):
    """A scratch repository holding every kind of indexed page."""

    def setUp(self):
        super().setUp()
        for rel, text in TREE.items():
            self.write(rel, text)
        self.write('tools/kb_index/search_terms.json', json.dumps(SEARCH_TERMS, ensure_ascii=False))
        self.write('tools/kb_index/spec_meta.json', json.dumps(SPEC_META_JSON, ensure_ascii=False))
        self.write('index/field_dictionary.json', '{}\n')


class BuildIndexTest(IndexTree):

    def test_index_lists_every_indexed_page_sorted_by_id(self):
        self.assertEqual(build_index.build_index(), EXPECTED_INDEX)

    def test_build_is_deterministic_and_survives_the_json_round_trip(self):
        first = build_index.render(build_index.build_index())
        second = build_index.render(build_index.build_index())
        self.assertEqual(first, second)
        self.assertEqual(json.loads(first), build_index.build_index())

    def test_pages_outside_the_selection_rules_are_not_indexed(self):
        paths = [entry['path'] for entry in build_index.build_index()['entries']]
        for page in ('wiki/home.md', 'wiki/settings/process/notes.md', 'wiki/calibration/sub/c.md',
                     OVERVIEW_PAGES[0], GCODE_PAGE):
            with self.subTest(page=page):
                self.assertNotIn(page, paths)

    def test_family_directory_that_does_not_exist_yet_adds_no_entries(self):
        spec_meta = dict(SPEC_META_JSON, page_families=dict(SPEC_META_JSON['page_families'], **{'wiki/releases': {}}))
        self.write('tools/kb_index/spec_meta.json', json.dumps(spec_meta, ensure_ascii=False))
        self.assertEqual(build_index.build_index(), EXPECTED_INDEX)

    def test_missing_field_dictionary_is_refused(self):
        (self.root / 'index' / 'field_dictionary.json').unlink()
        with self.assertRaisesRegex(SystemExit, 'missing field dictionary: index/field_dictionary.json'):
            build_index.build_index()


class CommandLineTest(IndexTree):
    """main() as the CI step calls it, on a scratch tree."""

    def run_tool(self, *argv):
        out = io.StringIO()
        with mock.patch.object(sys, 'argv', ['build_index.py', *argv]), contextlib.redirect_stdout(out):
            code = build_index.main()
        return code, out.getvalue()

    def test_write_creates_the_index_directory_and_file_and_reports_the_entry_count(self):
        # The field dictionary moves out of index/ so that the directory has to be created.
        shutil.rmtree(self.root / 'index')
        self.write('tools/field_dictionary.json', '{}\n')
        spec_meta = dict(SPEC_META_JSON, field_dictionary='tools/field_dictionary.json')
        self.write('tools/kb_index/spec_meta.json', json.dumps(spec_meta, ensure_ascii=False))
        expected = dict(EXPECTED_INDEX, field_dictionary='tools/field_dictionary.json')
        self.assertEqual(self.run_tool(), (0, f'wrote {INDEX_REL} entries: 7\n'))
        written = self.index_path.read_bytes()
        self.assertEqual(written, build_index.render(expected).encode('utf-8'))
        # Chinese stays readable: nothing is ASCII-escaped and the file uses LF only.
        self.assertIn(SEARCH_TERMS['k'][0].encode('utf-8'), written)
        self.assertNotIn(b'\\u', written)
        self.assertNotIn(b'\r', written)

    def test_two_writes_give_byte_identical_files(self):
        self.run_tool()
        first = self.index_path.read_bytes()
        self.run_tool()
        self.assertEqual(self.index_path.read_bytes(), first)

    def test_check_passes_right_after_a_write(self):
        self.run_tool()
        self.assertEqual(self.run_tool('--check'), (0, f'index is up to date: {INDEX_REL}\n'))

    def test_check_passes_on_a_crlf_copy_of_the_index_and_leaves_it_alone(self):
        self.run_tool()
        crlf = self.index_path.read_bytes().replace(b'\n', b'\r\n')
        self.index_path.write_bytes(crlf)
        self.assertEqual(self.run_tool('--check'), (0, f'index is up to date: {INDEX_REL}\n'))
        self.assertEqual(self.index_path.read_bytes(), crlf)

    def test_check_fails_without_writing_when_a_page_changed_after_the_index(self):
        self.run_tool()
        stale = self.index_path.read_bytes()
        self.write(TOPIC_PAGE, TOPIC_TEXT + '\n## Added later\n')
        code, out = self.run_tool('--check')
        self.assertEqual(code, 1)
        self.assertEqual(self.index_path.read_bytes(), stale)
        lines = out.splitlines()
        self.assertEqual(lines[:2], ['--- ' + INDEX_REL, '+++ regenerated'])
        self.assertEqual(lines[-1], 'index is stale; run python tools/kb_index/build_index.py')
        self.assertIn('"title": "Added later"', out)

    def test_check_fails_when_the_index_is_missing_and_does_not_create_it(self):
        self.assertEqual(self.run_tool('--check'), (1, f'index missing: {self.index_path}\n'))
        self.assertFalse(self.index_path.exists())


if __name__ == '__main__':
    unittest.main()
