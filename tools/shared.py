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
    # index.html already carries the honeypot field; subpages hide it with site.css .hp
    ct = re.sub(r'<input class="hp"[^>]*>', '<input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">', ct, 1)
    ft = s[s.index('<footer class="ft">'):s.index('</footer>') + len('</footer>')]
    ft = re.sub(r'href="#(work|services|automation|reviews|about|faq|audit)"', r'href="./#\1"', ft)
    uk, cards = {}, []
    for i, (k, (n, url, img, q, en, ukt)) in enumerate(bp.CASES.items()):
        uk['ftc.' + k] = ukt
        cards.append((n, url, img, q, en, k, i))
    def card(c, dup):
        n, url, img, q, en, k, i = c
        return (f'<a class="ft-k" href="{url}"{" tabindex=\"-1\" aria-hidden=\"true\"" if dup else ""}><div class="cv"><img src="{img}-th.webp{q}" alt="{'' if dup else n + ' — website design case'}" loading="lazy" decoding="async" width="800" height="550">'
                f'<div class="tg"><span>{i + 1:02d}</span></div></div><div class="rw"><span><b>{n}</b><br><span data-i="ftc.{k}">{en}</span></span><span class="go2" aria-hidden="true">{GO}</span></div></a>')
    ft = ft.replace('<div class="ft-tr" id="fttr"></div>', '<div class="ft-tr">' + ''.join(card(c, 0) for c in cards) + ''.join(card(c, 1) for c in cards) + '</div>')
    json.dump(uk, open(os.path.join(HERE, 'shared_uk.json'), 'w'), ensure_ascii=False, indent=0)
    return ct, ft


# "included in every website" (speed, security, SEO): one block, injected between <!-- shared:std --> markers
# (index.html, pricing.html and the website / store / landing pages). Ukrainian: tools/uk_deepl.json
def std():
    ring = lambda k, n: ('<li><span class="std-o" aria-hidden="true"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="45"/><circle class="v" cx="50" cy="50" r="45" pathLength="100"/></svg><b>90+</b></span>'
                         f'<span data-i="std.{k}">{n}</span></li>')
    ul = lambda k, xs: '<ul class="std-l">' + ''.join(f'<li data-i="std.{k}{i + 1}">{x}</li>' for i, x in enumerate(xs)) + '</ul>'
    return ('<section class="sec wrap tight" id="standard" aria-labelledby="std-h">\n  <div class="grid sec-head">\n'
            '    <div class="lbl sq" data-i="std.l">Included in every website</div>\n'
            '    <h2 class="h2" id="std-h" data-r data-i="std.h">Fast, secure, ready for Google. <span class="ser">Already in the price.</span></h2>\n  </div>\n'
            '  <div class="grid std">\n    <div class="std-c std-w" data-r>\n      <div><div class="lbl mute" data-i="std.s">Speed</div>'
            '<h3 data-i="std.sh">PageSpeed 90+ at launch. Guaranteed.</h3>'
            '<p data-i="std.sp">People close a slow website before they see your offer. I bring all four Google PageSpeed scores into the green zone, on phones and on computers.</p></div>\n'
            '      <ul class="std-r">' + ring('r1', 'Performance') + ring('r2', 'Accessibility') + ring('r3', 'Best practices') + ring('r4', 'SEO') + '</ul>\n    </div>\n'
            '    <div class="std-c" data-r><div class="lbl mute" data-i="std.b">Security</div><h3 data-i="std.bh">The site and your leads are protected.</h3>'
            + ul('b', ['SSL certificate: data is sent encrypted', 'Admin login protected from password guessing', 'Forms protected from spam bots', 'Backup copy of the finished site']) + '</div>\n'
            '    <div class="std-c" data-r><div class="lbl mute">SEO</div><h3 data-i="std.gh">Google understands what you sell.</h3>'
            + ul('g', ['Title and description for every page', 'Sitemap and Google Search Console set up', 'Structured data for Google and AI search', 'Clear headings and image descriptions']) + '</div>\n'
            '  </div>\n</section>')


def put_std(path):
    s = open(path, encoding='utf-8').read()
    n = re.sub(r'<!-- shared:std -->.*?<!-- /shared:std -->', lambda _: '<!-- shared:std -->\n' + std() + '\n<!-- /shared:std -->', s, flags=re.S)
    if n != s: open(path, 'w', encoding='utf-8').write(n)
    return n != s


