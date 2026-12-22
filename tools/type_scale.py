#!/usr/bin/env python3
"""
Bilan Design — design-system type scale.

  python3 tools/type_scale.py          # rewrites every raw font-size in v2/*.html|css|js to a --t-* token (idempotent)
  python3 tools/type_scale.py --check  # only lists raw sizes that are not on the scale

The tokens live in v2/ds.css. Never write a raw px/clamp font-size: pick a token there.
Allowed exceptions: em-based sizes (relative to a token), the logo, the giant footer wordmark, the preloader, artwork inside covers.
"""
import re, glob, os, sys, math
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v2')
# selectors that are drawings / logo, not text styles
SKIP = re.compile(r'\.logo|\.ldr|\.word|\.a\d\b|\.cv \.nm|\.art(?![-\w])|\.sig \.av|\.av\b|summary::after|\.dash|\.s-(?:build|land) .*\bb\b|\.scn .*\.ph|\.cd\b(?=[^{]*\bspan)')
H1 = re.compile(r'(^|[\s,>])(\.hl|\.ph-h|\.wk-t|\.ct1|\.ah h1|\.pg-h>h1|\.pg-l h1|\.art-h h1)\s*$')
CLOSER = re.compile(r'\.(ct-top \.h2|ft-h|nxc-name|gle-t|next \.nt b|endcta \.h2)\s*$')
HEAD = re.compile(r'summary|\bh[2-6]\b|\bb\b|\.q\b|\.nm\b')
SCALE = [(11.8, 'micro'), (12.8, 'xs'), (14.8, 'sm'), (16.6, 'base'), (20.6, 'lead'), (25.5, 'h5'), (31.5, 'h4'), (41, 'h3'), (56, 'h2s'), (75, 'h2'), (999, 'd')]


def px1440(v):
    m = re.fullmatch(r'clamp\(([\d.]+)px,([\d.]+)vw,([\d.]+)px\)', v)
    if m: a, b, c = map(float, m.groups()); return max(a, min(b * 14.4, c))
    m = re.fullmatch(r'([\d.]+)px', v)
    return float(m.group(1)) if m else None


def token(sel, v):
    sel = sel.strip().split('\n')[-1]
    if H1.search(sel): return 'h1'
    if CLOSER.search(sel): return 'd'
    x = px1440(v)
    if x is None: return None
    t = next(n for lim, n in SCALE if x < lim)
    if t == 'lead' and 'clamp' not in v and HEAD.search(sel): t = 'h5'
    if t == 'lead' and HEAD.search(sel) and 'clamp(18' in v: t = 'h5'
    if t in ('h5',) and not HEAD.search(sel) and re.search(r'\bp$|\.ds|\.p$|\.s$', sel): t = 'lead'
    return t


def run(path, check):
    s = open(path, encoding='utf-8').read(); left = []

    def rule(m):
        sel, body = m.group(1), m.group(2)
        if SKIP.search(sel) or '@font-face' in sel: return m.group(0)
        def fs(d):
            if 'var(' in d.group(2): return d.group(0)
            t = token(sel, d.group(2).strip())
            if t is None: return d.group(0)
            left.append((sel.strip()[-40:], d.group(2))); return d.group(1) + 'var(--t-%s)' % t
        body2 = re.sub(r'((?<![-\w])font-size:)([^;}"!]+)', fs, body)
        body2 = re.sub(r'((?<![-\w])font:(?:normal |\d{3} )?)([\d.]+px)(?=[ /])', fs, body2)
        # weights: 400 500 600 700 800 + 850 for display
        for a, b in (('650', '600'), ('750', '700'), ('900', '850')): body2 = body2.replace('font-weight:' + a, 'font-weight:' + b)
        return sel + '{' + body2 + '}'

    def css(c): return re.sub(r'([^{}]*)\{([^{}]*)\}', rule, c)
    if path.endswith('.css'): n = css(s)
    elif path.endswith('.html'): n = re.sub(r'(<style>)(.*?)(</style>)', lambda m: m.group(0) if m.group(2).startswith('#ckb') else m.group(1) + css(m.group(2)) + m.group(3), s, flags=re.S)
    else: return []
    if n != s and not check: open(path, 'w', encoding='utf-8').write(n)
    return left


if __name__ == '__main__':
    chk = '--check' in sys.argv; tot = 0
    for p in sorted(glob.glob(ROOT + '/*.html') + [os.path.join(ROOT, x) for x in ('pages.css', 'site.css', 'theme.css')]):
        l = run(p, chk); tot += len(l)
        if chk and l: print(os.path.basename(p), l[:12])
    print('raw sizes ' + ('found' if chk else 'converted') + ':', tot)
