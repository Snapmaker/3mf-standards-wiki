#!/usr/bin/env python3
"""Map upstream OrcaSlicer wiki settings keys to pages and section anchors.

This is a maintainer-only drift checker for the setting key pages under
wiki/settings/.  It reads the upstream mkdocs navigation, fetches the three
settings sections (printer_settings/, material_settings/, print_settings/),
and records where each documented variable lives:

  * upstream_page     repo-relative Markdown path,
  * upstream_heading  nearest H1/H2/H3/H4 heading,
  * upstream_anchor   GitHub/MkDocs kebab-case slug of that heading,
  * section_vars      all variables in the same section, document order,
  * source_url        GitHub blob URL with the anchor.

Variables on a page before the first H2 (the metadata block) are attributed
to the page H1 title.  Sections are H2-H4 headings; deeper headings (H5/H6)
do not open a new section.  When one key occurs in several sections, the
top-level fields describe the first occurrence in nav/document order and an
``occurrences`` list records the additional distinct sections.  Duplicate
mentions inside one section collapse into that one occurrence.

Usage:
  python tools/kb_index/build_upstream_map.py
  python tools/kb_index/build_upstream_map.py --check
  python tools/kb_index/build_upstream_map.py --offline C:/checkouts/OrcaSlicer_WIKI
  python tools/kb_index/build_upstream_map.py --check --offline ../OrcaSlicer_WIKI

--check regenerates the map in memory and compares it with
tools/kb_index/upstream_map.json.  It reports added/removed keys, page or
anchor moves, and section variable changes, exits 1 on any difference, and
never rewrites the file.  meta.generated_at is the only field ignored by the
comparison (source_commit is compared only when both sides know it).

--offline uses a local OrcaSlicer_WIKI checkout and performs no network I/O.
Markdown pages are looked up at the checkout root first, then under docs_dir
from mkdocs.yml, then under docs/.

Exit codes: 0 success / no drift, 1 drift, stale artefact, or fetch error.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import http.client
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[2]
OUT_PATH = ROOT / 'tools' / 'kb_index' / 'upstream_map.json'

REPO = 'OrcaSlicer/OrcaSlicer_WIKI'
REF = 'main'
RAW_BASE = f'https://raw.githubusercontent.com/{REPO}/{REF}/'
BLOB_BASE = f'https://github.com/{REPO}/blob/{REF}/'
COMMIT_API = f'https://api.github.com/repos/{REPO}/commits/{REF}'
USER_AGENT = 'kb-index-upstream-map/0.1 (maintainer tool)'
SETTINGS_PREFIXES = ('printer_settings/', 'material_settings/', 'print_settings/')

FORMAT_VERSION = '0.1'
GENERATED_BY = 'tools/kb_index/build_upstream_map.py'
OCCURRENCE_POLICY = (
    'Top-level fields describe the first distinct section occurrence in nav '
    'and document order; occurrences lists any additional distinct sections. '
    'Duplicate mentions inside one section are collapsed.'
)
SECTION_POLICY = (
    'Sections are H2-H4 headings; variables before the first H2 use the page '
    'H1 title. Anchors follow GitHub kebab-case slugs with -1/-2 de-duplication.'
)

HEADING_RE = re.compile(r'^(#{1,6})\s+(.*?)\s*$')
FENCE_RE = re.compile(r'^\s*(?:```|~~~)')
VARIABLE_RE = re.compile(r'\[Variables?\]\s*(?:\([^)]*\))?\s*:\s*(.+)$')
BACKTICK_RE = re.compile(r'`([^`]+)`')
BRACKET_SUFFIX_RE = re.compile(r'\[[^\]]+\]$')
KEY_RE = re.compile(r'^[A-Za-z0-9_][A-Za-z0-9_.-]*$')
EXPLICIT_ID_RE = re.compile(r'\s*\{#([^}]+)\}\s*$')
CLOSING_HASH_RE = re.compile(r'\s+#+\s*$')
IMAGE_RE = re.compile(r'!\[([^\]]*)\]\([^)]*\)')
LINK_RE = re.compile(r'\[([^\]]*)\]\([^)]*\)')
HTML_TAG_RE = re.compile(r'<[^>]+>')
DOCS_DIR_RE = re.compile(r'^docs_dir:\s*(.+?)\s*$', re.M)
SHA_RE = re.compile(r'^[0-9a-f]{40}$')


class UpstreamError(Exception):
    """A user-facing error while reading upstream or offline input."""


def fetch_text(url, timeout=30, attempts=3):
    """Fetch one URL as UTF-8 text, retrying transient network failures."""
    last = None
    for attempt in range(attempts):
        request = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                data = response.read()
        except urllib.error.HTTPError as exc:
            last = f'HTTP {exc.code} {exc.reason}'
            if exc.code in (429, 500, 502, 503, 504) and attempt + 1 < attempts:
                time.sleep(2 ** attempt)
                continue
            raise UpstreamError(f'failed to fetch {url}: {last}') from exc
        except (urllib.error.URLError, TimeoutError, OSError,
                http.client.HTTPException) as exc:
            last = str(exc)
            if attempt + 1 < attempts:
                time.sleep(2 ** attempt)
                continue
            raise UpstreamError(f'failed to fetch {url}: {last}') from exc
        try:
            return data.decode('utf-8')
        except UnicodeDecodeError as exc:
            raise UpstreamError(f'failed to decode {url} as UTF-8: {exc}') from exc
    raise UpstreamError(f'failed to fetch {url}: {last}')


def fetch_source_commit():
    """Return upstream main SHA, or None when the GitHub API is unavailable."""
    request = urllib.request.Request(
        COMMIT_API,
        headers={
            'User-Agent': USER_AGENT,
            'Accept': 'application/vnd.github+json',
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            payload = json.load(response)
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError,
            OSError, ValueError):
        return None
    sha = payload.get('sha') if isinstance(payload, dict) else None
    return sha if isinstance(sha, str) and SHA_RE.match(sha) else None


def yaml_scalar(value):
    """Unquote one simple YAML scalar used by mkdocs.yml."""
    value = value.strip()
    if not value:
        return ''
    if value[0] == '"':
        try:
            parsed, _end = json.JSONDecoder().raw_decode(value)
            if isinstance(parsed, str):
                return parsed
        except ValueError:
            pass
    elif value[0] == "'":
        chars = []
        index = 1
        while index < len(value):
            char = value[index]
            if char == "'":
                if index + 1 < len(value) and value[index + 1] == "'":
                    chars.append("'")
                    index += 2
                    continue
                return ''.join(chars)
            chars.append(char)
            index += 1
    # Strip an unquoted trailing comment.
    if ' #' in value:
        value = value.split(' #', 1)[0].rstrip()
    return value


def split_nav_item(line):
    """Split '- Title: value' at the first colon outside quotes."""
    match = re.match(r'^\s*-\s+(.*)$', line)
    if not match:
        return None
    body = match.group(1).rstrip()
    in_single = False
    in_double = False
    for index, char in enumerate(body):
        if char == '"' and not in_single:
            in_double = not in_double
        elif char == "'" and not in_double:
            in_single = not in_single
        elif char == ':' and not in_single and not in_double:
            title = yaml_scalar(body[:index])
            value = yaml_scalar(body[index + 1:])
            return title, value
    return None


def safe_settings_path(path):
    """Whitelist repo-relative settings Markdown paths from untrusted nav."""
    if not path or '\x00' in path or '\\' in path:
        return False
    if not path.startswith(SETTINGS_PREFIXES) or not path.endswith('.md'):
        return False
    pure = PurePosixPath(path)
    return not pure.is_absolute() and '..' not in pure.parts


def parse_nav(mkdocs_text):
    """Return settings page paths from mkdocs.yml nav, preserving nav order."""
    lines = mkdocs_text.splitlines()
    start = None
    for index, line in enumerate(lines):
        if re.match(r'^nav:\s*(?:#.*)?$', line):
            start = index + 1
            break
    if start is None:
        raise UpstreamError('mkdocs.yml has no nav: section')

    paths = []
    seen = set()
    for line in lines[start:]:
        stripped = line.strip()
        if not stripped or stripped.startswith('#'):
            continue
        if not line[0].isspace() and not line.startswith('-'):
            break
        item = split_nav_item(line)
        if not item:
            continue
        _title, value = item
        if not safe_settings_path(value):
            continue
        if value not in seen:
            seen.add(value)
            paths.append(value)
    if not paths:
        raise UpstreamError('no printer/material/print settings pages found in nav')
    return paths


def parse_docs_dir(mkdocs_text):
    """Return docs_dir from mkdocs.yml when it is a safe relative path."""
    match = DOCS_DIR_RE.search(mkdocs_text)
    if not match:
        return None
    value = yaml_scalar(match.group(1))
    if not value or value == '.':
        return None
    if value.startswith(('/', '\\')) or re.match(r'^[A-Za-z]:', value):
        return None
    if '..' in PurePosixPath(value.replace('\\', '/')).parts:
        return None
    return value


def clean_heading(text):
    """Strip Markdown formatting from a heading, keeping readable text."""
    text = IMAGE_RE.sub('', text)
    text = LINK_RE.sub(lambda m: m.group(1), text)
    text = HTML_TAG_RE.sub('', text)
    text = text.replace('`', '').replace('*', '')
    return text.strip()


def split_heading(text):
    """Return (clean heading text, explicit anchor or None)."""
    text = CLOSING_HASH_RE.sub('', text.strip())
    match = EXPLICIT_ID_RE.search(text)
    if match:
        return clean_heading(text[:match.start()]), match.group(1).strip() or None
    return clean_heading(text), None


def slugify(text):
    """Approximate GitHub/MkDocs kebab-case slugs, including Unicode."""
    out = []
    for char in text.strip().lower():
        if char.isspace() or char == '-':
            out.append('-')
            continue
        category = unicodedata.category(char)
        if category[0] in ('L', 'N', 'M') or category == 'Pc':
            out.append(char)
    return ''.join(out)


def unique_slug(base, seen):
    """De-duplicate repeated heading slugs as -1, -2, ... ."""
    if not base:
        return base
    count = seen.get(base, 0)
    seen[base] = count + 1
    return base if count == 0 else f'{base}-{count}'


def normalise_key(raw):
    """Strip [extruder_idx]-style suffixes and validate the key shape."""
    key = BRACKET_SUFFIX_RE.sub('', raw.strip()).strip()
    return key if KEY_RE.match(key) else None


def parse_variable_keys(line):
    """Extract backticked setting keys from a [Variable]/[Variables] line."""
    match = VARIABLE_RE.search(line)
    if not match:
        return []
    keys = []
    for raw in BACKTICK_RE.findall(match.group(1)):
        key = normalise_key(raw)
        if key:
            keys.append(key)
    return keys


def source_url(page, anchor):
    url = BLOB_BASE + urllib.parse.quote(page, safe='/')
    if anchor:
        url += '#' + urllib.parse.quote(anchor, safe='-_')
    return url


def parse_page(text):
    """Parse one page into sections and key occurrences.

    Returns (sections, occurrences) where sections maps an anchor to
    {'heading', 'anchor', 'level', 'vars'} and occurrences is a list of
    (key, anchor) pairs in document order.
    """
    sections = {}
    occurrences = []
    seen_slugs = {}
    current_section = None
    fallback_section = None
    in_fence = False

    def ensure_section(heading, anchor, level):
        if anchor not in sections:
            sections[anchor] = {
                'heading': heading,
                'anchor': anchor,
                'level': level,
                'vars': [],
            }
        return anchor

    for line in text.splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        heading_match = HEADING_RE.match(line)
        if heading_match:
            level = len(heading_match.group(1))
            heading, explicit = split_heading(heading_match.group(2))
            anchor = explicit or slugify(heading)
            anchor = unique_slug(anchor, seen_slugs)
            if level == 1:
                fallback_section = ensure_section(heading, anchor, level)
                current_section = None
            elif level <= 4:
                current_section = ensure_section(heading, anchor, level)
            # H5/H6 still consume a slug but do not open a new section.
            continue

        keys = parse_variable_keys(line)
        if not keys:
            continue
        section_id = current_section if current_section is not None else fallback_section
        if section_id is None:
            section_id = ensure_section('', '', 0)
        section = sections[section_id]
        for key in keys:
            if key not in section['vars']:
                section['vars'].append(key)
            occurrences.append((key, section_id))

    return sections, occurrences


def load_pages_online():
    """Fetch mkdocs.yml and all settings pages from upstream main."""
    mkdocs_text = fetch_text(RAW_BASE + 'mkdocs.yml')
    paths = parse_nav(mkdocs_text)

    def fetch_page(page):
        try:
            url = RAW_BASE + urllib.parse.quote(page, safe='/')
            return page, fetch_text(url), None
        except UpstreamError as exc:
            return page, None, str(exc)

    workers = min(8, len(paths))
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        for page, text, error in pool.map(fetch_page, paths):
            results.append((page, text, error))

    errors = [(page, error) for page, _text, error in results if error]
    if errors:
        details = '; '.join(f'{page}: {error}' for page, error in errors)
        raise UpstreamError(f'failed to fetch {len(errors)} upstream page(s): {details}')

    pages = [(page, text) for page, text, _error in results]
    commit = fetch_source_commit()
    if commit is None:
        print('note: source commit unavailable; meta.source_commit is null',
              file=sys.stderr)
    return pages, commit


def resolve_offline_page(offline_dir, docs_dir, page):
    roots = [offline_dir]
    if docs_dir:
        roots.append(offline_dir / docs_dir)
    roots.append(offline_dir / 'docs')

    seen = set()
    for root in roots:
        candidate = (root / page).resolve()
        if candidate in seen:
            continue
        seen.add(candidate)
        try:
            candidate.relative_to(offline_dir)
        except ValueError:
            continue
        if candidate.is_file():
            return candidate
    return None


def load_pages_offline(offline_dir):
    """Read mkdocs.yml and all settings pages from a local checkout."""
    if not offline_dir.is_dir():
        raise UpstreamError(f'offline checkout is not a directory: {offline_dir}')
    mkdocs_path = offline_dir / 'mkdocs.yml'
    if not mkdocs_path.is_file():
        raise UpstreamError(f'offline checkout has no mkdocs.yml: {mkdocs_path}')
    try:
        mkdocs_text = mkdocs_path.read_text(encoding='utf-8')
    except (OSError, UnicodeDecodeError) as exc:
        raise UpstreamError(f'cannot read {mkdocs_path}: {exc}') from exc

    paths = parse_nav(mkdocs_text)
    docs_dir = parse_docs_dir(mkdocs_text)
    missing = []
    pages = []
    for page in paths:
        path = resolve_offline_page(offline_dir, docs_dir, page)
        if path is None:
            missing.append(page)
            continue
        try:
            pages.append((page, path.read_text(encoding='utf-8')))
        except (OSError, UnicodeDecodeError) as exc:
            raise UpstreamError(f'cannot read {path}: {exc}') from exc
    if missing:
        raise UpstreamError(
            'offline checkout is missing %d page(s): %s'
            % (len(missing), ', '.join(missing[:5]))
        )
    return pages, None


def build_map(pages, source_commit):
    """Build the deterministic upstream map dictionary."""
    by_key = {}
    for page, text in pages:
        sections, occurrences = parse_page(text)
        for key, section_id in occurrences:
            section = sections[section_id]
            record = {
                'upstream_page': page,
                'upstream_heading': section['heading'],
                'upstream_anchor': section['anchor'],
                'section_vars': list(section['vars']),
                'source_url': source_url(page, section['anchor']),
            }
            records = by_key.setdefault(key, [])
            identity = (page, section['anchor'])
            if any((item['upstream_page'], item['upstream_anchor']) == identity
                   for item in records):
                continue
            records.append(record)

    keys = []
    for key in sorted(by_key):
        records = by_key[key]
        entry = {'key': key}
        entry.update(records[0])
        if len(records) > 1:
            entry['occurrences'] = records[1:]
        keys.append(entry)

    if not keys:
        raise UpstreamError('no setting keys parsed; upstream markup may have changed')

    duplicate_keys = sum(1 for entry in keys if 'occurrences' in entry)
    mapped_keys = sum(1 for entry in keys if entry['upstream_page'])
    return {
        'format_version': FORMAT_VERSION,
        'generated_by': GENERATED_BY,
        'meta': {
            'generated_at': datetime.datetime.now(datetime.timezone.utc)
            .strftime('%Y-%m-%dT%H:%M:%SZ'),
            'source_repo': f'https://github.com/{REPO}',
            'source_ref': REF,
            'source_commit': source_commit,
            'upstream_pages': len(pages),
            'upstream_keys': len(keys),
            'mapped_keys': mapped_keys,
            'duplicate_keys': duplicate_keys,
            'occurrence_policy': OCCURRENCE_POLICY,
            'section_policy': SECTION_POLICY,
        },
        'keys': keys,
    }


def render(upstream_map):
    return json.dumps(upstream_map, ensure_ascii=False, indent=2) + '\n'


def collect_sections(entries):
    """Reconstruct page#anchor -> section_vars from key records."""
    sections = {}
    for entry in entries:
        records = [entry] + entry.get('occurrences', [])
        for record in records:
            page = record.get('upstream_page') or ''
            anchor = record.get('upstream_anchor') or ''
            identity = (page, anchor)
            section_vars = record.get('section_vars') or []
            sections.setdefault(identity, list(section_vars))
    return sections