def put_rev(path):
    """three client reviews between <!-- shared:rev --> markers (pricing.html)"""
    s = open(path, encoding='utf-8').read()
    if '<!-- shared:rev -->' not in s: return False
    p = bp.Page('pricing.html')
    b = p.reviews(['r8', 'r3', 'r5'], 0).replace('<div class="lbl mute idx">(00)</div>', '')
    n = re.sub(r'<!-- shared:rev -->.*?<!-- /shared:rev -->', lambda _: '<!-- shared:rev -->\n' + b + '\n<!-- /shared:rev -->', s, flags=re.S)
    if n != s: open(path, 'w', encoding='utf-8').write(n)
    return n != s


# the contact form closes every page on its own subject: page → (English, Ukrainian)
S_ = '<span class="ser">%s</span>'
CT_H = {
 'auto': ('Let’s automate ' + S_ % 'your business.', 'Давайте автоматизуємо ' + S_ % 'ваш бізнес.'),
 'site': ('Need a website? ' + S_ % 'I’ll name the price within 24 hours.', 'Потрібен сайт? ' + S_ % 'Назву ціну за 24 години.'),
 'shop': ('Let’s launch ' + S_ % 'your store.', 'Давайте запустимо ' + S_ % 'ваш магазин.'),
 'land': ('Let’s make a landing page ' + S_ % 'that brings leads.', 'Давайте зробимо лендінг, ' + S_ % 'який приносить заявки.'),
 'bot': ('Let’s build a bot ' + S_ % 'that answers for you.', 'Давайте зробимо бота, ' + S_ % 'який відповідає за вас.'),
 'ask': ('Any questions? ' + S_ % 'Write to me.', 'Залишилися питання? ' + S_ % 'Напишіть мені.'),
}
CT_P = {'automation.html': 'auto', 'blog-business-automation.html': 'auto', 'blog-automation-cost.html': 'auto', 'blog-lead-automation.html': 'auto', 'blog-telegram-bot-cost.html': 'bot', 'blog-online-store-cost.html': 'shop', 'blog-shopify-vs-woocommerce.html': 'shop', 'online-store.html': 'shop', 'case-raven.html': 'shop', 'case-akumori.html': 'shop', 'landing-page.html': 'land', 'blog-landing-vs-website.html': 'land',
        'chatbots.html': 'bot', 'telegram-bot.html': 'bot', 'ai-demo.html': 'bot', 'blog-chatbot-vs-ai-agent.html': 'bot', 'privacy.html': 'ask', 'about.html': 'ask', '404.html': 'ask', 'blog.html': 'ask'}


def inject(path, ct, ft):
    en = CT_H[CT_P.get(os.path.basename(path), 'site')][0]
    ct = re.sub(r'(data-i="ct\.h">).*?(</h2>)', lambda m: m.group(1) + en + m.group(2), ct, count=1, flags=re.S)
    s = open(path, encoding='utf-8').read(); o = s
    s = re.sub(r'\n?<!-- shared:contact -->.*?<!-- /shared:contact -->\n?', '\n', s, flags=re.S)
    s = re.sub(r'<footer class="(cft wrap|ft)">.*?</footer>\n?', '', s, flags=re.S)
    if os.path.basename(path) != 'brief.html':   # the brief is a form itself
        s = s.replace('</main>', '<!-- shared:contact -->\n' + ct + '\n<!-- /shared:contact -->\n</main>', 1)
    s = s.replace('</main>\n', '</main>\n' + ft + '\n', 1)
    s = s.replace('href="index.html#contact"', 'href="#contact"').replace('href="./#contact"', 'href="#contact"')
    s = re.sub(r'<section class="endcta wrap"[^>]*>.*?</section>\n?', '', s, flags=re.S)   # the contact form replaces the old end CTA
    if 'site.js' not in s:
        s = re.sub(r'(<script src="theme\.js[^"]*" defer></script>)', r'\1\n<script src="site.js?v=1" defer></script>', s, 1)
    if s != o: open(path, 'w', encoding='utf-8').write(s)
    return s != o


SVC = [('websites.html', 'nav.web', 'Websites'), ('online-store.html', 'nav.shop', 'Online stores'), ('landing-page.html', 'nav.land', 'Landing pages'),
       ('chatbots.html', 'nav.bots', 'AI chatbots'), ('telegram-bot.html', 'nav.tg', 'Telegram bots'), ('ai-demo.html', 'nav.demo', 'AI demo')]
