"""Tests for build_field_dictionary.py.

The CSV rules are exercised one rule at a time.  Every fixture row starts
from one valid template and overrides single cells, so each case fails for
exactly one reason and its message can be compared in full.  The Chinese
cell values the rules depend on (the category labels, the all-versions
marker) are taken from the module constants instead of being typed here.

Nothing here writes into the repository.  Build and check modes run against
a temporary tree with the module path constants patched, so the committed
index/field_dictionary.json is never written.  The committed
field_dictionary.csv is only read, by two tests that pin properties of the
real data.

Test names read as situation, then expectation.

Run with:
  python -m unittest discover -s tools/kb_index/tests
"""

import contextlib
import csv
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

TOOLS_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS_DIR))

import build_field_dictionary as bfd  # noqa: E402 - the tool imports its siblings the same way

BANNED_CATEGORIES = sorted(slug for slug in bfd.CATEGORY_LABELS if slug.startswith('banned_'))
WHITELIST_LABEL = bfd.CATEGORY_LABELS['whitelist_candidate']


def row(**cells):
    """A valid approved whitelist-candidate row; ``cells`` replace single cells."""
    base = {
        'key': 'layer_height',
        'alias_of': '',
        'alias_kind': '',
        'file': 'project_settings.config',
        'type': 'Float',
        'default_status': 'static',
        'default_value': '0.2',
        'category': 'whitelist_candidate',
        'category_label': WHITELIST_LABEL,
        'sample_observed': 'true',
        'source_defined': 'true',
        'definition_source': 'static',
        'observed_versions': '',
        'applicable_versions': bfd.VERSION_ALL,
        'approval': 'approved',
        'approval_note': '',
        'note': '',
    }
    base.update(cells)
    return base


def banned(category, **cells):
    """A valid row of a banned category: never observed, not approved for writing."""
    approval = 'pending_review' if category == 'banned_gui_deprecated' else 'banned_draft'
    base = {
        'category': category,
        'category_label': bfd.CATEGORY_LABELS[category],
        'sample_observed': 'false',
        'applicable_versions': '',
        'approval': approval,
    }
    base.update(cells)
    return row(**base)


def parse_rows(*rows):
    """Parse fixture rows the way read_source() does, line numbers included."""
    return [bfd.parse_row(cells, line) for line, cells in enumerate(rows, start=2)]


def csv_bytes(*rows):
    """Fixture rows as CSV bytes: header line first, LF endings, no BOM."""
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=bfd.COLUMNS, lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue().encode('utf-8')


# Records that together use every alias kind, definition source and default
# status, three categories and four of the five approvals.
ALIAS_ROWS = [
    row(key='deretraction_speed'),
    row(key='filament_deretraction_speed', alias_of='deretraction_speed',
        alias_kind='legacy_prefix', definition_source='derived'),
]
FIXTURE_ROWS = [
    row(key='z_hop', note='checked', approval_note='ok'),
    banned('banned_sla', key='absolute_correction', type='Float', default_value='0.0',
           approval='rejected', approval_note='decided on 2026-12-02'),
    banned('banned_gui_deprecated', key='some_gui_key', default_status='empty',
           default_value='', note='legacy'),
    *ALIAS_ROWS,
    row(key='machine_max_acceleration_e', alias_kind='macro_declared',
        definition_source='macro', type='Float list', default_value='1000, 1000'),
    row(key='project_schema_version', alias_kind='schema_version', definition_source='runtime',
        type='Integer', default_status='none', default_value='',
        observed_versions='2.4.0', applicable_versions='2.4.0'),
    row(key='filament_flow_step_size', approval='pending', applicable_versions='',
        source_defined='false', definition_source='unknown', default_status='unknown',
        default_value='', observed_versions='2.4.0'),
    row(key='inherits_group', approval='pending', sample_observed='false',
        applicable_versions=''),
]


class ScratchTreeCase(unittest.TestCase):
    """Writes fixtures into a temporary tree that disappears with the test."""

    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name).resolve()

    def write(self, rel, data):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data if isinstance(data, bytes) else data.encode('utf-8'))
        return path

    def patch_paths(self, **paths):
        """Point module path constants at the scratch tree for the duration of the test."""
        for name, value in paths.items():
            patcher = mock.patch.object(bfd, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)


