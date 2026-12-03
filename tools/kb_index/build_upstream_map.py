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
  * section_sha256    SHA-256 of the normalized section Markdown,
  * source_url        GitHub blob URL with the anchor.

Variables on a page before the first H2 (the metadata block) are attributed
to the page H1 title.  Sections are H2-H4 headings; deeper headings (H5/H6)
do not open a new section.  A section body runs up to the next H1-H4 heading;
H5/H6 content stays with its parent section.  The hash is computed over the
heading line plus that body, with CRLF and trailing whitespace stripped, so
it changes when upstream prose changes even if no key moves.  When one key
occurs in several sections, the top-level fields describe the first
occurrence in nav/document order and an ``occurrences`` list records the
additional distinct sections.  Duplicate mentions inside one section collapse
into that one occurrence.

Usage:
  python tools/kb_index/build_upstream_map.py
  python tools/kb_index/build_upstream_map.py --check
  python tools/kb_index/build_upstream_map.py --gap-report
  python tools/kb_index/build_upstream_map.py --gap-report --ours wiki/settings --output gap.md
  python tools/kb_index/build_upstream_map.py --offline C:/checkouts/OrcaSlicer_WIKI
  python tools/kb_index/build_upstream_map.py --check --offline ../OrcaSlicer_WIKI

--check regenerates the map in memory and compares it with
tools/kb_index/upstream_map.json.  It reports added/removed keys, page or
anchor moves, section variable changes, and changed section_sha256 values for
keys whose page/section did not move (upstream prose changed).  It exits 1 on
any difference and never rewrites the file.  meta.generated_at is the only
field ignored by the comparison (source_commit is compared only when both
sides know it).

--gap-report prints a screening report for the local setting pages under
--ours (default wiki/settings).  For every upstream section with mapped keys
it reports word counts, literal 7-word-shingle coverage of the upstream
section by the longest corresponding local key page, and a placeholder flag.
It also lists sections whose text is below 50% represented in the union of
all local settings pages.  The report goes to stdout unless --output FILE is
given.  It only reads local pages.

--offline uses a local OrcaSlicer_WIKI checkout and performs no network I/O.
Markdown pages are looked up at the checkout root first, then under docs_dir
from mkdocs.yml, then under docs/.

Exit codes: 0 success / no drift, 1 drift, stale artefact, or fetch error.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import hashlib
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
USER_AGENT = 'kb-index-upstream-map/0.2 (maintainer tool)'
SETTINGS_PREFIXES = ('printer_settings/', 'material_settings/', 'print_settings/')

FORMAT_VERSION = '0.2'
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
HASH_POLICY = (
    'section_sha256 is the SHA-256 of the section Markdown: heading line plus '
    'body up to the next H1-H4 heading, with CRLF and trailing whitespace '
    'stripped. H5/H6 content stays with its parent section.'
)

SHINGLE_SIZE = 7
UNION_COVERAGE_THRESHOLD = 0.5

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
PLACEHOLDER_RE = re.compile(r'^>\s*Status:\s*placeholder\b', re.M)
TOKEN_RE = re.compile(r"\w+(?:[-'\u2019]\w+)*", re.UNICODE)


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
    """Return upstream main SHA, or None when the GitHub API is unavailable.

    GitHub rate limits and transient API failures are deliberately tolerated:
    the raw-content fetches do not need the commit SHA, so source_commit may
    stay null.  A 403 rate-limit response is handled like any other API error.
    """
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


def normalise_section(lines, start, end):
    """Return deterministic section Markdown: heading plus body, no CRLF."""
    chunk = [line.rstrip() for line in lines[start:end]]
    while chunk and not chunk[-1]:
        chunk.pop()
    return '\n'.join(chunk)


