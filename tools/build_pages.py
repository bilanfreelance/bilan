#!/usr/bin/env python3
"""
Bilan Design — builds service pages and blog from content in tools/content_*.py.

  python3 tools/build_pages.py     # writes v2/<page>.html and tools/pages_meta.json (then run seo_i18n.py)

Text is written once in English + Ukrainian; English goes into the HTML, Ukrainian into the page's
`const UK = {...}` dictionary, from which seo_i18n.py builds /uk/ pages.
"""
import json, os, re, html as H, importlib.util, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', 'v2')
GO = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>'
DOWN = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M8 3v10M3.5 8.5 8 13l4.5-4.5"/></svg>'
BACK = '<svg width="16" height="16" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M15 9H3M8 4 3 9l5 5"/></svg>'

COMMON_UK = {'nav.auto': 'Автоматизація', 'ft.ct': 'Контакти', 'nav.work': 'Портфоліо', 'nav.services': 'Послуги', 'nav.blog': 'Блог',
             'nav.process': 'Процес', 'nav.about': 'Про мене', 'cta.talk': 'Обговорити', 'cta.start': 'Почати проєкт', 'ft.top': 'Нагору ↑',
             'w.home': 'Головна', 'x.audit': 'Безкоштовна консультація', 'x.disc': 'Обговорити', 'x.from': 'від', 'x.pop': 'Популярне',
             'x.more': 'Інші послуги', 'x.faq': 'Питання', 'x.cases': 'Кейси', 'x.casesh': 'Роботи, <span class="ser">що говорять за мене.</span>',
             'x.ech': 'Обговорімо <span class="ser">ваш проєкт?</span>', 'x.ecp': 'Розкажіть про задачу — відповім протягом 24 годин з ідеями, термінами й ціною.',
             'x.steps': 'Як ми працюємо', 'x.price': 'Ціни', 'x.inc': 'Що входить', 'x.for': 'Для кого'}

CASES = {
 'immortality': ('IMMORTALITY', 'case-immortality.html', 'assets/cases/immortality/cover', '?v=2', 'Creative agency website', 'Сайт креативної агенції'),
 'ronin': ('RONIN', 'case-ronin.html', 'assets/cases/ronin/cover', '', 'Creative studio website', 'Сайт креативної студії'),
 'graffiton': ('GRAFFITON', 'case-graffiton.html', 'assets/cases/graffiton/cover', '', 'Creative digital studio', 'Креативна digital-студія'),
 'nox': ('NOX', 'case-nox.html', 'assets/cases/nox/cover', '', 'AI camera landing page', 'Лендінг AI-камери'),
 'vectra': ('VECTRA', 'case-vectra.html', 'assets/cases/vectra/cover', '', 'FPV drone landing page', 'Лендінг FPV-дрона'),
 'akumori': ('AKUMORI', 'case-akumori.html', 'assets/cases/akumori/cover', '', 'Streetwear drop store', 'Магазин дропу одягу'),
 'nerve': ('NERVE', 'case-nerve.html', 'assets/cases/nerve/hero', '', 'Loud creative studio', 'Гучна креативна студія'),
 'monolit': ('MONOLIT', 'case-monolit.html', 'assets/cases/monolit/cover', '', 'Design & build studio', 'Студія design & build'),
 'nexum': ('NEXUM M1', 'case-nexum.html', 'assets/cases/nexum/cover', '', 'Digital microscope landing', 'Лендінг цифрового мікроскопа'),
 'sitaz': ('SIT.AZ', 'case-sitaz.html', 'assets/cases/sitaz/cover', '', 'AI automation company website', 'Сайт компанії AI-автоматизації'),
 'meduza': ('MEDUZA', 'case-meduza.html', 'assets/cases/meduza/cover', '', 'Branding agency website', 'Сайт брендингової агенції'),
 'synthmind': ('SYNTHMIND', 'case-synthmind.html', 'assets/cases/synthmind/cover', '', 'NFT collection landing page', 'Лендінг NFT-колекції'),
 'bilan': ('BILAN DESIGN', 'case-bilan.html', 'assets/cases/bilan/cover', '', 'Designer portfolio website', 'Сайт-портфоліо дизайнера'),
 'wooooo': ('Wooooo', 'case-wooooo.html', 'assets/cases/wooooo/cover', '', 'Branding & motion agency', 'Агенція брендингу й моушну'),
 'raven': ('RAVEN LAB', 'case-raven.html', 'assets/cases/raven/cover', '', 'Car care online store', 'Інтернет-магазин автокосметики'),
}
SERVICES = [('websites.html', 'Websites', 'Створення сайтів'), ('online-store.html', 'Online stores', 'Інтернет-магазини'),
            ('landing-page.html', 'Landing pages', 'Лендінги'), ('chatbots.html', 'Chatbots for business', 'Чат-боти для бізнесу'),
            ('telegram-bot.html', 'Telegram bots', 'Telegram-боти'),
            ('automation.html', 'AI automation', 'AI-автоматизація'), ('blog.html', 'Blog', 'Блог')]

