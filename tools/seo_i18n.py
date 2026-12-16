#!/usr/bin/env python3
"""
Bilan Design — SEO + Ukrainian pages builder.

  SEO_NOINDEX=1 → staging build: every page gets <meta name=robots content=noindex> (used for new.bilandesign.site)
  python3 tools/seo_i18n.py            # refresh the SEO block in v2/*.html, build v2/uk/*, sitemap.xml, robots.txt

* English pages in v2/ are the source. Every page gets a <!-- seo --> block in <head>
  (title, description, canonical, hreflang, Open Graph, Twitter, JSON-LD).
* v2/uk/<page>.html is generated from the same file: every [data-i] node gets its text
  from the page's `const UK = {...}` dictionary, <html lang="uk">, asset paths get "../".
* Run it again after any content change; the deploy workflow runs it automatically.
"""
import json, os, re, subprocess, sys, html as H
from datetime import date

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v2')
BASE = 'https://bilandesign.site/'          # production domain (canonical / hreflang / sitemap)
TODAY = date.today().isoformat()

PERSON = {'@type': 'Person', '@id': BASE + '#valentyn', 'name': 'Valentyn Bilan', 'jobTitle': 'Web designer & developer',
          'url': BASE, 'sameAs': ['https://instagram.com/bilan.valentyn', 'https://www.behance.net/1d002c84', 'https://github.com/bilanfreelance', 'https://t.me/bilan_valentyn']}
ORG = {'@type': 'ProfessionalService', '@id': BASE + '#org', 'name': 'Bilan Design', 'url': BASE, 'image': BASE + 'assets/og/site-en.jpg',
       'email': 'bilan.webdesign@gmail.com', 'telephone': '+380961109073', 'priceRange': '$$',
       'address': {'@type': 'PostalAddress', 'addressRegion': 'Volyn Oblast', 'addressCountry': 'UA'},
       'areaServed': ['UA', 'PL', 'DE', 'EU', 'US'], 'founder': {'@id': BASE + '#valentyn'},
       'knowsLanguage': ['uk', 'en'], 'sameAs': PERSON['sameAs']}

CASES = {  # file: (name, og, en type, uk type, en desc, uk desc)
 'case-immortality.html': ('IMMORTALITY', 'immortality', 'Creative agency website', 'Сайт креативної агенції',
   'Concept website for a creative agency: marble sculpture vs. acid-lime paint, giant type and cinematic scroll motion. Design, front-end and GSAP animation.',
   'Концепт сайту креативної агенції: мармурова скульптура проти кислотно-лаймової фарби, гігантська типографіка й кінематографічний скрол. Дизайн, фронтенд і анімація.'),
 'case-ronin.html': ('RONIN', 'ronin', 'Creative studio website', 'Сайт креативної студії',
   'Concept website for a Tokyo creative studio: ink-black, blood-red and bushido. Art direction, UI/UX, front-end and motion.',
   'Концепт сайту креативної студії з Токіо: туш, кров і бусідо. Арт-дирекшн, UI/UX, фронтенд і моушен.'),
 'case-graffiton.html': ('GRAFFITON', 'graffiton', 'Creative digital studio website', 'Сайт креативної digital-студії',
   'Concept landing for a Tokyo digital studio: ink black, paper-white type and one acid-yellow accent. Design and animated front-end.',
   'Концепт лендінгу digital-студії з Токіо: глибокий чорний, біла типографіка й кислотно-жовтий акцент. Дизайн і анімований фронтенд.'),
 'case-nox.html': ('NOX', 'nox', 'AI camera landing page', 'Лендінг AI-камери',
   'Concept landing page for an AI night-vision camera: WebGL hero, thermal slider and amber eyes. UI/UX, front-end and motion design.',
   'Концепт лендінгу AI-камери нічного бачення: WebGL-hero, тепловізійний слайдер і бурштинові очі. UI/UX, фронтенд і моушен.'),
 'case-vectra.html': ('VECTRA', 'vectra', 'FPV drone landing page', 'Лендінг FPV-дрона',
   'Concept landing page for an FPV drone platform: precise type, macro shots and spinning props. Product web design and animation.',
   'Концепт лендінгу FPV-дрона: точна типографіка, макрофото й пропелери, що обертаються. Продуктовий вебдизайн і анімація.'),
 'case-akumori.html': ('AKUMORI', 'akumori', 'Streetwear drop online store', 'Інтернет-магазин дропу одягу',
   'Concept e-commerce site for a limited streetwear drop: one hoodie, 666 pieces, a neo-brutalist store that runs like a ritual.',
   'Концепт інтернет-магазину лімітованого дропу: одне худі, 666 речей, необруталістський магазин, що працює як ритуал.'),
 'case-nerve.html': ('NERVE', 'nerve', 'Creative studio website', 'Сайт креативної студії',
   'Concept website for a loud creative studio: floating creatures, giant type and a hot-pink flood. Design, 3D visuals and motion.',
   'Концепт сайту гучної креативної студії: левітуючі істоти, гігантська типографіка й гарячо-рожева заливка. Дизайн, 3D-візуали й моушен.'),
 'case-monolit.html': ('MONOLIT', 'monolit', 'Design & build studio website', 'Сайт студії design & build',
   'Concept website for a design & build studio: one continuous WebGL take — you walk through the site instead of scrolling past it.',
   'Концепт сайту студії design & build: один безперервний WebGL-дубль — крізь сайт проходиш, а не прогортаєш його.'),
}