def section_label(identity):
    page, anchor = identity
    return f'{page}#{anchor}' if anchor else page


def format_items(items, limit=12):
    items = list(items)
    shown = ', '.join(items[:limit])
    if len(items) > limit:
        shown += f' ... (+{len(items) - limit})'
    return shown


def compare_maps(stored, fresh):
    """Return a list of human-readable drift descriptions."""
    old_meta = stored.get('meta') if isinstance(stored.get('meta'), dict) else {}
    new_meta = fresh['meta']
    problems = []

    for field in ('format_version', 'generated_by'):
        if stored.get(field) != fresh.get(field):
            problems.append(
                f'{field}: {stored.get(field)!r} -> {fresh.get(field)!r}'
            )
    for field in ('source_repo', 'source_ref', 'upstream_pages',
                  'upstream_keys', 'mapped_keys', 'duplicate_keys',
                  'occurrence_policy', 'section_policy'):
        if old_meta.get(field) != new_meta.get(field):
            problems.append(
                f'meta.{field}: {old_meta.get(field)!r} -> {new_meta.get(field)!r}'
            )
    if (old_meta.get('source_commit') and new_meta.get('source_commit')
            and old_meta['source_commit'] != new_meta['source_commit']):
        problems.append(
            'meta.source_commit: %s -> %s'
            % (old_meta['source_commit'], new_meta['source_commit'])
        )

    old_keys = {}
    for entry in stored.get('keys', []):
        if isinstance(entry, dict) and isinstance(entry.get('key'), str):
            old_keys[entry['key']] = entry
    new_keys = {entry['key']: entry for entry in fresh['keys']}

    added = sorted(set(new_keys) - set(old_keys))
    removed = sorted(set(old_keys) - set(new_keys))
    if added:
        problems.append(f'added keys ({len(added)}): {format_items(added)}')
    if removed:
        problems.append(f'removed keys ({len(removed)}): {format_items(removed)}')

    moves = []
    for key in sorted(set(old_keys) & set(new_keys)):
        old_entry = old_keys[key]
        new_entry = new_keys[key]
        changes = []
        for field in ('upstream_page', 'upstream_heading', 'upstream_anchor'):
            if old_entry.get(field) != new_entry.get(field):
                changes.append(
                    f'{field}: {old_entry.get(field)!r} -> {new_entry.get(field)!r}'
                )
        old_occurrences = [
            (record.get('upstream_page'), record.get('upstream_anchor'))
            for record in [old_entry] + old_entry.get('occurrences', [])
        ]
        new_occurrences = [
            (record.get('upstream_page'), record.get('upstream_anchor'))
            for record in [new_entry] + new_entry.get('occurrences', [])
        ]
        if old_occurrences != new_occurrences:
            changes.append(
                'occurrences: %s -> %s'
                % ([section_label(item) for item in old_occurrences],
                   [section_label(item) for item in new_occurrences])
            )
        if changes:
            moves.append(f'{key}: ' + '; '.join(changes))
    if moves:
        problems.append(f'key moves ({len(moves)}):\n    ' + '\n    '.join(moves))

    old_sections = collect_sections(old_keys.values())
    new_sections = collect_sections(new_keys.values())
    section_added = sorted(set(new_sections) - set(old_sections))
    section_removed = sorted(set(old_sections) - set(new_sections))
    if section_added:
        problems.append(
            'added sections (%d): %s'
            % (len(section_added), format_items(section_label(x) for x in section_added))
        )
    if section_removed:
        problems.append(
            'removed sections (%d): %s'
            % (len(section_removed),
               format_items(section_label(x) for x in section_removed))
        )

    section_changes = []
    for identity in sorted(set(old_sections) & set(new_sections)):
        before = old_sections[identity]
        after = new_sections[identity]
        if before == after:
            continue
        added_vars = [var for var in after if var not in before]
        removed_vars = [var for var in before if var not in after]
        if added_vars or removed_vars:
            section_changes.append(
                '%s: added [%s]; removed [%s]'
                % (section_label(identity), ', '.join(added_vars),
                   ', '.join(removed_vars))
            )
        else:
            section_changes.append(
                '%s: variable order changed' % section_label(identity)
            )
    if section_changes:
        problems.append(
            'section variable changes (%d):\n    ' % len(section_changes)
            + '\n    '.join(section_changes)
        )

    return problems