class RowParsingTest(unittest.TestCase):
    """parse_row(): one row, every cell validated on its own."""

    def test_valid_row_is_parsed_with_every_cell_stripped_but_the_default_value(self):
        cells = row(key=' filament_deretraction_speed ', alias_of=' deretraction_speed ',
                    alias_kind=' legacy_prefix ', type=' Float ', default_value=' 0.2 ',
                    definition_source=' derived ', observed_versions=' 2.4.0 ',
                    applicable_versions=' 2.4.0; 2.3.6; 2.4.0 ', approval_note=' note ',
                    note=' | ')
        self.assertEqual(bfd.parse_row(cells, 4), bfd.FieldRecord(
            key='filament_deretraction_speed', alias_of='deretraction_speed',
            alias_kind='legacy_prefix', file='project_settings.config', value_type='Float',
            default_status='static', default_value=' 0.2 ', category='whitelist_candidate',
            category_label=WHITELIST_LABEL, sample_observed=True, source_defined=True,
            definition_source='derived', observed_versions=('2.4.0',),
            applicable_versions=('2.4.0', '2.3.6'), approval='approved',
            approval_note='note', note='|'))

    def test_missing_columns_are_reported_by_name_in_column_order(self):
        with self.assertRaises(bfd.DictionaryError) as caught:
            bfd.parse_row({'key': 'layer_height'}, 7)
        self.assertEqual(str(caught.exception),
                         'line 7: missing columns: ' + ', '.join(bfd.COLUMNS[1:]))

    def test_invalid_cell_is_rejected_with_its_line_and_column(self):
        other_label = bfd.CATEGORY_LABELS['banned_sla']
        cases = [
            ('key with a hyphen', 'key', 'layer-height', "line 2: invalid key 'layer-height'"),
            ('empty key', 'key', '', "line 2: invalid key ''"),
            ('alias target with a dot', 'alias_of', 'base.key', "line 2: invalid alias_of 'base.key'"),
            ('unknown alias kind', 'alias_kind', 'prefix', "line 2: invalid alias_kind 'prefix'"),
            ('empty definition source', 'definition_source', '', "line 2: invalid definition_source ''"),
            ('capitalised definition source', 'definition_source', 'Static',
             "line 2: invalid definition_source 'Static'"),
            ('other target file', 'file', 'model_settings.config',
             "line 2: invalid file 'model_settings.config'"),
            ('PrintConfig type name instead of the label', 'type', 'coFloat', "line 2: invalid type 'coFloat'"),
            ('unknown default status', 'default_status', 'fixed', "line 2: invalid default_status 'fixed'"),
            ('unknown category', 'category', 'banned_other', "line 2: invalid category 'banned_other'"),
            ('label of another category', 'category_label', other_label,
             "line 2: category_label %r does not match category 'whitelist_candidate'" % other_label),
            ('unknown approval', 'approval', 'confirmed', "line 2: invalid approval 'confirmed'"),
            ('cell the CSV reader could not fill', 'approval', None, "line 2: invalid approval ''"),
            ('capitalised boolean', 'sample_observed', 'True',
             "line 2: sample_observed must be true/false, got 'True'"),
            ('yes instead of true', 'source_defined', 'yes',
             "line 2: source_defined must be true/false, got 'yes'"),
            ('version with a letter prefix', 'observed_versions', 'v2.4.0',
             "line 2: observed_versions has invalid version 'v2.4.0'"),
            ('all-versions marker combined with a version', 'applicable_versions', bfd.VERSION_ALL + ';2.4.0',
             'line 2: applicable_versions "%s" cannot be combined with specific versions' % bfd.VERSION_ALL),
            ('empty version inside a list', 'applicable_versions', '2.3.6;;2.4.0',
             'line 2: applicable_versions contains an empty version'),
            ('lone separator', 'observed_versions', ';', 'line 2: observed_versions contains an empty version'),
        ]
        for name, column, value, message in cases:
            with self.subTest(case=name):
                with self.assertRaises(bfd.DictionaryError) as caught:
                    bfd.parse_row(row(**{column: value}), 2)
                self.assertEqual(str(caught.exception), message)

    def test_default_value_is_required_for_static_and_forbidden_for_every_other_status(self):
        cases = [
            ('static', '', 'line 2: default_value is required for default_status=static'),
            ('none', '0', 'line 2: default_value must be empty for default_status=none'),
            ('empty', '0', 'line 2: default_value must be empty for default_status=empty'),
            ('unknown', ' ', 'line 2: default_value must be empty for default_status=unknown'),
        ]
        for status, value, message in cases:
            with self.subTest(default_status=status, default_value=value):
                with self.assertRaises(bfd.DictionaryError) as caught:
                    bfd.parse_row(row(default_status=status, default_value=value), 2)
                self.assertEqual(str(caught.exception), message)

    def test_default_value_keeps_its_whitespace_and_is_the_one_unstripped_cell(self):
        """A single space is a real default (filament_start_gcode in the committed CSV)."""
        cases = [('static', ' '), ('static', 'a, b '), ('none', ''), ('empty', ''), ('unknown', '')]
        for status, value in cases:
            with self.subTest(default_status=status, default_value=value):
                parsed = bfd.parse_row(row(default_status=status, default_value=value), 2)
                self.assertEqual(parsed.default_value, value)