READS = {'cost': ('blog-website-cost.html', 'How much does a website cost?', 'Скільки коштує сайт?'),
         'land': ('blog-landing-vs-website.html', 'Landing page or website?', 'Лендінг чи багатосторінковий сайт?'),
         'bot': ('blog-chatbot-vs-ai-agent.html', 'Chatbot or AI agent?', 'Чат-бот чи AI-агент?'),
         'auto': ('blog-business-automation.html', 'What to automate first?', 'Що автоматизувати першим?'),
         'tgcost': ('blog-telegram-bot-cost.html', 'How much does a Telegram bot cost?', 'Скільки коштує Telegram-бот?'),
         'shopcost': ('blog-online-store-cost.html', 'How much does an online store cost?', 'Скільки коштує інтернет-магазин?'),
         'plat': ('blog-shopify-vs-woocommerce.html', 'Shopify or WooCommerce?', 'Shopify чи WooCommerce?'),
         'autocost': ('blog-automation-cost.html', 'How much does automation cost?', 'Скільки коштує автоматизація?'),
         'leads': ('blog-lead-automation.html', 'How to automate leads?', 'Як автоматизувати заявки?'),
         'noleads': ('blog-website-no-leads.html', 'Why does a website bring no leads?', 'Чому сайт не приносить заявок?')}


# ---------- client reviews: the source is the home page (v2/index.html, #reviews), Ukrainian in app.js ----------
RV_LINK = 'https://freelancehunt.com/freelancer/bilanfreelance.html#reviews'
def review_cards(keys):
    """→ (html of the review cards in the given order, {data-i key: Ukrainian})"""
    s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    figs = {re.search(r'data-i="rv\.(r\d+)\.t"', f).group(1): f for f in re.findall(r'<figure class="rv-c.*?</figure>', s, re.S)}
    js = open(os.path.join(ROOT, 'app.js'), encoding='utf-8').read()
    uk = {k: json.loads('"' + v + '"') for k, v in re.findall(r"'(rv\.r\d+\.\w+)': \"((?:[^\"\\]|\\.)*)\"", js)}
    out = ''.join(figs[k] for k in keys)
    return out, {k: v for k, v in uk.items() if k.split('.')[1] in keys}
REVIEWS_ALL = ['r8', 'r3', 'r10', 'r5', 'r1', 'r6', 'r9', 'r2', 'r4', 'r7']


