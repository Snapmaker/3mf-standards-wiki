#!/usr/bin/env python3
"""Keep the draft notice on every wiki page in sync with spec_meta.json.

The wiki is published before a technical documentation review, so every page
tells readers what it is.  The wording lives in one place, the
``draft_notice`` object of spec_meta.json: the GitHub alert marker and the
quoted lines for each page language.  This tool copies it onto the pages:

  * pages under wiki/settings/ take the English text, pages under
    wiki/specification/ and wiki/preset/ the specification text, and every
    other page the Chinese text;
  * on a settings key page the alert sits between the Location/Visibility
    block and the ``---`` rule; on any other page it sits directly below the
    breadcrumb;
  * wiki/home.md is skipped because it carries its own callout.

Whether a page carries the notice follows the status recorded in
spec_meta.json: a specification or page family whose status is not ``draft``
must not carry it, and pages that spec_meta.json does not list (the settings
pages) are unreviewed.  The tool inserts, rewrites or removes the alert so
that the pages match the recorded status.

Usage:
  python tools/kb_index/draft_notice.py [PATH ...]
  python tools/kb_index/draft_notice.py --check [PATH ...]

PATH limits the run to the given files or directories; the default is wiki/.
--check compares the pages with the expected state in memory and exits 1
when any page differs.  It never writes.
"""

import argparse
import json
import re
import sys
from pathlib import Path

import build_index

ROOT = Path(__file__).resolve().parents[2]
WIKI = ROOT / 'wiki'
SPEC_META = ROOT / 'tools' / 'kb_index' / 'spec_meta.json'
HOME = 'wiki/home.md'
SETTINGS_DIR = 'wiki/settings/'
SPEC_DIRS = ('wiki/specification/', 'wiki/preset/')
LANGS = ('en', 'spec', 'zh')
DRAFT = 'draft'
BREADCRUMB_PREFIX = '← '
ALERT_MARKER_RE = re.compile(r'^> \[![A-Z]+\]$')

FAILURES = {
    'inserted': 'draft notice is missing',
    'rewritten': 'draft notice text is outdated',
    'removed': 'draft notice present although the recorded status is not draft',
}


class Page:
    """A page as its lines plus the line ending each of them had.

    The wiki has CRLF pages, LF pages and, after edits on Windows, pages that
    mix both.  splitlines() splits on every kind of ending, and keeping the
    ending next to each line lets the page be written back exactly as it
    was, line by line, with only the notice changed.
    """

    def __init__(self, text):
        self.lines = []
        self.endings = []
        for part in text.splitlines(keepends=True):
            body = part.rstrip('\r\n')
            self.lines.append(body)
            self.endings.append(part[len(body):])

    def insert(self, index, block):
        """Insert ``block`` before line ``index``; new lines take the ending of their neighbour."""
        ending = (next((e for e in self.endings[max(index - 1, 0):index] if e), '')
                  or next((e for e in self.endings if e), '\n'))
        if index > 0 and not self.endings[index - 1]:
            self.endings[index - 1] = ending  # the unterminated last line is no longer last
        self.lines[index:index] = block
        self.endings[index:index] = [ending] * len(block)

    def delete(self, start, stop):
        del self.lines[start:stop]
        del self.endings[start:stop]

    def text(self):
        return ''.join(line + ending for line, ending in zip(self.lines, self.endings))


def notice_lines(rel, notices):
    """The quoted lines of the notice for one page, without the alert marker."""
    if rel.startswith(SETTINGS_DIR):
        return notices['en']
    if rel.startswith(SPEC_DIRS):
        return notices['spec']
    return notices['zh']


def notice_block(rel, notices):
    return ['> ' + notices['alert']] + ['> ' + line for line in notice_lines(rel, notices)]


def notice_labels(notices):
    """Leading label of each notice text, e.g. "Documentation status"."""
    labels = []
    for lang in LANGS:
        label = re.split(r'[:：]', notices[lang][0].lstrip('*'), maxsplit=1)[0].strip()
        if label and label not in labels:
            labels.append(label)
    return labels


def notice_regex(notices):
    """Pattern of a status line.

    Built from the notice texts, so a line is matched whatever wording or
    label it carries now and is rewritten in place rather than duplicated.
    """
    labels = '|'.join(re.escape(label) for label in notice_labels(notices))
    return re.compile(r'^> (?:\*\*)?(?:' + labels + ')[:：]')


def recorded_status(rel, meta):
    """Review status of a page: per specification, per page family, else unreviewed."""
    spec = meta['specs'].get(rel)
    if spec:
        return spec['status']
    family = meta.get('page_families', {}).get(rel.rsplit('/', 1)[0])
    return family['status'] if family else build_index.UNREVIEWED_STATUS