class VersionParsingTest(unittest.TestCase):

    def test_versions_split_on_semicolons_lose_duplicates_and_keep_first_seen_order(self):
        cases = {
            'empty': ('', ()),
            'one version': ('2.4.0', ('2.4.0',)),
            'padded list': (' 2.3.6 ; 2.4.0 ', ('2.3.6', '2.4.0')),
            'repeated versions': ('2.4.0;2.4.0;2.3.6', ('2.4.0', '2.3.6')),
            'all-versions marker': (bfd.VERSION_ALL, (bfd.VERSION_ALL,)),
        }
        for name, (value, expected) in cases.items():
            with self.subTest(case=name):
                self.assertEqual(bfd.parse_versions(value, 'observed_versions', 3), expected)

    def test_version_needs_two_to_four_numeric_parts(self):
        for version in ('2.4', '2.4.0', '2.4.0.1', '10.20.30.40'):
            with self.subTest(version=version):
                self.assertEqual(bfd.parse_versions(version, 'observed_versions', 3), (version,))
        for version in ('2', '2.4.0.1.2', '2.', '2..4', '2.4.0-beta', 'v2.4.0', '2.04a'):
            with self.subTest(version=version):
                with self.assertRaises(bfd.DictionaryError) as caught:
                    bfd.parse_versions(version, 'applicable_versions', 3)
                self.assertEqual(str(caught.exception),
                                 f"line 3: applicable_versions has invalid version {version!r}")

    def test_all_versions_marker_cannot_be_combined_and_no_version_may_be_empty(self):
        cases = [
            ('marker first', bfd.VERSION_ALL + ';2.4.0',
             'line 3: applicable_versions "%s" cannot be combined with specific versions'
             % bfd.VERSION_ALL),
            ('marker last', '2.4.0;' + bfd.VERSION_ALL,
             'line 3: applicable_versions "%s" cannot be combined with specific versions'
             % bfd.VERSION_ALL),
            ('empty first', ';2.4.0', 'line 3: applicable_versions contains an empty version'),
        ]
        for name, value, message in cases:
            with self.subTest(case=name):
                with self.assertRaises(bfd.DictionaryError) as caught:
                    bfd.parse_versions(value, 'applicable_versions', 3)
                self.assertEqual(str(caught.exception), message)


class LogicalTypeTest(unittest.TestCase):

    def test_print_config_type_names_map_to_the_wiki_labels(self):
        cases = {
            'coBool': 'Boolean',
            'ConfigOptionFloat': 'Float',
            'ConfigOptionEnum<PerimeterGeneratorType>': 'Choice',
            'coEnum<SeamPosition>': 'Choice',
            'ConfigOptionBools': 'Boolean list',
            'coPoint3': 'Point 3D',
            'coFloatsOrPercents': 'Float or Percentage list',
            'ConfigOptionString': 'Text',
            ' ConfigOptionInt ': 'Integer',
        }
        for cotype, label in cases.items():
            with self.subTest(cotype=cotype):
                self.assertEqual(bfd.logical_type(cotype), label)

    def test_unknown_and_empty_type_names_become_unknown(self):
        for cotype in ('', None, '   ', 'coXYZ', 'ConfigOptionVector<std::string>', 'int'):
            with self.subTest(cotype=cotype):
                self.assertEqual(bfd.logical_type(cotype), 'Unknown')