class Page:
    def __init__(self, fname):
        self.f = fname; self.uk = dict(COMMON_UK); self.n = 0
    def k(self):
        self.n += 1; return '%s.%d' % (re.sub(r'\W', '', self.f.replace('.html', ''))[:10], self.n)
    def tx(self, tag, en, uk, key=None, attrs=''):
        key = key or self.k(); self.uk[key] = uk
        return '<%s%s data-i="%s">%s</%s>' % (tag, (' ' + attrs) if attrs else '', key, en, tag)
    def btn(self, href, en, uk, ghost=False, sm=False, icon=GO, key=None):
        key = key or self.k(); self.uk[key] = uk
        cls = 'btn' + (' ghost' if ghost else '') + (' sm' if sm else '')
        return f'<a class="{cls}" href="{href}"><span class="t"><span data-i="{key}">{en}</span><span data-i="{key}">{en}</span></span><span class="ic">{icon}{icon}</span></a>'

    # ---------- sections ----------
    def head(self, label, h_en, h_uk, idx, key=None):
        return ('<div class="grid sec-head">' + self.tx('div', label[0], label[1], attrs='class="lbl sq"', key=key) +
                self.tx('h2', h_en, h_uk, attrs='class="h2" data-r') + f'<div class="lbl mute idx">({idx:02d})</div></div>')
    def hero(self, crumb, pills, h, lead, scene, kpi, cta2=None, stage=None):
        p = ''.join(('<span class="pill"><span class="dot"></span>' if i == 0 else '<span class="pill">') + self.tx('span', a, b) + '</span>' for i, (a, b) in enumerate(pills))
        acts = self.btn('#contact', 'Free consultation', 'Безкоштовна консультація', key='x.audit')
        if cta2: acts += self.btn(cta2[0], cta2[1], cta2[2], ghost=True, icon=DOWN)
        k = ''.join(f'<div><b>{a}</b>' + self.tx('span', b, c) + '</div>' for a, b, c in kpi)
        st = ''
        if stage:
            lab, title, pts = stage
            li = ''.join(f'<li><i>{i + 1:02d}</i>' + self.tx('span', *t) + '</li>' for i, t in enumerate(pts))
            st = ('<div class="stage" data-r><div class="stage-l"><span class="lbl"><span class="dot"></span>' + self.tx('span', *lab) + '</span>' +
                  self.tx('h2', *title) + f'<ol>{li}</ol></div><div class="stage-r">{scene}</div></div>')
        return (f'<section class="wrap grid pg-h" aria-labelledby="pg-t"><div class="crumbs"><a href="./">{BACK}' + self.tx('span', 'Home', 'Головна', key='w.home') +
                '</a><span>/</span>' + self.tx('span', crumb[0], crumb[1]) + '</div>' +
                '<div class="pg-pills pills">' + p + '</div>' + self.tx('h1', h[0], h[1], attrs='class="h1" id="pg-t"') +
                '<div class="pg-r">' + self.tx('p', lead[0], lead[1]) + f'<div class="acts">{acts}</div></div><div class="kpi">{k}</div>{st}</section>')
    def cards(self, label, h, items, idx, c4=False, hl=None):
        out = []
        for i, it in enumerate(items):
            t, p = it[0], it[1]
            ul = ''
            if len(it) > 2: ul = '<ul>' + ''.join(self.tx('li', a, b) for a, b in it[2]) + '</ul>'
            out.append(f'<article class="cd{" hl" if hl == i else ""}" data-r><span class="n">{i + 1:02d}</span>' + self.tx('h3', *t) + self.tx('p', *p) + ul + '</article>')
        return f'<section class="sec wrap">' + self.head(label, h[0], h[1], idx) + f'<div class="grid"><div class="cards{" c4" if c4 else ""}">' + ''.join(out) + '</div></div></section>'
    def included(self, label, h, items, idx):
        li = ''.join(f'<li data-r><i>{i + 1:02d}</i><div>' + self.tx('b', *t) + self.tx('span', *p) + '</div></li>' for i, (t, p) in enumerate(items))
        return '<section class="sec wrap tight">' + self.head(label, h[0], h[1], idx, key='x.inc' if label[0] == "What's included" else None) + f'<div class="grid"><ul class="inc" style="padding:0;margin:0">{li}</ul></div></section>'
    def steps(self, h, items, idx):
        li = ''.join(f'<li data-r><span class="n">{i + 1:02d}</span>' + self.tx('b', *t) + self.tx('span', *p) + self.tx('em', *e) + '</li>' for i, (t, p, e) in enumerate(items))
        return '<section class="sec wrap tight">' + self.head(('How we work', 'Як ми працюємо'), h[0], h[1], idx, key='x.steps') + f'<div class="grid"><ol class="steps">{li}</ol></div></section>'
    def pricing(self, h, tiers, idx, note):
        out = []
        for t in tiers:
            name, price, desc, feats, hl = t
            pr = (self.tx('span', 'from', 'від', key='x.from') + ' ' + price[0]) if price[1] else price[0]
            out.append(f'<div class="{"hl" if hl else ""}" data-r>' + (self.tx('span', 'Popular', 'Популярне', key='x.pop', attrs='class="bd"') if hl else '') +
                       self.tx('h3', *name) + f'<div class="pr">{pr}</div>' + self.tx('p', *desc) + '<ul>' + ''.join(self.tx('li', a, b) for a, b in feats) + '</ul>' +
                       self.btn('./#contact', 'Discuss', 'Обговорити', ghost=not hl, sm=True, key='x.disc') + '</div>')
        return '<section class="sec wrap tight">' + self.head(('Pricing', 'Ціни'), h[0], h[1], idx, key='x.price') + '<div class="grid"><div class="price">' + ''.join(out) + '</div>' + self.tx('p', *note, attrs='class="note"') + '</div></section>'
    def related(self, keys, idx):
        out = []
        for k in keys:
            n, url, img, q, en, uk = CASES[k]
            out.append(f'<a href="{url}" data-r><span class="cv"><img src="{img}-sm.webp{q}" srcset="{img}-th.webp{q} 800w, {img}-sm.webp{q} 1200w" sizes="(max-width:700px) 100vw, 32vw" alt="{n} — {en}" loading="lazy" decoding="async" width="1200" height="825"></span><b>{n}</b>' + self.tx('span', en, uk) + '</a>')
        return '<section class="sec wrap tight">' + self.head(('Cases', 'Кейси'), 'See <span class="ser">what I’ve already made.</span>', 'Роботи, <span class="ser">що говорять за мене.</span>', idx, key='x.cases') + '<div class="grid"><div class="rel">' + ''.join(out) + '</div></div></section>'
    def reviews(self, keys, idx):
        """three reviews on a service page + a way to check all of them"""
        cards, uk = review_cards(keys); self.uk.update(uk)
        return ('<section class="sec wrap tight">' + self.head(('Client reviews', 'Відгуки клієнтів'), 'What clients say <span class="ser">about my work.</span>', 'Що клієнти кажуть <span class="ser">про мою роботу.</span>', idx) +
                f'<div class="grid"><div class="rv-s">{cards}</div><div class="rv-a">' + self.btn('about.html#reviews', 'All 10 reviews', 'Усі 10 відгуків', ghost=True, sm=True) +
                f'<a class="link" href="{RV_LINK}" target="_blank" rel="noopener">' + self.tx('span', 'Verify on Freelancehunt', 'Перевірити на Freelancehunt') + '</a></div></div></section>')
    def faq(self, h, items):
        d = ''.join('<details><summary data-i="fq%d.q">%s</summary><p data-i="fq%d.a">%s</p></details>' % (i + 1, q[0], i + 1, a[0]) for i, (q, a) in enumerate(items))
        for i, (q, a) in enumerate(items): self.uk['fq%d.q' % (i + 1)] = q[1]; self.uk['fq%d.a' % (i + 1)] = a[1]
        return ('<section class="sec wrap tight"><div class="grid"><div class="fq-l">' + self.tx('div', 'FAQ', 'Питання', key='x.faq', attrs='class="lbl sq"') +
                self.tx('h2', h[0], h[1], attrs='class="h2" style="margin-top:18px"') + f'</div><div class="fq">{d}</div></div></section>')
    def reads(self, keys, idx):
        a = ''.join(f'<a href="{READS[k][0]}">' + self.tx('span', READS[k][1], READS[k][2], key='rd.' + k) + GO + '</a>' for k in keys)
        return '<section class="sec wrap tight">' + self.head(('Worth reading', 'Корисне'), 'Before you order, <span class="ser">read this.</span>', 'Варто прочитати <span class="ser">перед замовленням.</span>', idx) + f'<div class="grid"><div class="more">{a}</div></div></section>'
    def more(self, idx):
        a = ''.join(f'<a href="{f}">' + self.tx('span', en, uk) + GO + '</a>' for f, en, uk in SERVICES if f != self.f)
        return '<section class="sec wrap tight">' + self.head(('More services', 'Інші послуги'), 'What else I can <span class="ser">do for you.</span>', 'Усе для бізнесу, <span class="ser">що росте онлайн.</span>', idx, key='x.more') + f'<div class="grid"><div class="more">{a}</div></div></section>'
    def endcta(self):
        return ('<section class="endcta wrap" aria-labelledby="ec-h">' + self.tx('h2', "Let's talk about <span class=\"ser\">your project?</span>", COMMON_UK['x.ech'], key='x.ech', attrs='class="h2" id="ec-h"') +
                self.tx('p', "Tell me about your task — I'll reply within 24 hours with ideas, timeline and price.", COMMON_UK['x.ecp'], key='x.ecp') +
                self.btn('./#contact', 'Free consultation', 'Безкоштовна консультація', key='x.audit') + '</section>')


