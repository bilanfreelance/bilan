#!/usr/bin/env python3
"""
One-time restructure (Dec 2026): shorter home page.

  * moves the calculator + packages + process  → pricing.html
  * moves the PageSpeed check                   → site-speed-test.html
  * moves the AI chat demo + live lead demo     → ai-demo.html
  * removes the toolkit strip, moves reviews up, shows 9 cases on home (+ "all work"), mobile case slider
The new pages are built from the current index.html (same CSS, header and app.js), so every widget keeps working.
Run once; afterwards the pages are edited directly.
"""
import os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v2')
P = lambda f: os.path.join(ROOT, f)
src = open(P('index.html'), encoding='utf-8').read()
BACK = '<svg width="16" height="16" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M15 9H3M8 4 3 9l5 5"/></svg>'


def span(s, start_pat):
    """(start, end) of the <section> whose opening tag matches start_pat (regex)."""
    m = re.search(start_pat, s)
    assert m, start_pat
    i = m.start(); depth = 0
    for t in re.finditer(r'<(/?)section\b', s[i:]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            e = i + t.start() + s[i + t.start():].index('>') + 1
            return i, e
    raise ValueError(start_pat)


def sec_id(i): return r'<section [^>]*id="%s"' % i


def grab(s, pat):
    a, b = span(s, pat); return s[a:b]


def drop(s, pat):
    a, b = span(s, pat)
    while b < len(s) and s[b] == '\n': b += 1
    return s[:a] + s[b:]


SECTIONS = {k: grab(src, sec_id(k)) for k in ['work', 'services', 'estimate', 'check', 'automation', 'ai', 'stack', 'process', 'about', 'reviews', 'faq', 'contact']}
HERO = grab(src, r'<section class="hero wrap"')
BRIEF = grab(src, r'<section class="sec brief wrap"')

# the live-lead demo block lives inside #automation
auto = SECTIONS['automation']
m = re.search(r'\n    <div class="au-blk">\s*<div class="au-blk-h"><span class="lbl sq" data-i="dm.l">', auto)
a = m.start(); depth = 0; k = a
for t in re.finditer(r'<(/?)div\b', auto[a:]):
    depth += -1 if t.group(1) else 1
    if depth == 0:
        k = a + t.end() + auto[a + t.end():].index('>') + 1; break
DEMO = auto[a:k]
AUTO_HOME = auto[:a] + auto[k:]

# ---------- page head for the new pages ----------
def head(key, crumb, h, p):
    return (f'<section class="pgh wrap" aria-labelledby="ph-h">\n'
            f'  <div class="crumbs"><a href="./">{BACK}<span data-i="w.home">Home</span></a><span>/</span><span data-i="{key}.crumb">{crumb}</span></div>\n'
            f'  <h1 class="ph-h" id="ph-h" data-i="{key}.h">{h}</h1>\n'
            f'  <p class="ph-p" data-i="{key}.p">{p}</p>\n</section>')


def page(sections, ph):
    s = src
    s = re.sub(r'<div class="ldr" id="ldr".*?\n</div>\n', '', s, count=1, flags=re.S)       # no preloader on inner pages
    s = s.replace(HERO, ph, 1)
    s = drop(s, r'<section class="sec brief wrap"')
    for k in SECTIONS:
        if k not in sections:
            s = drop(s, sec_id(k))
    return s


pricing = page(['services', 'estimate', 'process', 'faq'], head('pr', 'Prices',
    'Prices &amp; <span class="ser">estimate.</span>',
    'Starting prices for every package, a 20-second calculator for your project and the exact steps from brief to launch. No hidden costs — the final quote comes within 24 hours.'))
pricing = pricing.replace('<section class="sec wrap" id="services"', '<section class="sec wrap ph-first" id="services"', 1)
open(P('pricing.html'), 'w', encoding='utf-8').write(pricing)

speed = page(['check'], head('sp', 'Website speed test',
    'Website <span class="ser">speed test.</span>',
    'Free check powered by Google PageSpeed Insights: the score, first paint, main content and layout stability of any site — on mobile and desktop. Slow pages lose clients before the first screen appears.'))
speed = speed.replace('<section class="sec wrap" id="check"', '<section class="sec wrap ph-first" id="check"', 1)
open(P('site-speed-test.html'), 'w', encoding='utf-8').write(speed)

demo_sec = ('<section class="sec wrap" id="demo2" aria-label="Live example">\n  <div class="grid au">' + DEMO + '\n  </div>\n</section>')
demo = page(['ai'], head('dm2', 'AI demo',
    'Try an AI assistant <span class="ser">right now.</span>',
    'Two live demos: ask the website assistant a typical client question, and watch one night-time lead go through a business with zero manual work.'))
demo = demo.replace(SECTIONS['ai'], SECTIONS['ai'].replace('<section class="sec wrap" id="ai"', '<section class="sec wrap ph-first" id="ai"', 1) + '\n\n' + demo_sec, 1)
open(P('ai-demo.html'), 'w', encoding='utf-8').write(demo)

# ---------- new home ----------
s = src
for k in ['estimate', 'check', 'ai', 'stack', 'process']:
    s = drop(s, sec_id(k))
s = s.replace(SECTIONS['automation'], AUTO_HOME, 1)
# reviews right after the cases
s = drop(s, sec_id('reviews'))
w0, w1 = span(s, sec_id('work'))
s = s[:w1] + '\n\n' + SECTIONS['reviews'] + s[w1:]
open(P('index.html'), 'w', encoding='utf-8').write(s)
print('home', len(src), '→', len(s), '| pricing / site-speed-test / ai-demo written')
