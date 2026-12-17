#!/usr/bin/env python3
"""Bilan Design — small image variants for phones (re-runnable, skips existing files).
  X-sm.webp (1200w)  -> X-xs.webp (800w)     used in srcset of case pages
  fullpage.webp      -> fullpage-xs.webp (720w)
  valentyn-sm.webp   -> valentyn-xs.webp (104px, the 52px avatar at 2x)
Then patches srcset in v2/*.html.  python3 tools/make_variants.py"""
import glob, os, re
from PIL import Image
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v2')
os.chdir(ROOT)

def make(src, dst, w, q=82):
    if os.path.exists(dst): return 0
    im = Image.open(src); im.load()
    h = round(im.height * w / im.width)
    im.resize((w, h), Image.LANCZOS).save(dst, 'WEBP', quality=q, method=6)
    return 1

n = 0
for p in glob.glob('assets/cases/*/*-sm.webp'):
    if os.path.basename(p).startswith('cover'): continue          # covers already have an 800w "-th"
    n += make(p, p.replace('-sm.webp', '-xs.webp'), 800)
for p in glob.glob('assets/cases/*/fullpage.webp'):
    n += make(p, p.replace('fullpage.webp', 'fullpage-xs.webp'), 720)
if os.path.exists('assets/valentyn-sm.webp'):
    n += make('assets/valentyn-sm.webp', 'assets/valentyn-xs.webp', 104, 85)
print('new variants:', n)

def patch(s):
    # srcset: "...X-sm.webp[?v] 1200w" -> prepend the 800w variant when it exists and is not listed yet
    def add(m):
        base, ver = m.group(1), m.group(2) or ''
        if os.path.basename(base).startswith('cover') or not os.path.exists(base + '-xs.webp') or (base + '-th.webp') in s: return m.group(0)
        return '%s-xs.webp%s 800w, %s' % (base, ver, m.group(0))
    s = re.sub(r'(?<![-\w/])(assets/cases/[\w-]+/[\w-]+?)-sm\.webp(\?v=\d+)? 1200w', lambda m: m.group(0) if (m.group(1) + '-xs.webp') in s[max(0, m.start() - 200):m.start()] else add(m), s)
    # fullpage screenshots: phones get the 720w file
    s = re.sub(r'<img decoding="async" src="(assets/cases/[\w-]+/)fullpage\.webp" width',
               r'<img decoding="async" src="\1fullpage.webp" srcset="\1fullpage-xs.webp 720w, \1fullpage.webp 1440w" sizes="92vw" width', s)
    s = s.replace('src="assets/valentyn-sm.webp" alt="Valentyn Bilan" width="52" height="52"',
                  'src="assets/valentyn-xs.webp" alt="Valentyn Bilan" width="52" height="52"')
    return s

c = 0
for f in glob.glob('*.html'):
    s = open(f, encoding='utf-8').read(); o = patch(s)
    if o != s: open(f, 'w', encoding='utf-8').write(o); c += 1
print('patched pages:', c)
