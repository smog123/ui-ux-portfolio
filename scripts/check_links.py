#!/usr/bin/env python3
"""Check every local href/src in the site's HTML files points to an existing file
or an existing #id. Run from the repository root:  python3 scripts/check_links.py"""
import os, re, sys
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {'.git', '_templates', 'scripts', 'node_modules'}
SITE_BASE = '/ui-ux-portfolio/'  # GitHub Pages project path; change if the repository is renamed

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.refs = []; self.ids = set()
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a: self.ids.add(a['id'])
        for k in ('href', 'src'):
            if a.get(k): self.refs.append((tag, a[k]))

pages = {}
for d, dirs, files in os.walk(ROOT):
    dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
    for f in files:
        if f.endswith('.html'):
            p = os.path.join(d, f); pr = P(); pr.feed(open(p, encoding='utf-8').read()); pages[p] = pr

def target(page, ref):
    u = urlparse(ref)
    if u.scheme or ref.startswith(('mailto:', 'tel:', 'javascript:', '//')): return None, None
    path = unquote(u.path)
    if not path: return page, u.fragment
    if path.startswith(SITE_BASE):  # absolute paths under the GitHub Pages project path
        path = os.path.relpath(os.path.join(ROOT, path[len(SITE_BASE):]), os.path.dirname(page))
    t = os.path.normpath(os.path.join(os.path.dirname(page), path))
    if path.endswith('/') or os.path.isdir(t): t = os.path.join(t, 'index.html')
    return t, u.fragment

errors = 0; count = 0
for page, pr in pages.items():
    for tag, ref in pr.refs:
        t, frag = target(page, ref)
        if t is None: continue
        count += 1
        rel = os.path.relpath(page, ROOT)
        if not os.path.exists(t):
            print(f'MISSING  {rel}: {ref}'); errors += 1
        elif frag and t.endswith('.html'):
            ids = pages[t].ids if t in pages else set()
            if frag not in ids: print(f'NO ANCHOR {rel}: {ref}'); errors += 1
print(f'{count} local links checked in {len(pages)} pages, {errors} problem(s).')
sys.exit(1 if errors else 0)
