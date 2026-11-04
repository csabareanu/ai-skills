#!/usr/bin/env python3
"""Render an atlas manuscript using markdown-it-py; never install dependencies."""
import argparse
import hashlib
import html
import json
import os
from pathlib import Path, PurePosixPath
import re
from urllib.parse import quote, unquote, urlsplit

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
OWNER = '.atlas-build.json'
REQUIRED = {'index.md', 'manifest.md', 'coverage.md', 'findings.md'}
IMAGE_TYPES = {'.svg', '.png', '.jpg', '.jpeg', '.gif', '.webp'}


def safe_path(root, name):
    """Keep input/output beneath root and refuse symlink traversal."""
    path = PurePosixPath(name)
    if not name or path.is_absolute() or '..' in path.parts or '\\' in name:
        raise ValueError(f'Unsafe path: {name}')
    result = root
    for part in path.parts:
        result = result / part
        if result.is_symlink():
            raise ValueError(f'Refusing symlink: {result}')
    return result


def digest(data):
    return hashlib.sha256(data).hexdigest()


def children(tokens):
    for token in tokens:
        yield token
        yield from children(token.children or [])


def relative(source, target):
    return quote(os.path.relpath(target, PurePosixPath(source).parent).replace(os.sep, '/'), safe='/')


def heading_text(token):
    return ''.join(t.content for t in token.children or [] if t.type in {'text', 'code_inline'})


def parse(md, text, source):
    tokens = md.parse(text)
    headings = []
    used = {'atlas-main'}
    for token in children(tokens):
        if token.type in {'html_inline', 'html_block'}:
            raise ValueError(f'{source}: raw HTML is unsupported; use fenced code or a local image')
        if token.type == 'fence' and token.info.split()[:1] in [['mermaid'], ['math']]:
            raise ValueError(f'{source}: unsupported diagram/math fence; render to a local image first')
        if token.type == 'inline' and re.search(r'\[\^|\$\$|(?:^|\n)\s*:::|\{#[^}]+\}', token.content):
            raise ValueError(f'{source}: unsupported footnote, math, directive, or custom-anchor syntax')
    for i, token in enumerate(tokens):
        if token.type != 'heading_open':
            continue
        label = heading_text(tokens[i + 1])
        slug = re.sub(r'[^\w\s-]', '', label.lower())
        slug = re.sub(r'[\s_]+', '-', slug).strip('-') or 'section'
        anchor = slug; suffix = 2
        while anchor in used:
            anchor = f'{slug}-{suffix}'; suffix += 1
        used.add(anchor)
        token.attrSet('id', anchor)
        headings.append((token.tag, label, anchor))
    if not tokens or tokens[0].type != 'heading_open' or tokens[0].tag != 'h1' or sum(h[0] == 'h1' for h in headings) != 1:
        raise ValueError(f'{source}: start with exactly one H1 page title')
    return tokens, headings, used