def load_stored(path):
    if not path.exists():
        raise UpstreamError(f'upstream map missing: {path}')
    try:
        payload = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        raise UpstreamError(f'cannot read {path}: {exc}') from exc
    if not isinstance(payload, dict) or not isinstance(payload.get('keys'), list):
        raise UpstreamError(f'malformed upstream map: {path}')
    return payload


def main():
    parser = argparse.ArgumentParser(
        description='Map upstream OrcaSlicer wiki settings keys and detect drift.'
    )
    parser.add_argument(
        '--check',
        action='store_true',
        help='compare with tools/kb_index/upstream_map.json; do not rewrite it',
    )
    parser.add_argument(
        '--offline',
        metavar='DIR',
        help='read from a local OrcaSlicer_WIKI checkout instead of the network',
    )
    args = parser.parse_args()

    try:
        if args.offline:
            offline_dir = Path(args.offline).expanduser().resolve()
            pages, commit = load_pages_offline(offline_dir)
        else:
            pages, commit = load_pages_online()
        upstream_map = build_map(pages, commit)
    except UpstreamError as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 1

    meta = upstream_map['meta']
    if args.check:
        try:
            stored = load_stored(OUT_PATH)
        except UpstreamError as exc:
            print(f'error: {exc}', file=sys.stderr)
            return 1
        problems = compare_maps(stored, upstream_map)
        if problems:
            print('upstream map drift detected:')
            for problem in problems:
                print('  ' + problem)
            print('run python tools/kb_index/build_upstream_map.py to regenerate')
            return 1
        print(
            'upstream map is up to date: %d pages, %d keys'
            % (meta['upstream_pages'], meta['upstream_keys'])
        )
        return 0

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    text = render(upstream_map)
    with open(OUT_PATH, 'w', encoding='utf-8', newline='\n') as handle:
        handle.write(text)
    print(
        'wrote %s pages: %d keys: %d'
        % (OUT_PATH.relative_to(ROOT).as_posix(), meta['upstream_pages'],
           meta['upstream_keys'])
    )
    return 0


if __name__ == '__main__':
    sys.exit(main())