PAGES = {
 'index.html': {
   'en': ('Bilan Design — Web Design, Websites & AI Business Automation',
          'Freelance web designer & developer from Ukraine: bold websites, online stores and landing pages with motion, plus AI automation — chatbots, AI agents and workflows.'),
   'uk': ('Створення сайтів під ключ і автоматизація бізнесу — Bilan Design',
          'Веб-дизайнер і розробник з України: створення сайтів, інтернет-магазинів і лендінгів під ключ з анімацією, а також автоматизація бізнесу з AI — чат-боти й AI-агенти.'),
   'og': 'site', 'type': 'home'},
 'work.html': {
   'en': ('Portfolio — Website Design Case Studies | Bilan Design',
          'Selected web design cases: creative studio and agency websites, landing pages and online stores with bold design, cinematic motion and hand-built front-end.'),
   'uk': ('Портфоліо: кейси створення сайтів | Bilan Design',
          'Кейси вебдизайну й розробки: сайти студій і агенцій, лендінги та інтернет-магазини зі сміливим дизайном, кінематографічною анімацією і фронтендом, написаним вручну.'),
   'og': 'work', 'type': 'work'},
 'automation.html': {
   'en': ('AI Automation for Business — AI Agents & Chatbots | Bilan Design',
          'Business automation with AI: AI agents, chatbots for Telegram, Instagram and websites, lead processing, CRM integrations and reports on n8n and Make. Free process audit.'),
   'uk': ('Автоматизація бізнесу з AI: AI-агенти й чат-боти | Bilan Design',
          'Автоматизація бізнес-процесів з AI: AI-агенти, чат-боти для Telegram, Instagram і сайту, обробка заявок, інтеграції з CRM і звіти на n8n та Make. Безкоштовний аудит.'),
   'og': 'automation', 'type': 'automation'},
}
for f, c in CASES.items():
    PAGES[f] = {'en': (f'{c[0]} — {c[2]} Case Study | Bilan Design', c[4]),
                'uk': (f'{c[0]} — кейс: {c[3][0].lower() + c[3][1:]} | Bilan Design', c[5]),
                'og': 'case-' + c[1], 'type': 'case'}


def url(f, lang):
    p = '' if f == 'index.html' else f
    return BASE + ('uk/' if lang == 'uk' else '') + p


def extract_obj(text, marker):
    """Return the JS object literal that follows `marker` (e.g. 'const UK = {'), parsed with node."""
    i = text.find(marker)
    if i < 0: return {}
    i = text.index('{', i); depth = 0; q = None; k = i
    while k < len(text):
        ch = text[k]
        if q:
            if ch == '\\': k += 2; continue
            if ch == q: q = None
        elif ch in '\'"`': q = ch
        elif ch == '{': depth += 1
        elif ch == '}':
            depth -= 1
            if depth == 0: break
        k += 1
    src = text[i:k + 1]
    out = subprocess.run(['node', '-e', 'process.stdout.write(JSON.stringify(' + src + '))'], capture_output=True, text=True)
    if out.returncode: sys.exit('node failed: ' + out.stderr)
    return json.loads(out.stdout)


def code_ranges(s):
    return [(m.start(), m.end()) for m in re.finditer(r'<(script|style)\b.*?</\1>', s, re.S)]


def in_ranges(pos, rr):
    return any(a <= pos < b for a, b in rr)


def element_end(s, start, tag):
    """index right after the closing tag of the element whose opening tag starts at `start`."""
    open_end = s.index('>', start) + 1
    depth = 1; pat = re.compile(r'<(/?)' + tag + r'\b[^>]*>', re.I); pos = open_end
    while depth:
        m = pat.search(s, pos)
        if not m: return None, None
        depth += -1 if m.group(1) else 1
        pos = m.end()
    return open_end, m.start()