def build(root):
    try:
        from markdown_it import MarkdownIt
    except ImportError as exc:
        raise ValueError('markdown-it-py is required. Use an interpreter where it is already available, or obtain approval to install it; this builder installs nothing.') from exc
    root = Path(root).resolve()
    config = json.loads(safe_path(root, 'atlas.json').read_text())
    if not isinstance(config, dict) or set(config) != {'title', 'snapshot', 'pages'}:
        raise ValueError('atlas.json requires exactly title, snapshot, and pages')
    if not all(isinstance(config[key], str) and config[key].strip() for key in ('title', 'snapshot')):
        raise ValueError('title and snapshot must be nonempty strings')
    pages = config['pages']
    if not isinstance(pages, list) or not all(isinstance(p, str) for p in pages) or len(pages) != len(set(pages)) or not REQUIRED.issubset(pages) or pages[0] != 'index.md':
        raise ValueError('pages must be unique, start with index.md, and include manifest.md, coverage.md, findings.md')
    for page in pages:
        if page not in REQUIRED and not (page.startswith('chapters/') and page.endswith('.md')):
            raise ValueError(f'Unsupported manuscript page: {page}')
        safe_path(root, page)
    chapter_root = safe_path(root, 'chapters')
    actual = {p.relative_to(root).as_posix() for p in chapter_root.rglob('*.md')}
    if actual - set(pages):
        raise ValueError(f'Unlisted manuscript chapters: {sorted(actual - set(pages))}')
    md = MarkdownIt('commonmark', {'html': True}).enable(['table', 'strikethrough'])
    md.renderer.rules['table_open'] = lambda *args: '<div class="table-wrap" role="region" aria-label="Data table" tabindex="0"><table>\n'
    md.renderer.rules['table_close'] = lambda *args: '</table></div>\n'
    documents = {}
    inputs = {'atlas.json': digest(safe_path(root, 'atlas.json').read_bytes())}
    for page in pages:
        data = safe_path(root, page).read_bytes()
        inputs[page] = digest(data)
        documents[page] = parse(md, data.decode('utf-8'), page)
    outputs = {}
    for page, (tokens, headings, ids) in documents.items():
        for token in children(tokens):
            if token.type not in {'link_open', 'image'}:
                continue
            attribute = 'src' if token.type == 'image' else 'href'
            url = token.attrGet(attribute)
            parts = urlsplit(url)
            if parts.scheme or parts.netloc:
                if token.type == 'image':
                    raise ValueError(f'{page}: remote image unsupported for offline reading: {url}')
                if parts.scheme not in {'https', 'http', 'mailto'} or parts.netloc and not parts.scheme:
                    raise ValueError(f'{page}: unsupported URL: {url}')
                continue
            if parts.query:
                raise ValueError(f'{page}: local query strings unsupported: {url}')
            raw = unquote(parts.path)
            if raw.startswith('/') or '\\' in raw:
                raise ValueError(f'{page}: local links must be relative: {url}')
            target = os.path.normpath(str(PurePosixPath(page).parent / raw)).replace(os.sep, '/') if raw else page
            safe_path(root, target)
            if token.type == 'image':
                if not target.startswith('assets/') or Path(target).suffix.lower() not in IMAGE_TYPES or parts.fragment:
                    raise ValueError(f'{page}: image must be a local assets/ image without a fragment')
                data = safe_path(root, target).read_bytes()
                inputs[target] = digest(data); outputs[target] = data
                token.attrSet(attribute, relative(page, target))
            else:
                if target not in documents:
                    raise ValueError(f'{page}: link target is not a listed page: {url}; use text for source paths')
                fragment = unquote(parts.fragment)
                if fragment and fragment not in documents[target][2]:
                    raise ValueError(f'{page}: missing fragment: {url}')
                href = relative(page, str(PurePosixPath(target).with_suffix('.html')))
                token.attrSet(attribute, href + ('#' + quote(fragment) if fragment else ''))
    template = (ASSETS / 'chapter-shell.html').read_text()
    css = (ASSETS / 'atlas.css').read_bytes()
    outputs['atlas.css'] = css
    expected_slots = {'TITLE', 'PROJECT', 'SNAPSHOT', 'CSS_HREF', 'NAV', 'TOC', 'CONTENT', 'PAGE_NAV', 'INDEX_HREF'}
    if set(re.findall(r'\{\{([A-Z_]+)\}\}', template)) != expected_slots:
        raise ValueError('Invalid chapter shell slots')
    for index, page in enumerate(pages):
        tokens, headings, ids = documents[page]
        def nav_link(other, label=None, extra=''):
            label = label or documents[other][1][0][1]
            href = relative(page, str(PurePosixPath(other).with_suffix('.html')))
            return f'<a href="{html.escape(href, quote=True)}"{extra}>{html.escape(label)}</a>'
        nav = '<ol>' + ''.join('<li>' + nav_link(p, extra=' aria-current="page"' if p == page else '') + '</li>' for p in pages) + '</ol>'
        toc = '<ul>' + ''.join(f'<li><a href="#{quote(anchor)}">{html.escape(label)}</a></li>' for tag, label, anchor in headings if tag in {'h2', 'h3'}) + '</ul>'
        adjacent = []
        if index: adjacent.append(nav_link(pages[index - 1], 'Previous: ' + documents[pages[index - 1]][1][0][1], ' rel="prev"'))
        if index + 1 < len(pages): adjacent.append(nav_link(pages[index + 1], 'Next: ' + documents[pages[index + 1]][1][0][1], ' rel="next"'))
        slots = {
            'TITLE': html.escape(headings[0][1] + ' · ' + config['title']),
            'PROJECT': html.escape(config['title']), 'SNAPSHOT': html.escape(config['snapshot']),
            'CSS_HREF': relative(page, 'atlas.css'), 'INDEX_HREF': relative(page, 'index.html'),
            'NAV': nav, 'TOC': toc, 'CONTENT': md.renderer.render(tokens, md.options, {}),
            'PAGE_NAV': '\n'.join(adjacent),
        }
        rendered = re.sub(r'\{\{([A-Z_]+)\}\}', lambda m: slots[m[1]], template)
        outputs[str(PurePosixPath(page).with_suffix('.html'))] = rendered.encode('utf-8')
    site = safe_path(root, 'site')
    owner = safe_path(site, OWNER)
    previous = {}
    if site.exists():
        if not site.is_dir():
            raise ValueError('site is not a directory')
        if not owner.exists() and any(site.iterdir()):
            raise ValueError('Existing site has no atlas ownership record; choose a fresh destination')
        if owner.exists():
            record = json.loads(owner.read_text())
            if record.get('schema') != 1 or not isinstance(record.get('outputs'), dict):
                raise ValueError('Unsupported atlas ownership record')
            previous = record['outputs']
    # Validate every collision before any output is written or removed.
    for name in set(previous) | set(outputs):
        path = safe_path(site, name)
        if path.exists():
            if not path.is_file() or name not in previous or digest(path.read_bytes()) != previous[name]:
                raise ValueError(f'Modified or unowned output: {path}')
        parent = path.parent
        while parent != site:
            if parent.exists() and not parent.is_dir():
                raise ValueError(f'Output parent is not a directory: {parent}')
            parent = parent.parent
    # Reject concurrent manuscript edits before publication.
    for name, fingerprint in inputs.items():
        if digest(safe_path(root, name).read_bytes()) != fingerprint:
            raise ValueError(f'Manuscript changed during build: {name}')
    record = {'schema': 1, 'inputs': inputs, 'outputs': {name: digest(data) for name, data in outputs.items()}}
    site.mkdir(exist_ok=True)
    for name, data in outputs.items():
        path = safe_path(site, name); path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    for name in set(previous) - set(outputs):
        safe_path(site, name).unlink(missing_ok=True)
    owner.write_text(json.dumps(record, indent=2, sort_keys=True) + '\n')
    return site / 'index.html'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('atlas_root', type=Path)
    args = parser.parse_args()
    try:
        print(build(args.atlas_root))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        parser.exit(1, f'Atlas build failed: {exc}\n')


if __name__ == '__main__':
    main()
