#!/usr/bin/env python3
"""
Bilan Design — puts the home page's contact form + full footer on every other page.

  python3 tools/shared.py      # source of truth: v2/index.html (#contact section and <footer class="ft">)

Idempotent: replaces the block between <!-- shared:contact --> markers and the footer on each run.
Ukrainian texts come from app.js UK (merged by seo_i18n.py) + tools/shared_uk.json (case labels).
"""
import os, re, json, glob, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', 'v2')
spec = importlib.util.spec_from_file_location('bp', os.path.join(HERE, 'build_pages.py')); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
GO = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>'


def section(s, start):
    i = s.index(start); depth = 0
    for m in re.finditer(r'<(/?)section\b', s[i:]):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return s[i:i + m.start() + s[i + m.start():].index('>') + 1]


def parts():
    s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    ct = section(s, '<section class="sec wrap" id="contact"')
    ct = ct.replace('class="sec wrap" id="contact"', 'class="sec wrap ct-sub" id="contact"', 1)
    ct = re.sub(r'<div class="lbl sq" data-i="ct.l">[^<]*</div>', '<div class="lbl sq" data-i="ft.ct">Contact</div>', ct)
    ct = ct.replace('<form class="mad" id="lead" novalidate data-r>', '<form class="mad" id="lead" novalidate data-r><input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">', 1)
    ft = s[s.index('<footer class="ft">'):s.index('</footer>') + len('</footer>')]
    ft = re.sub(r'href="#(work|services|automation|ai|process|about|faq)"', r'href="index.html#\1"', ft)
    uk, cards = {}, []
    for i, (k, (n, url, img, q, en, ukt)) in enumerate(bp.CASES.items()):
        uk['ftc.' + k] = ukt
        cards.append((n, url, img, q, en, k, i))
    def card(c, dup):
        n, url, img, q, en, k, i = c
        return (f'<a class="ft-k" href="{url}"{" tabindex=\"-1\" aria-hidden=\"true\"" if dup else ""}><div class="cv"><img src="{img}-th.webp{q}" alt="" loading="lazy" decoding="async" width="800" height="550">'
                f'<div class="tg"><span>{i + 1:02d}</span></div></div><div class="rw"><span><b>{n}</b><br><span data-i="ftc.{k}">{en}</span></span><span class="go2" aria-hidden="true">{GO}</span></div></a>')
    ft = ft.replace('<div class="ft-tr" id="fttr"></div>', '<div class="ft-tr">' + ''.join(card(c, 0) for c in cards) + ''.join(card(c, 1) for c in cards) + '</div>')
    json.dump(uk, open(os.path.join(HERE, 'shared_uk.json'), 'w'), ensure_ascii=False, indent=0)
    return ct, ft


def inject(path, ct, ft):
    s = open(path, encoding='utf-8').read(); o = s
    s = re.sub(r'\n?<!-- shared:contact -->.*?<!-- /shared:contact -->\n?', '\n', s, flags=re.S)
    s = re.sub(r'<footer class="(cft wrap|ft)">.*?</footer>\n?', '', s, flags=re.S)
    s = s.replace('</main>', '<!-- shared:contact -->\n' + ct + '\n<!-- /shared:contact -->\n</main>', 1)
    s = s.replace('</main>\n', '</main>\n' + ft + '\n', 1)
    s = s.replace('href="index.html#contact"', 'href="#contact"')
    s = re.sub(r'<section class="endcta wrap"[^>]*>.*?</section>\n?', '', s, flags=re.S)   # the contact form replaces the old end CTA
    if 'site.css' not in s:
        s = re.sub(r'(<link rel="stylesheet" href="theme\.css[^"]*">)', r'\1\n<link rel="stylesheet" href="site.css?v=1">', s, 1)
    if 'site.js' not in s:
        s = re.sub(r'(<script src="theme\.js[^"]*" defer></script>)', r'\1\n<script src="site.js?v=1" defer></script>', s, 1)
    if s != o: open(path, 'w', encoding='utf-8').write(s)
    return s != o


def main():
    ct, ft = parts()
    n = [os.path.basename(p) for p in sorted(glob.glob(os.path.join(ROOT, '*.html'))) if not p.endswith('index.html') and inject(p, ct, ft)]
    print('shared footer/contact →', len(n), 'pages')


if __name__ == '__main__':
    main()