def sha256_text(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def iter_headings(lines):
    """Return H1-H6 headings with line indexes and unique kebab-case slugs."""
    headings = []
    seen_slugs = {}
    in_fence = False
    for index, line in enumerate(lines):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = HEADING_RE.match(line)
        if not match:
            continue
        level = len(match.group(1))
        heading, explicit = split_heading(match.group(2))
        anchor = explicit or slugify(heading)
        anchor = unique_slug(anchor, seen_slugs)
        headings.append({
            'line': index,
            'level': level,
            'heading': heading,
            'anchor': anchor,
        })
    return headings


def parse_page(text):
    """Parse one page into sections and key occurrences.

    Returns (sections, occurrences) where sections maps an anchor to
    {'heading', 'anchor', 'level', 'vars', 'text', 'sha256'} and occurrences
    is a list of (key, anchor) pairs in document order.

    A section body ends at the next H1-H4 heading.  H5/H6 headings do not open
    a section and stay inside the parent body, matching variable attribution.
    """
    lines = text.splitlines()
    headings = iter_headings(lines)

    sections = {}
    section_at_line = {}
    for position, heading in enumerate(headings):
        if heading['level'] > 4:
            continue
        end = len(lines)
        for following in headings[position + 1:]:
            if following['level'] <= 4:
                end = following['line']
                break
        body = normalise_section(lines, heading['line'], end)
        sections[heading['anchor']] = {
            'heading': heading['heading'],
            'anchor': heading['anchor'],
            'level': heading['level'],
            'vars': [],
            'text': body,
            'sha256': sha256_text(body),
        }
        section_at_line[heading['line']] = heading

    occurrences = []
    current_section = None
    fallback_section = None
    in_fence = False
    for index, line in enumerate(lines):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        heading = section_at_line.get(index)
        if heading is not None:
            if heading['level'] == 1:
                fallback_section = heading['anchor']
                current_section = None
            else:
                current_section = heading['anchor']
            continue

        keys = parse_variable_keys(line)
        if not keys:
            continue
        section_id = current_section if current_section is not None else fallback_section
        if section_id is None:
            # Variables before the first H1-H4 heading.
            if '' not in sections:
                end = headings[0]['line'] if headings else len(lines)
                body = normalise_section(lines, 0, end)
                sections[''] = {
                    'heading': '',
                    'anchor': '',
                    'level': 0,
                    'vars': [],
                    'text': body,
                    'sha256': sha256_text(body),
                }
            section_id = ''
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
                'section_sha256': section['sha256'],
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
            'section_hash_policy': HASH_POLICY,
        },
        'keys': keys,
    }


def render(upstream_map):
    return json.dumps(upstream_map, ensure_ascii=False, indent=2) + '\n'


def collect_sections(entries):
    """Reconstruct page#anchor -> {'vars', 'sha256'} from key records."""
    sections = {}
    for entry in entries:
        records = [entry] + entry.get('occurrences', [])
        for record in records:
            page = record.get('upstream_page') or ''
            anchor = record.get('upstream_anchor') or ''
            identity = (page, anchor)
            section_vars = list(record.get('section_vars') or [])
            sha = record.get('section_sha256')
            if identity not in sections:
                sections[identity] = {'vars': section_vars, 'sha256': sha}
                continue
            bucket = sections[identity]
            if not bucket['vars'] and section_vars:
                bucket['vars'] = section_vars
            if bucket['sha256'] is None and sha:
                bucket['sha256'] = sha
    return sections


def collect_section_keys(entries):
    """Reconstruct page#anchor -> keys that mention it, in input order."""
    sections = {}
    for entry in entries:
        key = entry.get('key')
        if not isinstance(key, str):
            continue
        seen = set()
        for record in [entry] + entry.get('occurrences', []):
            identity = (record.get('upstream_page') or '',
                        record.get('upstream_anchor') or '')
            if identity in seen:
                continue
            seen.add(identity)
            bucket = sections.setdefault(identity, [])
            if key not in bucket:
                bucket.append(key)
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
                  'occurrence_policy', 'section_policy', 'section_hash_policy'):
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
    moved_keys = set()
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
            moved_keys.add(key)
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
        before = old_sections[identity]['vars']
        after = new_sections[identity]['vars']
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

    prose_changes = []
    new_section_keys = collect_section_keys(new_keys.values())
    for identity in sorted(set(old_sections) & set(new_sections)):
        old_sha = old_sections[identity].get('sha256')
        new_sha = new_sections[identity].get('sha256')
        if not old_sha or not new_sha or old_sha == new_sha:
            continue
        affected = [key for key in new_section_keys.get(identity, [])
                    if key not in moved_keys]
        if not affected:
            continue
        prose_changes.append(
            '%s (keys: %s): section text changed (%s -> %s)'
            % (section_label(identity), ', '.join(affected),
               old_sha[:12], new_sha[:12])
        )
    if prose_changes:
        problems.append(
            'section prose changes (%d):\n    ' % len(prose_changes)
            + '\n    '.join(prose_changes)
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


# ---------------------------------------------------------------------------
# Gap report
# ---------------------------------------------------------------------------


def word_count(text):
    """Approximate word count over Unicode word tokens."""
    return len(TOKEN_RE.findall(text))


def shingle_set(text, size=SHINGLE_SIZE):
    """Return the set of literal token n-grams (short text -> one shingle)."""
    tokens = TOKEN_RE.findall(text.lower())
    if not tokens:
        return set()
    if len(tokens) <= size:
        return {tuple(tokens)}
    return {tuple(tokens[index:index + size])
            for index in range(len(tokens) - size + 1)}


def coverage_fraction(upstream_shingles, ours_shingles):
    """Fraction of upstream shingles present in the comparison set."""
    if not upstream_shingles:
        return 1.0
    return len(upstream_shingles & ours_shingles) / len(upstream_shingles)


def display_path(path):
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return path.resolve().as_posix()


def load_local_index(ours_dir):
    """Index local settings pages by lower-case filename stem."""
    if not ours_dir.is_dir():
        raise UpstreamError(f'local settings directory not found: {ours_dir}')
    index = {}
    duplicates = []
    for path in sorted(ours_dir.rglob('*.md')):
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding='utf-8')
        except (OSError, UnicodeDecodeError) as exc:
            raise UpstreamError(f'cannot read {path}: {exc}') from exc
        stem = path.stem.lower()
        if stem in index:
            duplicates.append(display_path(path))
            continue
        index[stem] = {
            'path': path,
            'display': display_path(path),
            'words': word_count(text),
            'shingles': shingle_set(text),
            'placeholder': bool(PLACEHOLDER_RE.search(text)),
        }
    if duplicates:
        print('note: duplicate local page stems ignored: %s'
              % ', '.join(duplicates[:5]), file=sys.stderr)
    return index