class RecordRulesTest(unittest.TestCase):
    """validate_records(): rules across the cells of one record and across records."""

    def check(self, *rows):
        bfd.validate_records(parse_rows(*rows))

    def test_valid_combinations_pass(self):
        legacy = row(key='filament_deretraction_speed', alias_of='deretraction_speed',
                     alias_kind='legacy_prefix', definition_source='derived')
        cases = {
            'approved whitelist key': [row()],
            'pending whitelist key that no sample exercised yet': [
                row(approval='pending', sample_observed='false', applicable_versions='')],
            'pending whitelist key seen in a sample': [row(approval='pending', applicable_versions='')],
            'gui deprecation candidate pending review': [banned('banned_gui_deprecated')],
            'rejected gui deprecation candidate': [banned('banned_gui_deprecated', approval='rejected')],
            'legacy prefix alias': [legacy, row(key='deretraction_speed')],
            'macro declared key': [row(key='machine_max_acceleration_e', alias_kind='macro_declared',
                                       definition_source='macro')],
            'macro definition without an alias kind': [row(definition_source='macro')],
            'runtime schema version': [row(key='project_schema_version', alias_kind='schema_version',
                                           definition_source='runtime', default_status='none',
                                           default_value='')],
            'key without a source definition': [row(definition_source='unknown', source_defined='false',
                                                   default_status='unknown', default_value='')],
        }
        for category in BANNED_CATEGORIES:
            cases['banned_draft ' + category] = [banned(category)]
            cases['rejected ' + category] = [banned(category, approval='rejected')]
        for name, rows in cases.items():
            with self.subTest(case=name):
                self.check(*rows)

    def test_every_repeated_occurrence_of_a_key_is_listed_in_sorted_order(self):
        with self.assertRaises(bfd.DictionaryError) as caught:
            self.check(row(key='zeta'), row(key='alpha'), row(key='zeta'), row(key='alpha'),
                       row(key='zeta'))
        self.assertEqual(str(caught.exception), 'duplicate keys: alpha, zeta, zeta')

    def test_sample_presence_is_refused_for_every_banned_category(self):
        for category in BANNED_CATEGORIES:
            with self.subTest(category=category):
                with self.assertRaises(bfd.DictionaryError) as caught:
                    self.check(banned(category, sample_observed='true'))
                self.assertEqual(str(caught.exception),
                                 'key layer_height: sample_observed must be false for banned categories')

    def test_approval_must_fit_the_category(self):
        cases = [
            ('whitelist_candidate', 'pending_review',
             'key layer_height: whitelist_candidate approval must be pending/approved'),
            ('whitelist_candidate', 'banned_draft',
             'key layer_height: whitelist_candidate approval must be pending/approved'),
            ('whitelist_candidate', 'rejected',
             'key layer_height: whitelist_candidate approval must be pending/approved'),
            ('banned_gui_deprecated', 'pending',
             'key layer_height: banned_gui_deprecated approval must be pending_review/rejected'),
            ('banned_gui_deprecated', 'banned_draft',
             'key layer_height: banned_gui_deprecated approval must be pending_review/rejected'),
            ('banned_cli', 'pending',
             'key layer_height: banned category approval must be banned_draft/rejected'),
            ('banned_cli', 'pending_review',
             'key layer_height: banned category approval must be banned_draft/rejected'),
            ('banned_host_credentials', 'approved',
             'key layer_height: banned category approval must be banned_draft/rejected'),
        ]
        for category, approval, message in cases:
            with self.subTest(category=category, approval=approval):
                cells = row(approval=approval) if category == 'whitelist_candidate' else banned(
                    category, approval=approval)
                with self.assertRaises(bfd.DictionaryError) as caught:
                    self.check(cells)
                self.assertEqual(str(caught.exception), message)

    def test_alias_kind_and_definition_source_must_agree(self):
        target = row(key='deretraction_speed')
        cases = [
            ('legacy prefix without a target',
             [row(alias_kind='legacy_prefix', definition_source='derived')],
             'key layer_height: legacy_prefix requires alias_of'),
            ('legacy prefix with a static definition',
             [row(alias_kind='legacy_prefix', alias_of='deretraction_speed'), target],
             'key layer_height: legacy_prefix requires definition_source=derived'),
            ('macro declared key with a target',
             [row(alias_kind='macro_declared', definition_source='macro',
                  alias_of='deretraction_speed'), target],
             'key layer_height: macro_declared must not set alias_of'),
            ('macro declared key with a static definition', [row(alias_kind='macro_declared')],
             'key layer_height: macro_declared requires definition_source=macro'),
            ('schema version with a target',
             [row(alias_kind='schema_version', definition_source='runtime',
                  alias_of='deretraction_speed'), target],
             'key layer_height: schema_version must not set alias_of'),
            ('schema version with a derived definition',
             [row(alias_kind='schema_version', definition_source='derived')],
             'key layer_height: schema_version requires definition_source=runtime'),
            ('target without an alias kind', [row(alias_of='deretraction_speed'), target],
             'key layer_height: alias_of requires alias_kind'),
            ('derived definition without a target', [row(definition_source='derived')],
             'key layer_height: derived definition requires alias_of'),
            ('runtime definition that is not the schema version', [row(definition_source='runtime')],
             'key layer_height: runtime definition requires schema_version'),
        ]
        for name, rows, message in cases:
            with self.subTest(case=name):
                with self.assertRaises(bfd.DictionaryError) as caught:
                    self.check(*rows)
                self.assertEqual(str(caught.exception), message)

    def test_approved_keys_must_be_sample_observed_and_have_applicable_versions(self):
        cases = [
            ('approved but never observed', row(sample_observed='false'),
             'key layer_height: approved key must be sample_observed'),
            ('approved without applicable versions', row(applicable_versions=''),
             'key layer_height: approved key needs applicable_versions'),
        ]
        for name, cells, message in cases:
            with self.subTest(case=name):
                with self.assertRaises(bfd.DictionaryError) as caught:
                    self.check(cells)
                self.assertEqual(str(caught.exception), message)

    def test_alias_target_must_be_a_key_of_the_dictionary(self):
        with self.assertRaises(bfd.DictionaryError) as caught:
            self.check(row(alias_kind='legacy_prefix', alias_of='orphan_speed',
                           definition_source='derived'), row(key='deretraction_speed'))
        self.assertEqual(str(caught.exception),
                         "key layer_height: alias_of target 'orphan_speed' not in dictionary")