CARET = '<svg class="dd-c" width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="m2 3.5 3 3 3-3"/></svg>'


def header_html(f, old):
    home = f == 'index.html'
    H = lambda anchor: ('#' if home else './#') + anchor
    cur = lambda href: ' aria-current="page" class="on"' if href == f else ''
    blogish = f.startswith('blog')
    svc_on = f in [x[0] for x in SVC] or f == 'automation.html'
    top = [('work.html', 'nav.work', 'Work'), None, ('automation.html', 'nav.auto', 'Automation'), ('pricing.html', 'nav.price', 'Prices'),
           ('blog.html', 'nav.blog', 'Blog'), ('about.html', 'nav.about', 'About')]
    links = []
    for t in top:
        if t is None:
            sub = ''.join(f'<a href="{h}" data-i="{k}"{cur(h)}>{n}</a>' for h, k, n in SVC)
            links.append(f'<div class="dd{" on" if f in [x[0] for x in SVC] else ""}"><a class="dd-t" href="{H("services")}" aria-haspopup="true"><span data-i="nav.services">Services</span>{CARET}</a><div class="dd-m">{sub}</div></div>')
        else:
            h, k, n = t
            on = cur(h) or (' class="on"' if (blogish and h == 'blog.html') or (f.startswith('case-') and h == 'work.html') else '')
            links.append(f'<a href="{h}" data-i="{k}"{on}>{n}</a>')
    nav = '<nav class="nav" aria-label="Main">\n      <i aria-hidden="true"></i>\n      ' + '\n      '.join(links) + '\n    </nav>'
    mob_top = [('work.html', 'nav.work', 'Work'), (H('services'), 'nav.services', 'Services'), ('automation.html', 'nav.auto', 'Automation'),
               ('pricing.html', 'nav.price', 'Prices'), ('blog.html', 'nav.blog', 'Blog'), ('about.html', 'nav.about', 'About'), ('#contact', 'ft.ct', 'Contact')]
    mob = []
    for i, (h, k, n) in enumerate(mob_top):
        mob.append(f'<a href="{h}" style="--i:{i}"><span class="k">{i + 1:02d}</span><span data-i="{k}">{n}</span></a>')
        if k == 'nav.services':
            mob.append('<div class="mnav-sub" style="--i:%d">' % i + ''.join(f'<a href="{h2}" data-i="{k2}">{n2}</a>' for h2, k2, n2 in SVC) + '</div>')
    m = re.search(r'<nav class="wrap mnav-in" aria-label="Mobile">.*?</nav>', old, re.S)
    new = old[:m.start()] + '<nav class="wrap mnav-in" aria-label="Mobile">\n    ' + '\n    '.join(mob) + '\n  </nav>' + old[m.end():]
    new = re.sub(r'<nav class="nav" aria-label="Main">.*?</nav>', lambda _: nav, new, count=1, flags=re.S)
    new = re.sub(r'<a class="logo" href="[^"]*"', '<a class="logo" href="%s"' % ('#top' if home else './'), new, count=1)
    return new


def put_header(path):
    f = os.path.basename(path)
    s = open(path, encoding='utf-8').read()
    a = s.find('<div class="mnav" id="mnav"'); b = s.find('</header>', a)
    if a < 0 or b < 0: return False
    b += len('</header>')
    n = s[:a] + header_html(f, s[a:b]) + s[b:]
    if n != s: open(path, 'w', encoding='utf-8').write(n)
    return n != s


def main():
    hd = [os.path.basename(p) for p in sorted(glob.glob(os.path.join(ROOT, '*.html'))) if put_header(p)]
    print('header/menu →', len(hd), 'pages')
    st = [os.path.basename(p) for p in sorted(glob.glob(os.path.join(ROOT, '*.html'))) if put_std(p)]
    print('speed / security / SEO block →', len(st), 'pages')
    put_rev(os.path.join(ROOT, 'pricing.html'))
    ct, ft = parts()
    n = [os.path.basename(p) for p in sorted(glob.glob(os.path.join(ROOT, '*.html'))) if not p.endswith('index.html') and inject(p, ct, ft)]
    print('shared footer/contact →', len(n), 'pages')


if __name__ == '__main__':
    main()