def gather_upstream_sections(pages):
    """Return page#anchor -> section text and mapped keys, in document order."""
    sections = {}
    order = []
    for page, text in pages:
        parsed, occurrences = parse_page(text)
        for key, section_id in occurrences:
            identity = (page, section_id)
            if identity not in sections:
                section = parsed[section_id]
                sections[identity] = {
                    'page': page,
                    'anchor': section_id,
                    'heading': section['heading'],
                    'text': section['text'],
                    'keys': [],
                }
                order.append(identity)
            bucket = sections[identity]['keys']
            if key not in bucket:
                bucket.append(key)
    return sections, order


def markdown_cell(value):
    """Escape one value for a Markdown table cell."""
    return str(value).replace('|', '\\|').replace('\n', ' ')


def select_local_page(keys, local_index):
    """Return the longest corresponding local key page, path breaks ties."""
    candidates = []
    seen_paths = set()
    for key in keys:
        item = local_index.get(key.lower())
        if item is None or item['display'] in seen_paths:
            continue
        seen_paths.add(item['display'])
        candidates.append(item)
    if not candidates:
        return None
    return sorted(candidates,
                  key=lambda item: (-item['words'], item['display']))[0]


def score_gap_section(identity, section, local_index, union_shingles):
    """Return the section table row and an optional union coverage row."""
    section_shingles = shingle_set(section['text'])
    selected = select_local_page(section['keys'], local_index)
    if selected is not None:
        coverage = coverage_fraction(section_shingles, selected['shingles'])
        ours_words = selected['words']
        local_page = selected['display']
        placeholder = 'yes' if selected['placeholder'] else 'no'
    else:
        coverage = 0.0
        ours_words = 0
        local_page = '-'
        placeholder = '-'

    key_label = ', '.join(f'`{key}`' for key in section['keys'])
    label = section_label(identity)
    row = {
        'coverage': coverage,
        'keys': key_label,
        'label': label,
        'upstream_words': word_count(section['text']),
        'ours_words': ours_words,
        'local_page': local_page,
        'placeholder': placeholder,
    }
    union_coverage = coverage_fraction(section_shingles, union_shingles)
    union_row = None
    if union_coverage < UNION_COVERAGE_THRESHOLD:
        union_row = {
            'coverage': union_coverage,
            'keys': key_label,
            'label': label,
        }
    return row, union_row