class ReadSourceTest(ScratchTreeCase):

    def read(self, data):
        return bfd.read_source(self.write('source.csv', data))

    def test_bom_crlf_and_quoted_cells_are_read_like_the_committed_csv(self):
        data = b'\xef\xbb\xbf' + csv_bytes(row(note='a, "b"')).replace(b'\n', b'\r\n')
        self.assertEqual(self.read(data), parse_rows(row(note='a, "b"')))

    def test_missing_source_is_reported_with_its_path(self):
        path = self.root / 'nowhere.csv'
        with self.assertRaises(bfd.DictionaryError) as caught:
            bfd.read_source(path)
        self.assertEqual(str(caught.exception), f'source CSV not found: {path}')

    def test_header_must_list_exactly_the_expected_columns(self):
        columns = bfd.COLUMNS
        reordered = columns[:1] + columns[2:3] + columns[1:2] + columns[3:]
        cases = {
            'reordered columns': reordered,
            'extra column': columns + ['comment'],
            'missing column': columns[:-1],
        }
        for name, header in cases.items():
            with self.subTest(header=name):
                with self.assertRaises(bfd.DictionaryError) as caught:
                    self.read((','.join(header) + '\n').encode('utf-8'))
                self.assertEqual(str(caught.exception),
                                 'source CSV header does not match expected columns:\n'
                                 '  expected: ' + ', '.join(columns) + '\n'
                                 '  actual:   ' + ', '.join(header))

    def test_row_with_a_wrong_field_count_is_reported_with_its_row_number(self):
        valid = list(row().values())
        cases = {
            'one field too many': (valid + ['extra'], 'line 3: too many fields'),
            'one field too few': (valid[:-1], 'line 3: too few fields'),
        }
        for name, (fields, message) in cases.items():
            with self.subTest(case=name):
                data = csv_bytes(row(key='first_row')) + (','.join(fields) + '\n').encode('utf-8')
                with self.assertRaises(bfd.DictionaryError) as caught:
                    self.read(data)
                self.assertEqual(str(caught.exception), message)

    def test_row_errors_count_data_rows_from_two(self):
        data = csv_bytes(row(key='first_row'), row(key='second_row'), row(key='third_row', approval='nope'))
        with self.assertRaises(bfd.DictionaryError) as caught:
            self.read(data)
        self.assertEqual(str(caught.exception), "line 4: invalid approval 'nope'")

    def test_record_rules_run_once_all_rows_are_parsed(self):
        with self.assertRaises(bfd.DictionaryError) as caught:
            self.read(csv_bytes(row(key='first'), row(key='second'), row(key='first')))
        self.assertEqual(str(caught.exception), 'duplicate keys: first')


class CommittedSourceTest(unittest.TestCase):
    """The committed tools/kb_index/field_dictionary.csv, read-only."""

    def test_committed_csv_passes_every_rule_and_no_row_is_dropped(self):
        records = bfd.read_source(bfd.SOURCE_CSV)
        with open(bfd.SOURCE_CSV, encoding='utf-8-sig', newline='') as handle:
            data_rows = list(csv.DictReader(handle))
        self.assertEqual(len(records), len(data_rows))
        self.assertEqual(len({record.key for record in records}), len(records))

    def test_committed_csv_keeps_its_single_space_default_values(self):
        records = bfd.read_source(bfd.SOURCE_CSV)
        spaced = [(record.key, record.default_value) for record in records
                  if record.default_value != record.default_value.strip()]
        self.assertEqual(spaced, [('filament_end_gcode', ' '), ('filament_start_gcode', ' ')])


class WriteSourceTest(ScratchTreeCase):

    def test_rows_are_written_sorted_case_insensitively_with_a_bom_and_lf_endings(self):
        keys = ['z_hop', 'Alpha', 'alpha', '_under', 'Beta']
        source = self.root / 'field_dictionary.csv'
        bfd.write_source(source, parse_rows(*[row(key=key) for key in keys]))
        data = source.read_bytes()
        self.assertTrue(data.startswith(b'\xef\xbb\xbf' + (','.join(bfd.COLUMNS) + '\n').encode('utf-8')))
        self.assertNotIn(b'\r', data)
        lines = data.decode('utf-8-sig').split('\n')[1:]
        self.assertEqual([line.split(',', 1)[0] for line in lines if line],
                         ['_under', 'Alpha', 'alpha', 'Beta', 'z_hop'])

    def test_written_source_reads_back_as_the_same_records(self):
        """Round trip through the CSV format: quoting, booleans and version lists survive."""
        records = parse_rows(*FIXTURE_ROWS)
        source = self.root / 'nested' / 'dir' / 'field_dictionary.csv'
        bfd.write_source(source, records)
        self.assertCountEqual(bfd.read_source(source), records)

    def test_writing_twice_gives_identical_bytes_whatever_the_input_order(self):
        records = parse_rows(*FIXTURE_ROWS)
        first, second = self.root / 'one.csv', self.root / 'two.csv'
        bfd.write_source(first, records)
        bfd.write_source(second, list(reversed(records)))
        self.assertEqual(first.read_bytes(), second.read_bytes())