def translate(s, d):
    rr = code_ranges(s)
    starts = [(m.start(), m.group(1), m.group(2)) for m in re.finditer(r'<([a-zA-Z0-9]+)\b[^>]*?\sdata-i="([^"]+)"[^>]*>', s) if not in_ranges(m.start(), rr)]
    for st, tag, key in sorted(starts, reverse=True):
        if key not in d: continue
        a, b = element_end(s, st, tag)
        if a is None: continue
        s = s[:a] + d[key] + s[b:]
    def ph(m):
        tag = m.group(0); k = re.search(r'data-ph="([^"]+)"', tag).group(1)
        if k not in d: return tag
        return re.sub(r'placeholder="[^"]*"', 'placeholder="' + H.escape(d[k], quote=True) + '"', tag)
    s = re.sub(r'<(input|textarea)\b[^>]*data-ph="[^"]+"[^>]*>', ph, s)
    return s


def faq_pairs(s, qkey, akey, n, d=None):
    out = []
    for i in range(1, n + 1):
        q = re.search(r'data-i="%s"[^>]*>(.*?)</' % (qkey % i), s, re.S)
        a = re.search(r'data-i="%s"[^>]*>(.*?)</' % (akey % i), s, re.S)
        if not q or not a: continue
        qt, at = q.group(1), a.group(1)
        if d: qt, at = d.get(qkey % i, qt), d.get(akey % i, at)
        strip = lambda x: re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', '', x))).strip()
        out.append({'@type': 'Question', 'name': strip(qt), 'acceptedAnswer': {'@type': 'Answer', 'text': strip(at)}})
    return out


def jsonld(f, lang, s, d):
    meta = PAGES[f]; t, desc = meta[lang]; u = url(f, lang); il = 'uk-UA' if lang == 'uk' else 'en'
    home = 'Головна' if lang == 'uk' else 'Home'
    crumbs = lambda items: {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': x} for i, (n, x) in enumerate(items)]}
    g = [ORG, PERSON]
    if meta['type'] == 'home':
        g.append({'@type': 'WebSite', '@id': BASE + '#site', 'url': BASE, 'name': 'Bilan Design', 'inLanguage': ['en', 'uk-UA'], 'publisher': {'@id': BASE + '#org'}})
        svc = [('Website design & development', 'Створення сайтів під ключ', 450), ('Online store development', 'Створення інтернет-магазинів', 1400),
               ('Landing page', 'Лендінг під ключ', 450), ('Business automation with AI', 'Автоматизація бізнесу з AI', 500), ('Website & automation support', 'Супровід сайту й автоматизацій', 60)]
        g.append({'@type': 'OfferCatalog', 'name': 'Послуги' if lang == 'uk' else 'Services', 'itemListElement': [
            {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': (b if lang == 'uk' else a), 'provider': {'@id': BASE + '#org'}},
             'priceSpecification': {'@type': 'PriceSpecification', 'minPrice': p, 'priceCurrency': 'USD'}} for a, b, p in svc]})
        fq = faq_pairs(s, 'q%d', 'a%d', 9, d)
        if fq: g.append({'@type': 'FAQPage', 'mainEntity': fq, 'inLanguage': il})
    elif meta['type'] == 'work':
        g.append({'@type': 'CollectionPage', 'name': t, 'url': u, 'inLanguage': il,
                  'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': url(cf, lang), 'name': c[0]} for i, (cf, c) in enumerate(CASES.items())]}})
        g.append(crumbs([(home, url('index.html', lang)), ('Роботи' if lang == 'uk' else 'Work', u)]))
    elif meta['type'] == 'automation':
        g.append({'@type': 'Service', 'name': 'Автоматизація бізнесу з AI' if lang == 'uk' else 'AI business automation', 'url': u, 'description': desc,
                  'serviceType': ['AI agents', 'Chatbots', 'Workflow automation', 'CRM integration'], 'provider': {'@id': BASE + '#org'},
                  'areaServed': ORG['areaServed'], 'offers': {'@type': 'AggregateOffer', 'lowPrice': 250, 'highPrice': 900, 'priceCurrency': 'USD'}})
        fq = faq_pairs(s, 'f%d.q', 'f%d.a', 9, d)
        if fq: g.append({'@type': 'FAQPage', 'mainEntity': fq, 'inLanguage': il})
        g.append(crumbs([(home, url('index.html', lang)), ('Автоматизація бізнесу' if lang == 'uk' else 'Business automation', u)]))
    else:
        c = CASES[f]
        g.append({'@type': 'CreativeWork', 'name': c[0] + ' — ' + (c[3] if lang == 'uk' else c[2]), 'url': u, 'description': desc, 'inLanguage': il,
                  'image': BASE + 'assets/og/case-%s.jpg' % c[1], 'dateCreated': '2026', 'creator': {'@id': BASE + '#valentyn'},
                  'genre': 'Web design', 'keywords': 'web design, website development, UI/UX, GSAP animation'})
        g.append(crumbs([(home, url('index.html', lang)), ('Роботи' if lang == 'uk' else 'Work', url('work.html', lang)), (c[0], u)]))
    return json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False, separators=(',', ':'))