def render_gap_report(rows, union_rows, ours_dir, local_pages, commit):
    """Render the Markdown gap report from scored rows."""
    lines = [
        '# Upstream settings gap report',
        '',
        '- Upstream: `OrcaSlicer_WIKI` @ `main` (commit: `%s`)' % commit,
        '- Local settings root: `%s` (%d pages)'
        % (display_path(ours_dir), local_pages),
        '- Mapped upstream sections: %d' % len(rows),
        '- Coverage: literal %d-word-shingle containment (a screening metric, '
        'not semantic proof)' % SHINGLE_SIZE,
        '- Ours words: longest corresponding local key page; coverage is '
        'measured against that same page',
        '- Multi-key sections: only the longest page is scored above; shared '
        'text on the other pages counts only in union coverage',
        '',
        '## Section coverage (worst first)',
        '',
        '| Coverage | Key(s) | Upstream page#anchor | Upstream words '
        '| Ours words | Local page | Placeholder |',
        '|---:|---|---|---:|---:|---|---|',
    ]
    for row in rows:
        lines.append(
            '| %.1f%% | %s | %s | %d | %d | %s | %s |'
            % (row['coverage'] * 100, markdown_cell(row['keys']),
               markdown_cell(row['label']), row['upstream_words'],
               row['ours_words'], markdown_cell(row['local_page']),
               row['placeholder'])
        )

    lines.extend([
        '',
        '## Union coverage',
        '',
        'Sections below %d%% when their shingles are checked against the union '
        'of all local settings pages (shared reference pages count): %d of %d.'
        % (int(UNION_COVERAGE_THRESHOLD * 100), len(union_rows), len(rows)),
        '',
    ])
    if union_rows:
        lines.extend([
            '| Union coverage | Key(s) | Upstream page#anchor |',
            '|---:|---|---|',
        ])
        for row in union_rows:
            lines.append(
                '| %.1f%% | %s | %s |'
                % (row['coverage'] * 100, markdown_cell(row['keys']),
                   markdown_cell(row['label']))
            )
    else:
        lines.append('All mapped sections reach at least %d%% union coverage.'
                     % int(UNION_COVERAGE_THRESHOLD * 100))
    return '\n'.join(lines) + '\n'


def build_gap_report(pages, upstream_map, ours_dir):
    """Render the Markdown gap report for local settings pages."""
    sections, order = gather_upstream_sections(pages)
    if not sections:
        raise UpstreamError('no upstream sections with mapped keys')
    local_index = load_local_index(ours_dir)

    union_shingles = set()
    for item in local_index.values():
        union_shingles |= item['shingles']

    rows = []
    union_rows = []
    for identity in order:
        row, union_row = score_gap_section(
            identity, sections[identity], local_index, union_shingles)
        rows.append(row)
        if union_row is not None:
            union_rows.append(union_row)

    rows.sort(key=lambda row: (row['coverage'], row['label'], row['keys']))
    union_rows.sort(key=lambda row: (row['coverage'], row['label'], row['keys']))

    return render_gap_report(
        rows, union_rows, ours_dir, len(local_index),
        upstream_map['meta'].get('source_commit') or 'unknown')


def main():
    parser = argparse.ArgumentParser(
        description='Map upstream OrcaSlicer wiki settings keys and detect drift.'
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        '--check',
        action='store_true',
        help='compare with tools/kb_index/upstream_map.json; do not rewrite it',
    )
    mode.add_argument(
        '--gap-report',
        action='store_true',
        help='report local settings coverage against upstream sections',
    )
    parser.add_argument(
        '--offline',
        metavar='DIR',
        help='read from a local OrcaSlicer_WIKI checkout instead of the network',
    )
    parser.add_argument(
        '--ours',
        metavar='DIR',
        help='local settings root for --gap-report (default: wiki/settings)',
    )
    parser.add_argument(
        '--output',
        metavar='FILE',
        help='write --gap-report Markdown to FILE instead of stdout',
    )
    args = parser.parse_args()

    if args.ours and not args.gap_report:
        parser.error('--ours requires --gap-report')
    if args.output and not args.gap_report:
        parser.error('--output requires --gap-report')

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

    if args.gap_report:
        ours_dir = (Path(args.ours).expanduser() if args.ours
                    else ROOT / 'wiki' / 'settings')
        try:
            report = build_gap_report(pages, upstream_map, ours_dir.resolve())
        except UpstreamError as exc:
            print(f'error: {exc}', file=sys.stderr)
            return 1
        if args.output:
            output_path = Path(args.output).expanduser()
            try:
                output_path.parent.mkdir(parents=True, exist_ok=True)
                with open(output_path, 'w', encoding='utf-8', newline='\n') as handle:
                    handle.write(report)
            except OSError as exc:
                print(f'error: cannot write {output_path}: {exc}', file=sys.stderr)
                return 1
            print(f'wrote {output_path}')
        else:
            print(report, end='')
        return 0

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