class LoadPagesTest(ScratchTreeCase):

    def setUp(self):
        super().setUp()
        self.settings = self.root / 'wiki' / 'settings'
        self.patch_paths(ROOT=self.root, SETTINGS_ROOT=self.settings)

    def test_key_pages_are_indexed_by_lower_case_stem_and_overviews_are_skipped(self):
        # The real tab overviews sit one level above the glob; an overview inside a tab is skipped by name.
        for rel in ('printer/motion_ability/layer_height.md', 'filament/filament/nozzle_temperature.md',
                    'process/process/print_sequence.md', 'printer/extruder/retraction_overview.md',
                    'printer/printer_overview.md', 'printer/loose.md',
                    'process/quality/deeper/not_a_key_page.md', 'process/quality/layer_height_notes.txt'):
            self.write('wiki/settings/' + rel, '# page\n')
        self.assertEqual(bfd.load_pages(), {
            'layer_height': 'wiki/settings/printer/motion_ability/layer_height.md',
            'nozzle_temperature': 'wiki/settings/filament/filament/nozzle_temperature.md',
            'print_sequence': 'wiki/settings/process/process/print_sequence.md',
        })

    def test_pages_differing_only_by_case_are_refused(self):
        self.write('wiki/settings/filament/filament/speed.md', '# a\n')
        self.write('wiki/settings/printer/extruder/Speed.md', '# b\n')
        with self.assertRaises(bfd.DictionaryError) as caught:
            bfd.load_pages()
        self.assertEqual(str(caught.exception),
                         'case-insensitive page stem collision: wiki/settings/filament/filament/speed.md / '
                         + str(self.settings / 'printer' / 'extruder' / 'Speed.md'))

    def test_an_empty_settings_tree_gives_no_pages(self):
        self.settings.mkdir(parents=True)
        self.assertEqual(bfd.load_pages(), {})


class DisplayPathTest(ScratchTreeCase):

    def test_paths_under_the_root_are_shown_relative_and_others_in_full(self):
        self.patch_paths(ROOT=self.root)
        inside = self.root / 'index' / 'field_dictionary.json'
        outside = self.root.parent / (self.root.name + '-elsewhere') / 'x.json'
        self.assertEqual(bfd.display_path(inside), 'index/field_dictionary.json')
        self.assertEqual(bfd.display_path(outside), str(outside))