def template():
    w = open(os.path.join(ROOT, 'work.html'), encoding='utf-8').read()
    head = w[:w.index('<style>\n/* ---------- all work ---------- */')]
    head = head.replace(' class="on" aria-current="page"', '')
    head = head.replace('<link rel="stylesheet" href="all.css', '<link rel="stylesheet" href="pages.css?v=2">\n<link rel="stylesheet" href="all.css')
    return head


def assemble(page, main, extra_head=''):
    head = template()
    nav = {'automation.html': 'automation.html', 'blog.html': 'blog.html'}
    for f in ('blog.html',):
        if page.f == f or page.f.startswith('blog-'):
            head = head.replace('<a href="blog.html" data-i="nav.blog">', '<a href="blog.html" class="on" aria-current="page" data-i="nav.blog">')
    n = [0]
    def num(m): n[0] += 1; return f'<div class="lbl mute idx">({n[0]:02d})</div>'
    main = re.sub(r'<div class="lbl mute idx">\(\d+\)</div>', num, main)          # sections are numbered in the order they stand
    uk = json.dumps(page.uk, ensure_ascii=False, indent=0)
    tail = ('<footer class="cft wrap"><span>© 2026 Bilan Design · Valentyn Bilan</span><a class="link" href="./">bilandesign.site</a>'
            '<a class="link" href="#top" data-i="ft.top">Back to top ↑</a></footer>\n'
            f'<script>\nconst UK = {uk};\n</script>\n'
            '<script src="vendor/lenis.min.js" defer></script>\n<script src="vendor/smooth.js" defer></script>\n'
            '<script src="pages.js?v=2" defer></script>\n<script src="theme.js?v=2" defer></script>\n</body>\n</html>\n')
    return head + extra_head + '<main id="top">\n' + main + '\n</main>\n' + tail


def main():
    meta = {}
    for mod in ('content_services', 'content_blog', 'content_about'):
        p = os.path.join(HERE, mod + '.py')
        if not os.path.exists(p): continue
        spec = importlib.util.spec_from_file_location(mod, p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        for f, (html, info) in m.build(Page, assemble).items():
            open(os.path.join(ROOT, f), 'w', encoding='utf-8').write(html)
            meta[f] = info
    json.dump(meta, open(os.path.join(HERE, 'pages_meta.json'), 'w'), ensure_ascii=False, indent=1)
    print('pages:', ', '.join(meta))
    spec = importlib.util.spec_from_file_location('shared', os.path.join(HERE, 'shared.py')); sh = importlib.util.module_from_spec(spec); spec.loader.exec_module(sh); sh.main()


if __name__ == '__main__':
    main()