def notice_span(lines, rel, notice_re, size):
    """(start, end) of the notice block in ``lines``, or None when absent.

    The block is the label line, the alert marker right above it when there
    is one, and at most ``size`` quoted lines in total, so that a quote block
    glued to the notice is never taken for part of it.
    """
    hits = [i for i, line in enumerate(lines) if notice_re.match(line)]
    if len(hits) > 1:
        raise SystemExit(f'{rel}: more than one status label')
    if not hits:
        return None
    start = end = hits[0]
    if start > 0 and ALERT_MARKER_RE.match(lines[start - 1]):
        start -= 1
    while end + 1 < len(lines) and lines[end + 1].startswith('>') and end + 1 - start < size:
        end += 1
    if end + 1 < len(lines) and lines[end + 1].startswith('>'):
        raise SystemExit(f'{rel}: the notice is glued to the quote block below it; fix it by hand')
    return start, end + 1


def remove_block(page, span):
    """Drop the notice block and the blank line that separated it from what follows."""
    page.delete(*span)
    at = span[0]
    if at < len(page.lines) and at > 0 and not page.lines[at].strip() and not page.lines[at - 1].strip():
        page.delete(at, at + 1)


def insertion(lines, block):
    """Return (index, lines): the second item is to be inserted before line ``index``.

    The notice goes below the breadcrumb when the page has one, otherwise
    after the first quote block and its unquoted continuation lines (a key
    page's Location/Visibility block), otherwise directly below the title.
    The returned lines include the blank lines that keep it its own paragraph.
    """
    title = next((i for i, line in enumerate(lines) if line.startswith('# ')), 0)
    i = title + 1
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and lines[i].startswith(BREADCRUMB_PREFIX):
        return i + 1, [''] + block
    if i < len(lines) and lines[i].startswith('>'):
        while i < len(lines) and lines[i].startswith('>'):
            i += 1
        while i < len(lines) and lines[i].strip() and lines[i].strip() != '---':
            i += 1
        if i == len(lines):
            return i, [''] + block
        if lines[i].strip() == '---':
            return i, [''] + block + ['']
        return i + 1, block + ['']
    blank = [] if i > 0 and not lines[i - 1].strip() else ['']
    return i, blank + block + ([''] if i < len(lines) else [])


def sync_page(path, rel, meta, notices, notice_re, write):
    """Bring one page in line with its recorded status; return the change made."""
    with open(path, encoding='utf-8', newline='') as f:
        page = Page(f.read())
    want = notice_block(rel, notices)
    span = notice_span(page.lines, rel, notice_re, len(want))
    if recorded_status(rel, meta) != DRAFT:
        if span is None:
            return None
        remove_block(page, span)
        change = 'removed'
    else:
        # A notice that is right but glued to the quote block above it (the
        # promote subcommand does that) is moved back to its own paragraph.
        if span is not None and page.lines[span[0]:span[1]] == want and (
                span[0] == 0 or not page.lines[span[0] - 1].startswith('>')):
            return None
        if span is not None:
            remove_block(page, span)
        index, block = insertion(page.lines, want)
        page.insert(index, block)
        change = 'rewritten' if span is not None else 'inserted'
    if write:
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(page.text())
    return change


def page_paths(targets):
    """Wiki pages under the given paths, or all of them, as (path, repo-relative) pairs."""
    pages = []
    for target in targets or [WIKI]:
        target = Path(target).resolve()
        if not target.exists():
            raise SystemExit('no such path: ' + str(target))
        for path in sorted(target.rglob('*.md')) if target.is_dir() else [target]:
            try:
                rel = 'wiki/' + path.relative_to(WIKI).as_posix()
            except ValueError:
                raise SystemExit('not a wiki page: ' + str(path))
            if rel != HOME:
                pages.append((path, rel))
    return sorted(pages, key=lambda pair: pair[1])


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('paths', nargs='*', help='limit the run to these files or directories (default: wiki/)')
    parser.add_argument('--check', action='store_true', help='verify the pages match spec_meta.json; never write')
    args = parser.parse_args()

    meta = json.loads(SPEC_META.read_text(encoding='utf-8'))
    notices = meta['draft_notice']
    notice_re = notice_regex(notices)

    counts = {'inserted': 0, 'rewritten': 0, 'removed': 0}
    pages = page_paths(args.paths)
    for path, rel in pages:
        change = sync_page(path, rel, meta, notices, notice_re, write=not args.check)
        if not change:
            continue
        counts[change] += 1
        print(f'[{"FAIL" if args.check else "OK"}] {rel}: {FAILURES[change] if args.check else change}')

    if args.check:
        failed = sum(counts.values())
        if failed:
            print(f'checked {len(pages)} pages: {failed} failure(s)')
            print('draft notices are stale; run python tools/kb_index/draft_notice.py')
            return 1
        print(f'draft notices are in sync: {len(pages)} pages')
        return 0
    updated = sum(counts.values())
    if updated:
        print('updated {} page(s): inserted {}, rewritten {}, removed {}'.format(
            updated, counts['inserted'], counts['rewritten'], counts['removed']))
    else:
        print(f'nothing to update: {len(pages)} pages')
    return 0


if __name__ == '__main__':
    sys.exit(main())