class BuildArtifactTest(unittest.TestCase):

    PAGES = {
        'z_hop': 'wiki/settings/printer/extruder/printer_extruder_z_hop.md',
        'absolute_correction': 'wiki/settings/printer/motion_ability/absolute_correction.md',
        'machine_max_acceleration_e': 'wiki/settings/printer/motion_ability/machine_max_acceleration_e.md',
        'deretraction_speed': 'wiki/settings/filament/filament/deretraction_speed.md',
    }

    def setUp(self):
        self.records = parse_rows(*FIXTURE_ROWS)
        self.artifact = bfd.build_artifact(self.records, self.PAGES)
        self.by_key = {entry['key']: entry for entry in self.artifact['keys']}

    def test_top_level_fields_name_the_tool_its_source_and_the_reference_data(self):
        self.assertEqual(list(self.artifact), [
            'format_version', 'generated_by', 'source', 'language', 'status', 'scope',
            'source_snapshot', 'sample_versions', 'approval_policy', 'version_policy',
            'references', 'category_labels', 'stats', 'whitelist_candidate_keys', 'keys'])
        self.assertEqual(self.artifact['format_version'], '1.0')
        self.assertEqual(self.artifact['generated_by'], 'tools/kb_index/build_field_dictionary.py')
        self.assertEqual(self.artifact['source'], 'tools/kb_index/field_dictionary.csv')
        self.assertEqual(self.artifact['language'], 'zh-CN')
        self.assertEqual(self.artifact['status'], 'draft')
        self.assertEqual(self.artifact['source_snapshot'], bfd.SOURCE_SNAPSHOT)
        self.assertEqual(self.artifact['sample_versions'], list(bfd.SAMPLE_VERSIONS))
        self.assertEqual(self.artifact['references'], bfd.REFERENCES)
        self.assertEqual(self.artifact['category_labels'], bfd.CATEGORY_LABELS)

    def test_policy_text_covers_every_approval_and_is_kept_as_text(self):
        self.assertEqual(list(self.artifact['approval_policy']), list(bfd.APPROVALS))
        for field in ('scope', 'version_policy', *bfd.APPROVALS):
            with self.subTest(field=field):
                text = self.artifact['approval_policy'][field] if field in bfd.APPROVALS else self.artifact[field]
                self.assertIsInstance(text, str)
                self.assertTrue(text)

    def test_keys_are_sorted_case_insensitively_with_the_capitalised_spelling_first(self):
        self.assertEqual(list(self.by_key), [
            'absolute_correction', 'deretraction_speed', 'filament_deretraction_speed',
            'filament_flow_step_size', 'inherits_group', 'machine_max_acceleration_e',
            'project_schema_version', 'some_gui_key', 'z_hop'])
        # "a" sorts before "B" (case-insensitive) and the capitalised spelling wins the tie.
        keys = [entry['key'] for entry in bfd.build_artifact(
            parse_rows(row(key='c'), row(key='B'), row(key='a'), row(key='A')), {})['keys']]
        self.assertEqual(keys, ['A', 'a', 'B', 'c'])

    def test_banned_entry_drops_the_label_and_turns_empty_alias_cells_into_null(self):
        self.assertEqual(self.artifact['keys'][0], {
            'key': 'absolute_correction', 'alias_of': None, 'alias_kind': None,
            'file': 'project_settings.config', 'type': 'Float', 'default_status': 'static',
            'default_value': '0.0', 'category': 'banned_sla', 'sample_observed': False,
            'source_defined': True, 'definition_source': 'static', 'observed_versions': [],
            'applicable_versions': [], 'approval': 'rejected',
            'approval_note': 'decided on 2026-12-02', 'page': None})

    def test_alias_entry_keeps_its_target_and_kind_but_no_page_of_its_own(self):
        self.assertEqual(self.by_key['filament_deretraction_speed'], {
            'key': 'filament_deretraction_speed', 'alias_of': 'deretraction_speed',
            'alias_kind': 'legacy_prefix', 'file': 'project_settings.config', 'type': 'Float',
            'default_status': 'static', 'default_value': '0.2', 'category': 'whitelist_candidate',
            'sample_observed': True, 'source_defined': True, 'definition_source': 'derived',
            'observed_versions': [], 'applicable_versions': [bfd.VERSION_ALL],
            'approval': 'approved', 'page': None})

    def test_notes_are_added_in_order_before_the_page(self):
        self.assertEqual(self.by_key['z_hop'], {
            'key': 'z_hop', 'alias_of': None, 'alias_kind': None, 'file': 'project_settings.config',
            'type': 'Float', 'default_status': 'static', 'default_value': '0.2',
            'category': 'whitelist_candidate', 'sample_observed': True, 'source_defined': True,
            'definition_source': 'static', 'observed_versions': [],
            'applicable_versions': [bfd.VERSION_ALL], 'approval': 'approved',
            'approval_note': 'ok', 'note': 'checked',
            'page': 'wiki/settings/printer/extruder/printer_extruder_z_hop.md'})
        self.assertEqual(self.by_key['inherits_group'], {
            'key': 'inherits_group', 'alias_of': None, 'alias_kind': None,
            'file': 'project_settings.config', 'type': 'Float', 'default_status': 'static',
            'default_value': '0.2', 'category': 'whitelist_candidate', 'sample_observed': False,
            'source_defined': True, 'definition_source': 'static', 'observed_versions': [],
            'applicable_versions': [], 'approval': 'pending', 'page': None})

    def test_default_value_follows_the_default_status_and_pages_go_to_whitelist_keys_only(self):
        self.assertEqual([(entry['key'], entry['default_value'], entry['page'])
                          for entry in self.artifact['keys']], [
            ('absolute_correction', '0.0', None),
            ('deretraction_speed', '0.2', 'wiki/settings/filament/filament/deretraction_speed.md'),
            ('filament_deretraction_speed', '0.2', None),
            ('filament_flow_step_size', None, None),
            ('inherits_group', '0.2', None),
            ('machine_max_acceleration_e', '1000, 1000',
             'wiki/settings/printer/motion_ability/machine_max_acceleration_e.md'),
            ('project_schema_version', None, None),
            ('some_gui_key', '', None),
            ('z_hop', '0.2', 'wiki/settings/printer/extruder/printer_extruder_z_hop.md'),
        ])

    def test_stats_count_every_bucket_including_the_empty_ones(self):
        self.assertEqual(self.artifact['stats'], {
            'total_keys': 9,
            'whitelist_candidates': 7,
            'whitelist_approved': 5,
            'banned_total': 2,
            'banned_pending_review': 1,
            'source_defined_and_observed': 5,
            'observed_without_source_definition': 1,
            'by_category': {
                'whitelist_candidate': 7, 'banned_sla': 1, 'banned_cli': 0, 'banned_runtime': 0,
                'banned_gui_deprecated': 1, 'banned_preset_internal': 0, 'banned_host_credentials': 0,
            },
            'by_approval': {'pending': 2, 'pending_review': 1, 'banned_draft': 0, 'approved': 5,
                            'rejected': 1},
            'by_definition_source': {'static': 5, 'derived': 1, 'macro': 1, 'runtime': 1, 'unknown': 1},
            'by_alias_kind': {'legacy_prefix': 1, 'macro_declared': 1, 'schema_version': 1},
            'observed_versions': {'2.4.0': 2},
            'pages': {'whitelist_with_page': 3, 'whitelist_without_page': 4},
        })

    def test_whitelist_candidate_keys_are_the_sorted_whitelist_keys(self):
        self.assertEqual(self.artifact['whitelist_candidate_keys'], [
            'deretraction_speed', 'filament_deretraction_speed', 'filament_flow_step_size',
            'inherits_group', 'machine_max_acceleration_e', 'project_schema_version', 'z_hop'])

    def test_render_is_indented_unescaped_json_with_a_final_newline(self):
        label = bfd.CATEGORY_LABELS['banned_sla']
        self.assertEqual(bfd.render({'k': label}), '{\n  "k": "%s"\n}\n' % label)
        self.assertEqual(json.loads(bfd.render(self.artifact)), self.artifact)


