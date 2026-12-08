#!/usr/bin/env python3
"""Check internal links, anchors, and local images in the wiki.

The checker is intentionally dependency-free and only reads Markdown:

  * Markdown files under ``wiki/`` plus the repository ``README.md``,
    ``AGENTS.md`` and ``CONTRIBUTING.md`` are scanned.
  * External URLs are ignored.
  * A relative link to a local ``.md`` file must resolve to an existing file,
    and its ``#anchor`` must match a heading slug in that file.
  * A relative image path must resolve to an existing file, and external
    image URLs are reported because wiki images must be local.
  * Empty image alt text is reported.

Usage:
  python tools/kb_index/check_links.py

Exit code is 1 when any broken link, missing anchor, missing image, external
image, or empty image alt text is found.
"""

import re
import sys
import unicodedata
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WIKI = ROOT / 'wiki'
EXTRA_FILES = [ROOT / 'README.md', ROOT / 'AGENTS.md', ROOT / 'CONTRIBUTING.md']

HEADING_RE = re.compile(r'^(#{1,6})\s+(.+?)\s*#*\s*$')
LINK_RE = re.compile(r'(!?)\[([^\]]*)\]\(([^)]+)\)')
INLINE_CODE_RE = re.compile(r'`[^`]*`')
EXTERNAL_RE = re.compile(r'^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|//)')
IMAGE_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.gif', '.svg', '.webp', '.bmp', '.avif'}


def github_slug(text):
    text = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', text)
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', text)
    text = text.replace('`', '').replace('*', '')
    text = re.sub(r'<[^>]+>', '', text)
    out = []
    for ch in text.strip().lower():
        cat = unicodedata.category(ch)
        if cat[0] in ('L', 'N', 'M') or cat == 'Pc' or ch == '-':
            out.append(ch)
        elif ch.isspace():
            out.append('-')
    return ''.join(out)


def strip_fenced_code(text):
    lines = []
    in_fence = False
    for line in text.splitlines():
        if line.lstrip().startswith('```'):
            in_fence = not in_fence
            continue
        if not in_fence:
            lines.append(line)
    return '\n'.join(lines)


def headings(path):
    text = strip_fenced_code(path.read_text(encoding='utf-8'))
    seen = {}
    out = set()
    for line in text.splitlines():
        m = HEADING_RE.match(line)
        if not m:
            continue
        slug = github_slug(m.group(2))
        if not slug:
            continue
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        out.add(slug if count == 0 else f'{slug}-{count}')
    return out


def markdown_files():
    files = list(WIKI.rglob('*.md')) + [p for p in EXTRA_FILES if p.is_file()]
    return sorted(files)


def check_file(path, heading_cache):
    issues = []
    text = path.read_text(encoding='utf-8')
    cleaned = INLINE_CODE_RE.sub('', strip_fenced_code(text))
    for match in LINK_RE.finditer(cleaned):
        is_image = match.group(1) == '!'
        alt = match.group(2).strip()
        raw = match.group(3).strip()
        if not raw:
            continue
        if raw.startswith('<') and raw.endswith('>'):
            raw = raw[1:-1].strip()
        if EXTERNAL_RE.match(raw):
            if is_image:
                issues.append(f'external image (must be local): {raw}')
            continue
        target_part, _, anchor = raw.partition('#')
        target_part = urllib.parse.unquote(target_part.strip())
        anchor = urllib.parse.unquote(anchor.strip())
        if is_image and not alt:
            issues.append(f'image without alt text: {raw}')
        if not target_part:
            target = path
        else:
            target = (path.parent / target_part).resolve()
            try:
                target.relative_to(ROOT)
            except ValueError:
                issues.append(f'link escapes repository: {raw}')
                continue
        if not target.exists():
            kind = 'image' if is_image else 'link'
            issues.append(f'missing {kind} target: {raw}')
            continue
        if target.is_dir():
            continue
        if target.suffix.lower() == '.md' and anchor:
            if target not in heading_cache:
                heading_cache[target] = headings(target)
            if anchor not in heading_cache[target]:
                issues.append(f'missing anchor: {raw}')
        elif is_image and target.suffix.lower() not in IMAGE_EXTENSIONS:
            issues.append(f'image has unexpected extension: {raw}')
    return issues


def main():
    files = markdown_files()
    heading_cache = {}
    failures = []
    for path in files:
        for issue in check_file(path, heading_cache):
            failures.append((path.relative_to(ROOT).as_posix(), issue))
    if failures:
        for rel, issue in failures:
            print(f'[FAIL] {rel}: {issue}')
        print(f'checked {len(files)} files: {len(failures)} failure(s)')
        return 1
    print(f'checked {len(files)} files: 0 failures')
    return 0


if __name__ == '__main__':
    sys.exit(main())