def seo_block(f, lang, s, d=None):
    t, desc = PAGES[f][lang]; og = PAGES[f]['og']
    img = BASE + 'assets/og/%s.jpg' % (og if og.startswith('case-') else og + ('-uk' if lang == 'uk' else '-en'))
    e = lambda x: H.escape(x, quote=True)
    return '\n'.join([
        '<!-- seo:start (generated by tools/seo_i18n.py) -->',
        f'<title>{e(t)}</title>',
        f'<meta name="description" content="{e(desc)}">',
        '<meta name="robots" content="%s">' % ('noindex, nofollow' if os.environ.get('SEO_NOINDEX') else 'index, follow, max-image-preview:large'),
        f'<link rel="canonical" href="{url(f, lang)}">',
        f'<link rel="alternate" hreflang="en" href="{url(f, "en")}">',
        f'<link rel="alternate" hreflang="uk" href="{url(f, "uk")}">',
        f'<link rel="alternate" hreflang="x-default" href="{url(f, "en")}">',
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Bilan Design">',
        f'<meta property="og:locale" content="{"uk_UA" if lang == "uk" else "en_US"}">',
        f'<meta property="og:locale:alternate" content="{"en_US" if lang == "uk" else "uk_UA"}">',
        f'<meta property="og:title" content="{e(t)}">',
        f'<meta property="og:description" content="{e(desc)}">',
        f'<meta property="og:url" content="{url(f, lang)}">',
        f'<meta property="og:image" content="{img}">',
        '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{e(t)}">',
        f'<meta name="twitter:description" content="{e(desc)}">',
        f'<meta name="twitter:image" content="{img}">',
        f'<script type="application/ld+json">{jsonld(f, lang, s, d)}</script>',
        '<!-- seo:end -->'])


def put_seo(s, block):
    s = re.sub(r'<!-- seo:start.*?<!-- seo:end -->\n?', '', s, flags=re.S)
    for pat in [r'<title>.*?</title>\n?', r'<meta name="description"[^>]*>\n?', r'<meta property="og:[^"]+"[^>]*>\n?', r'<meta name="twitter:[^"]+"[^>]*>\n?',
                r'<meta name="robots"[^>]*>\n?', r'<link rel="canonical"[^>]*>\n?', r'<link rel="alternate" hreflang[^>]*>\n?']:
        s = re.sub(pat, '', s, flags=re.S)
    m = re.search(r'<meta name="viewport"[^>]*>\n', s)
    return s[:m.end()] + block + '\n' + s[m.end():]


def to_uk(s, f, d):
    s = translate(s, d)
    s = s.replace('<html lang="en">', '<html lang="uk" data-base="../">', 1)
    s = re.sub(r'(?<=[\s"\'(,])(assets|fonts|vendor)/', r'../\1/', s)
    s = re.sub(r'(?<=["\'])(theme\.css|theme\.js|app\.js)', r'../\1', s)
    return s


def main():
    os.makedirs(os.path.join(ROOT, 'uk'), exist_ok=True)
    appjs = open(os.path.join(ROOT, 'app.js'), encoding='utf-8').read()
    urls = []
    for f in PAGES:
        p = os.path.join(ROOT, f)
        if not os.path.exists(p): continue
        s = open(p, encoding='utf-8').read()
        d = extract_obj(appjs if f == 'index.html' else s, 'const UK = {')
        en = put_seo(s, seo_block(f, 'en', s))
        if en != s: open(p, 'w', encoding='utf-8').write(en)
        uk = to_uk(en, f, d)
        uk = put_seo(uk, seo_block(f, 'uk', en, d))
        open(os.path.join(ROOT, 'uk', f), 'w', encoding='utf-8').write(uk)
        urls.append(f)
    # sitemap with hreflang alternates
    pr = lambda f: '1.0' if f == 'index.html' else '0.9' if f in ('automation.html', 'work.html') else '0.7'
    items = []
    for f in urls:
        for lang in ('en', 'uk'):
            items.append('  <url><loc>%s</loc><lastmod>%s</lastmod><priority>%s</priority>\n'
                         '    <xhtml:link rel="alternate" hreflang="en" href="%s"/>\n    <xhtml:link rel="alternate" hreflang="uk" href="%s"/>\n'
                         '    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>\n  </url>' % (url(f, lang), TODAY, pr(f), url(f, 'en'), url(f, 'uk'), url(f, 'en')))
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(items) + '\n</urlset>\n')
    open(os.path.join(ROOT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n' % BASE)
    print('built', len(urls), 'pages ×2 languages')


if __name__ == '__main__':
    main()