class CommandLineTest(ScratchTreeCase):
    """main() as the CI step calls it, on a scratch tree with the path constants patched."""

    ROWS = [
        row(key='layer_height'),
        *ALIAS_ROWS,
        banned('banned_sla', key='absolute_correction', type='Float', default_value='0.0',
               approval='rejected'),
    ]
    SUMMARY = '4 keys | whitelist candidates 3 | banned 1 | aliases 1 legacy + 0 macro + 0 schema\n'
    # Indentation of one field of a record inside the rendered "keys" list.
    ENTRY_INDENT = '      '

    def setUp(self):
        super().setUp()
        self.source = self.root / 'tools' / 'kb_index' / 'field_dictionary.csv'
        self.out = self.root / 'index' / 'field_dictionary.json'
        self.patch_paths(ROOT=self.root, SOURCE_CSV=self.source, OUT_PATH=self.out,
                         SETTINGS_ROOT=self.root / 'wiki' / 'settings')
        self.write('wiki/settings/process/quality/layer_height.md', '# layer_height\n')
        self.write_source(*self.ROWS)

    def write_source(self, *rows):
        self.source.parent.mkdir(parents=True, exist_ok=True)
        self.source.write_bytes(csv_bytes(*rows))

    def run_tool(self, *argv):
        out = io.StringIO()
        with mock.patch.object(sys, 'argv', ['build_field_dictionary.py', *argv]), \
                contextlib.redirect_stdout(out):
            code = bfd.main()
        return code, out.getvalue()

    def test_build_writes_the_artefact_and_prints_where_and_what(self):
        code, out = self.run_tool()
        self.assertEqual((code, out), (0, 'wrote index/field_dictionary.json\n' + self.SUMMARY))
        data = self.out.read_bytes()
        self.assertTrue(data.endswith(b'\n'))
        self.assertNotIn(b'\r', data)
        self.assertEqual(json.loads(data)['stats']['total_keys'], 4)

    def test_check_passes_after_a_build_and_leaves_the_file_alone(self):
        self.run_tool()
        before = self.out.read_bytes()
        code, out = self.run_tool('--check')
        self.assertEqual((code, out), (0, 'field dictionary is up to date: index/field_dictionary.json\n'))
        self.assertEqual(self.out.read_bytes(), before)

    def test_check_reports_a_stale_artefact_with_a_diff_and_leaves_the_file_alone(self):
        self.run_tool()
        before = self.out.read_bytes()
        rows = [row(key='layer_height', type='Integer'), *self.ROWS[1:]]
        self.write_source(*rows)
        code, out = self.run_tool('--check')

        def field(name, value):
            return self.ENTRY_INDENT + f'"{name}": {value},'

        stored_lines = before.decode('utf-8').splitlines()
        key_line = stored_lines.index(field('key', '"layer_height"')) + 1
        context_start = key_line + 1          # the hunk opens three lines above the changed line
        self.assertEqual(code, 1)
        self.assertEqual(out.splitlines(), [
            '--- index/field_dictionary.json',
            '+++ regenerated',
            f'@@ -{context_start},7 +{context_start},7 @@',
            ' ' + field('alias_of', 'null'),
            ' ' + field('alias_kind', 'null'),
            ' ' + field('file', '"project_settings.config"'),
            '-' + field('type', '"Float"'),
            '+' + field('type', '"Integer"'),
            ' ' + field('default_status', '"static"'),
            ' ' + field('default_value', '"0.2"'),
            ' ' + field('category', '"whitelist_candidate"'),
            'field dictionary is stale; run python tools/kb_index/build_field_dictionary.py',
        ])
        self.assertEqual(self.out.read_bytes(), before)

    def test_check_fails_when_the_artefact_is_missing_and_does_not_create_it(self):
        """The failure line carries the raw --out path; only the success lines shorten it."""
        code, out = self.run_tool('--check')
        self.assertEqual((code, out), (1, f'[FAIL] field dictionary missing: {self.out}\n'))
        self.assertFalse(self.out.exists())

    def test_invalid_source_fails_with_the_message_and_writes_nothing(self):
        self.write_source(row(approval='confirmed'))
        code, out = self.run_tool()
        self.assertEqual((code, out), (1, "[FAIL] line 2: invalid approval 'confirmed'\n"))
        self.assertFalse(self.out.exists())

    def test_check_and_import_v0_are_mutually_exclusive_and_touch_nothing(self):
        before = self.source.read_bytes()
        code, out = self.run_tool('--check', '--import-v0')
        self.assertEqual((code, out), (1, '[FAIL] --check and --import-v0 are mutually exclusive\n'))
        self.assertEqual(self.source.read_bytes(), before)
        self.assertFalse(self.out.exists())

    def test_io_errors_end_as_a_failure_line_not_a_traceback(self):
        self.write('index', 'a file where the output folder should be')
        code, out = self.run_tool()
        self.assertEqual(code, 1)
        self.assertTrue(out.startswith('[FAIL] I/O error: '), out)


if __name__ == '__main__':
    unittest.main()
