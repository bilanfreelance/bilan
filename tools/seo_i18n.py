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
# analytics IDs are public (they are visible in any page source); env overrides let the deploy use repo variables
CLARITY_ID = os.environ.get('CLARITY_ID', '').strip() or 'zu4k9x451x'
GA4_ID = os.environ.get('GA4_ID', '').strip() or 'G-SPZRJMPD39'


CONSENT_CSS = ('#ckb{position:fixed;left:max(16px,env(safe-area-inset-left));bottom:16px;z-index:9990;width:min(380px,calc(100vw - 32px));'
               'background:var(--s2,#131313);color:var(--ink,#ededed);border:1px solid var(--line2,#2b2b2b);border-radius:18px;padding:18px 18px 16px;'
               'font-family:inherit;font-size:14px;line-height:1.45;box-shadow:0 18px 50px rgba(0,0,0,.35);transform:translateY(16px);opacity:0;transition:transform .5s cubic-bezier(.2,.7,.1,1),opacity .5s}'
               '#ckb.on{transform:none;opacity:1}#ckb p{margin:0 0 14px;color:var(--mute,#8b8b8b);font-size:13.5px}#ckb p b{color:var(--ink,#ededed);font-weight:600}'
               '#ckb a{color:var(--ink,#ededed);text-decoration:underline;text-underline-offset:3px;text-decoration-color:var(--acc,#6aa6ff)}'
               '#ckb .r{display:flex;gap:8px}#ckb button{flex:1;font-family:inherit;font-weight:600;font-size:13.5px;line-height:1;padding:12px 14px;border-radius:999px;cursor:pointer;border:1px solid var(--line2,#2b2b2b);'
               'background:transparent;color:var(--ink,#ededed);transition:background .2s,color .2s}#ckb button:hover{border-color:var(--ink,#ededed)}'
               '#ckb button.y{background:var(--acc,#6aa6ff);border-color:var(--acc,#6aa6ff);color:var(--on-acc,#0a0a0a)}'
               'html[data-theme=light] #ckb{background:#fff;box-shadow:0 18px 50px rgba(0,0,0,.12)}'
               '@media (max-width:600px){#ckb{left:12px;right:12px;bottom:12px;width:auto;padding:14px 14px 12px}#ckb p{font-size:12.5px;margin-bottom:10px}#ckb button{padding:10px 12px}}@media (prefers-reduced-motion:reduce){#ckb{transition:none}}')

# EU (GDPR / ePrivacy): Google Analytics and Microsoft Clarity load ONLY after "Accept".
# Choice is kept in localStorage 'ck' for 6 months; any [data-cookie-settings] link reopens the banner.
CONSENT_JS = r"""(function(){var GA='%GA%',CL='%CL%',K='ck',W=window,D=document,on=false;
function get(){try{var v=JSON.parse(localStorage.getItem(K)||'null');if(v&&Date.now()-v.t<15552e6)return v.a}catch(e){}return null}
function put(a){try{localStorage.setItem(K,JSON.stringify({a:a,t:Date.now()}))}catch(e){}}
function add(src){var s=D.createElement('script');s.async=1;s.src=src;D.head.appendChild(s)}
function load(){if(on)return;on=true;
 if(GA){W.dataLayer=W.dataLayer||[];W.gtag=function(){dataLayer.push(arguments)};gtag('consent','default',{analytics_storage:'granted',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});gtag('js',new Date());gtag('config',GA);add('https://www.googletagmanager.com/gtag/js?id='+GA)}
 if(CL){W.clarity=W.clarity||function(){(W.clarity.q=W.clarity.q||[]).push(arguments)};add('https://www.clarity.ms/tag/'+CL);W.clarity('consent')}}
function wipe(){D.cookie.split(';').forEach(function(c){var n=c.split('=')[0].trim();if(/^(_ga|_gid|_gat|_clck|_clsk|CLID|MUID)/.test(n)){['',';domain=.'+location.hostname,';domain='+location.hostname].forEach(function(d){D.cookie=n+'=;path=/;max-age=0'+d})}})}
var uk=(D.documentElement.lang||'').indexOf('uk')===0,T=uk?{t:'Я використовую файли cookie <b>Google Analytics</b> і <b>Microsoft Clarity</b>, щоб бачити, як працює сайт, і робити його кращим. Вони вмикаються лише з вашої згоди.',p:'Політика конфіденційності',y:'Прийняти',n:'Відхилити'}:{t:'I use <b>Google Analytics</b> and <b>Microsoft Clarity</b> cookies to see how the site is used and make it better. They only run if you agree.',p:'Privacy policy',y:'Accept',n:'Decline'};
function show(){var b=D.getElementById('ckb');if(b)return;b=D.createElement('div');b.id='ckb';b.setAttribute('role','dialog');b.setAttribute('aria-label',uk?'Налаштування cookie':'Cookie settings');
 b.innerHTML='<p>'+T.t+' <a href="privacy.html">'+T.p+'</a></p><div class="r"><button type="button" class="n">'+T.n+'</button><button type="button" class="y">'+T.y+'</button></div>';
 D.body.appendChild(b);requestAnimationFrame(function(){requestAnimationFrame(function(){b.classList.add('on')})});
 b.querySelector('.y').onclick=function(){put(true);hide(b);load()};
 b.querySelector('.n').onclick=function(){put(false);hide(b);if(on){wipe();location.reload()}}}
function hide(b){b.classList.remove('on');setTimeout(function(){b.remove()},500)}
var c=get();if(c===true)load();
D.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-cookie-settings]');if(a){e.preventDefault();show()}});
if(c===null){var E=['wheel','pointerdown','keydown','touchstart'],go=function(){E.forEach(function(t){removeEventListener(t,go,true)});setTimeout(show,700)};E.forEach(function(t){addEventListener(t,go,{capture:true,passive:true})})}})();"""


def analytics():
    if os.environ.get('SEO_NOINDEX'): return []          # staging: no tracking
    ga = GA4_ID if re.fullmatch(r'G-[A-Z0-9]{6,14}', GA4_ID) else ''
    cl = CLARITY_ID if re.fullmatch(r'[a-z0-9]{6,14}', CLARITY_ID) else ''
    if not (ga or cl): return []
    js = re.sub(r'\n\s*', '', CONSENT_JS).replace('%GA%', ga).replace('%CL%', cl)
    return ['<style>%s</style>' % CONSENT_CSS, '<script>%s</script>' % js]

PERSON = {'@type': 'Person', '@id': BASE + '#valentyn', 'name': 'Valentyn Bilan', 'jobTitle': 'Web designer & developer',
          'url': BASE + 'about.html', 'image': BASE + 'assets/valentyn.webp', 'worksFor': {'@id': BASE + '#org'}, 'knowsLanguage': ['uk', 'en'],
          'knowsAbout': ['Web design', 'Web development', 'Landing pages', 'E-commerce', 'WooCommerce', 'Shopify', 'WordPress', 'GSAP animation', 'Chatbots', 'Telegram bots', 'Business process automation', 'Make.com', 'n8n'],
          'sameAs': ['https://instagram.com/bilan.valentyn', 'https://www.behance.net/1d002c84', 'https://github.com/bilanfreelance', 'https://t.me/bilan_valentyn', 'https://freelancehunt.com/freelancer/bilanfreelance.html']}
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
 'case-nexum.html': ('NEXUM M1', 'nexum', 'Digital microscope landing page', 'Лендінг цифрового мікроскопа',
   'Concept website for a digital microscope: a scroll journey through ten orders of magnitude, WebGL particles and pinned chapters. UI/UX, front-end and motion.',
   'Концепт сайту цифрового мікроскопа: подорож на скролі крізь десять порядків величини, WebGL-частинки й закріплені розділи. UI/UX, фронтенд і моушн.'),
 'case-sitaz.html': ('SIT.AZ', 'sitaz', 'AI automation company website', 'Сайт компанії AI-автоматизації',
   'Client website for SIT.AZ, a Baku AI automation company: six AI products told as one scroll story, dark glass UI and porcelain AI imagery. UI/UX, art direction and build.',
   'Сайт для SIT.AZ — компанії AI-автоматизації з Баку: шість AI-продуктів як одна історія на скролі, темний скляний інтерфейс і порцелянові AI-візуали. UI/UX, арт-дирекшн і розробка.'),
 'case-meduza.html': ('MEDUZA', 'meduza', 'Branding agency website', 'Сайт брендингової агенції',
   'Concept landing page for a branding agency: deep-sea mood, glowing jellyfish and a violet glass UI. UX research, wireframes, UI design and motion.',
   'Концепт лендінгу брендингової агенції: глибоководний настрій, світні медузи й фіолетовий скляний інтерфейс. UX-дослідження, вайрфрейми, UI-дизайн і моушн.'),
 'case-synthmind.html': ('SYNTHMIND', 'synthmind', 'NFT collection landing page', 'Лендінг NFT-колекції',
   'Concept landing page for SYNTHMIND, an NFT collection of 5,000 cyberpunk entities: marble statues in neon light, synthwave grids and one action — Mint Now. UI/UX, design system and motion.',
   'Концепт лендінгу NFT-колекції SYNTHMIND з 5 000 кіберпанк-сутностей: мармурові статуї в неоновому світлі, synthwave-сітки й одна дія — Mint Now. UI/UX, дизайн-система й моушн.'),
 'case-bilan.html': ('BILAN DESIGN', 'bilan', 'Designer portfolio website', 'Сайт-портфоліо дизайнера',
   'My 2025 portfolio website: 10 pages for desktop and mobile with oversized Helvetica type, chrome 3D objects and one orchid accent, built to turn visitors into clients. UI/UX, design and development.',
   'Мій сайт-портфоліо 2025 року: 10 сторінок для десктопа й мобільного з великою типографікою Helvetica, хромованими 3D-об’єктами й одним орхідейним акцентом — щоб перетворювати відвідувачів на клієнтів. UI/UX, дизайн і розробка.'),
 'case-wooooo.html': ('Wooooo', 'wooooo', 'Branding & motion agency website', 'Сайт агенції брендингу й моушну',
   'Concept one-page site for a branding & motion agency: a UFO flies through the page and its beam reveals 10 scenes in one seamless take. UI/UX, art direction, GSAP front-end and motion.',
   'Концепт односторінкового сайту агенції брендингу й моушну: НЛО пролітає сторінкою, а його промінь відкриває 10 сцен одним безперервним дублем. UI/UX, арт-дирекшн, фронтенд на GSAP і моушн.'),
 'case-raven.html': ('RAVEN LAB', 'raven', 'Car care e-commerce website', 'Інтернет-магазин автокосметики',
   'Concept e-commerce homepage for RAVEN LAB, a premium car care brand from California: near-black UI with one acid-lime accent, Archivo Expanded type and GSAP scroll storytelling. UI/UX, front-end and motion.',
   'Концепт головної сторінки інтернет-магазину RAVEN LAB — преміальної автокосметики з Каліфорнії: майже чорний інтерфейс з одним кислотно-лаймовим акцентом, шрифт Archivo Expanded і сторітелінг на скролі з GSAP. UI/UX, фронтенд і моушн.'),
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
 'pricing.html': {
   'en': ('Website Prices & Cost Calculator — Landing, Store, Automation | Bilan Design',
          'How much does a website cost? Starting prices for landing pages, online stores, creative websites and business automation, a 20-second project calculator and clear steps from brief to launch.'),
   'uk': ('Ціни на створення сайту й калькулятор вартості | Bilan Design',
          'Скільки коштує сайт: ціни на лендінг, інтернет-магазин, креативний сайт і автоматизацію бізнесу, калькулятор вартості проєкту за 20 секунд і зрозумілі етапи роботи.'),
   'og': 'site', 'type': 'page', 'name': ('Prices', 'Ціни')},
 'ai-demo.html': {
   'en': ('AI Assistant Demo for Business — Try It Live | Bilan Design',
          'Try an AI assistant for a website or Telegram right now and watch one night-time lead go through a business with zero manual work: instant reply, lead saved, manager notified.'),
   'uk': ('Демо AI-асистента для бізнесу — спробуйте наживо | Bilan Design',
          'Спробуйте AI-асистента для сайту чи Telegram просто зараз і подивіться, як нічна заявка проходить через бізнес без ручної роботи: миттєва відповідь, заявка в базі, менеджер отримав задачу.'),
   'og': 'automation', 'type': 'page', 'name': ('AI demo', 'AI-демо')},
 'brief.html': {
   'type': 'page', 'og': 'site', 'name': ('Project brief', 'Бриф'),
   'en': ('Website Brief: Online Form for a Site, Store or Automation | Bilan Design', 'Fill in a short website brief online in about 7 minutes: simple questions about your business and task. You get the price and timeline within 24 hours. Free, no obligation.'),
   'uk': ('Бриф на створення сайту онлайн: сайт, магазин, автоматизація | Bilan Design', 'Заповніть короткий бриф на створення сайту, інтернет-магазину чи автоматизації за 7 хвилин. Ціну й термін назву за 24 години. Безкоштовно.')},
 'game.html': {
   'type': 'page', 'og': 'site', 'name': ('Mini game', 'Міні-гра'),
   'en': ('Retro Maze Mini Game: Cursor vs Bugs | Bilan Design', 'A small retro browser game: move the mouse, collect pixels, dodge the bugs. A new maze every level. Free, no sign-up, works on a phone.'),
   'uk': ('Ретро міні-гра: курсор проти багів | Bilan Design', 'Маленька ретро-гра в браузері: ведіть мишкою, збирайте пікселі, оминайте багів. Щорівня новий лабіринт. Безкоштовно, працює і на телефоні.')},
 'privacy.html': {
   'en': ('Privacy & Cookie Policy | Bilan Design',
          'What data bilandesign.site collects, why, who receives it, which cookies are used (only with consent) and how to exercise your GDPR rights.'),
   'uk': ('Політика конфіденційності та cookie | Bilan Design',
          'Які дані збирає bilandesign.site, навіщо, хто їх отримує, які cookie використовуються (лише за згодою) і як скористатися правами за GDPR.'),
   'og': 'site', 'type': 'page', 'name': ('Privacy policy', 'Політика конфіденційності')},
 'automation.html': {
   'en': ('AI Automation for Business — AI Agents & Chatbots | Bilan Design',
          'Business automation with AI: AI agents, chatbots for Telegram, Instagram and websites, lead processing, CRM integrations and reports on n8n and Make. Free review.'),
   'uk': ('Автоматизація бізнесу з AI: AI-агенти й чат-боти | Bilan Design',
          'Автоматизація бізнес-процесів з AI: AI-агенти, чат-боти для Telegram, Instagram і сайту, обробка заявок, інтеграції з CRM і звіти на n8n та Make. Безкоштовний розбір.'),
   'og': 'automation', 'type': 'automation'},
}
for f, c in CASES.items():
    PAGES[f] = {'en': (f'{c[0]} — {c[2]} Case Study | Bilan Design', c[4]),
                'uk': (f'{c[0]} — кейс: {c[3][0].lower() + c[3][1:]} | Bilan Design', c[5]),
                'og': 'case-' + c[1], 'type': 'case'}


_MP = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pages_meta.json')
GEN = json.load(open(_MP, encoding='utf-8')) if os.path.exists(_MP) else {}
for _f, _m in GEN.items():
    PAGES[_f] = {'en': tuple(_m['en']), 'uk': tuple(_m['uk']), 'og': _m['og'], 'type': _m['type']}


_DP = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uk_deepl.json')
DEEPL = json.load(open(_DP, encoding='utf-8')) if os.path.exists(_DP) else {}   # {english html: ukrainian html} from tools/deepl_translate.py
APPJS_PAGES = {'index.html', 'pricing.html', 'ai-demo.html'}   # pages driven by app.js (its UK dictionary)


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
        a, b = element_end(s, st, tag)
        if a is None: continue
        v = DEEPL.get(s[a:b].strip()) or d.get(key)          # DeepL translation of this exact English text wins
        if v is None: continue
        s = s[:a] + v + s[b:]
    def ph(m):
        tag = m.group(0); k = re.search(r'data-ph="([^"]+)"', tag).group(1)
        en = re.search(r'placeholder="([^"]*)"', tag); v = DEEPL.get('ph::' + en.group(1)) if en else None
        v = v or d.get(k)
        if v is None: return tag
        return re.sub(r'placeholder="[^"]*"', 'placeholder="' + H.escape(H.unescape(v), quote=True) + '"', tag)
    s = re.sub(r'<(input|textarea)\b[^>]*data-ph="[^"]+"[^>]*>', ph, s)
    return s


def faq_pairs(s, qkey, akey, n, d=None):
    out = []
    for i in range(1, n + 1):
        q = re.search(r'data-i="%s"[^>]*>(.*?)</' % (qkey % i), s, re.S)
        a = re.search(r'data-i="%s"[^>]*>(.*?)</' % (akey % i), s, re.S)
        if not q or not a: continue
        qt, at = q.group(1), a.group(1)
        if d: qt, at = DEEPL.get(qt.strip()) or d.get(qkey % i, qt), DEEPL.get(at.strip()) or d.get(akey % i, at)   # same words as on the page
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
        svc = [('Website design & development', 'Створення сайтів під ключ', 400), ('Online store development', 'Створення інтернет-магазинів', 1100),
               ('Landing page', 'Лендінг під ключ', 400), ('Business automation with AI', 'Автоматизація бізнесу з AI', 400), ('Website & automation support', 'Супровід сайту й автоматизацій', 50)]
        g.append({'@type': 'OfferCatalog', 'name': 'Послуги' if lang == 'uk' else 'Services', 'itemListElement': [
            {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': (b if lang == 'uk' else a), 'provider': {'@id': BASE + '#org'}},
             'priceSpecification': {'@type': 'PriceSpecification', 'minPrice': p, 'priceCurrency': 'USD'}} for a, b, p in svc]})
        fq = faq_pairs(s, 'q%d', 'a%d', 9, d)
        if fq: g.append({'@type': 'FAQPage', 'mainEntity': fq, 'inLanguage': il})
    elif meta['type'] == 'work':
        g.append({'@type': 'CollectionPage', 'name': t, 'url': u, 'inLanguage': il,
                  'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': url(cf, lang), 'name': c[0]} for i, (cf, c) in enumerate(CASES.items())]}})
        g.append(crumbs([(home, url('index.html', lang)), ('Портфоліо' if lang == 'uk' else 'Work', u)]))
    elif meta['type'] == 'automation':
        g.append({'@type': 'Service', 'name': 'Автоматизація бізнесу з AI' if lang == 'uk' else 'AI business automation', 'url': u, 'description': desc,
                  'serviceType': ['AI agents', 'Chatbots', 'Workflow automation', 'CRM integration'], 'provider': {'@id': BASE + '#org'},
                  'areaServed': ORG['areaServed'], 'offers': {'@type': 'AggregateOffer', 'lowPrice': 250, 'highPrice': 900, 'priceCurrency': 'USD'}})
        fq = faq_pairs(s, 'f%d.q', 'f%d.a', 9, d)
        if fq: g.append({'@type': 'FAQPage', 'mainEntity': fq, 'inLanguage': il})
        g.append(crumbs([(home, url('index.html', lang)), ('Автоматизація бізнесу' if lang == 'uk' else 'Business automation', u)]))
    elif meta['type'] == 'about':
        g.append({'@type': 'ProfilePage', 'name': t, 'url': u, 'description': desc, 'inLanguage': il, 'isPartOf': {'@id': BASE + '#site'}, 'mainEntity': {'@id': BASE + '#valentyn'}})
        g.append(crumbs([(home, url('index.html', lang)), (GEN[f]['name'][1 if lang == 'uk' else 0], u)]))
    elif meta['type'] in ('page', 'tool'):
        nm = meta['name'][1 if lang == 'uk' else 0]
        if meta['type'] == 'tool':
            g.append({'@type': 'WebApplication', 'name': nm, 'url': u, 'description': desc, 'applicationCategory': 'DeveloperApplication',
                      'operatingSystem': 'Any', 'offers': {'@type': 'Offer', 'price': 0, 'priceCurrency': 'USD'}, 'inLanguage': il, 'provider': {'@id': BASE + '#org'}})
        else:
            g.append({'@type': 'WebPage', 'name': t, 'url': u, 'description': desc, 'inLanguage': il, 'isPartOf': {'@id': BASE + '#site'}})
        fq = faq_pairs(s, 'q%d', 'a%d', 9, d) if f == 'pricing.html' else []
        if fq: g.append({'@type': 'FAQPage', 'mainEntity': fq, 'inLanguage': il})
        g.append(crumbs([(home, url('index.html', lang)), (nm, u)]))
    elif meta['type'] in ('service', 'blog', 'article'):
        m = GEN[f]; nm = m['name'][1 if lang == 'uk' else 0]
        fq = faq_pairs(s, 'fq%d.q', 'fq%d.a', 9, d)
        if meta['type'] == 'service':
            g.append({'@type': 'Service', 'name': nm, 'serviceType': nm, 'url': u, 'description': desc, 'provider': {'@id': BASE + '#org'},
                      'areaServed': [{'@type': 'City', 'name': 'Луцьк' if lang == 'uk' else 'Lutsk'}, {'@type': 'AdministrativeArea', 'name': 'Волинська область' if lang == 'uk' else 'Volyn Oblast'}] if m.get('area') else ORG['areaServed'], 'inLanguage': il,
                      'offers': {'@type': 'Offer', 'priceCurrency': 'USD', 'priceSpecification': {'@type': 'PriceSpecification', 'minPrice': m['price'], 'priceCurrency': 'USD'}}})
            g.append(crumbs([(home, url('index.html', lang)), (nm, u)]))
        elif meta['type'] == 'blog':
            g.append({'@type': 'Blog', '@id': u + '#blog', 'name': t, 'url': u, 'description': desc, 'inLanguage': il, 'publisher': {'@id': BASE + '#org'},
                      'blogPost': [{'@type': 'BlogPosting', 'headline': GEN[a]['name'][1 if lang == 'uk' else 0], 'url': url(a, lang), 'datePublished': GEN[a]['date']} for a in m['posts']]})
            g.append(crumbs([(home, url('index.html', lang)), (nm, u)]))
        else:
            g.append({'@type': 'BlogPosting', 'headline': nm, 'description': desc, 'url': u, 'mainEntityOfPage': u, 'inLanguage': il,
                      'datePublished': m['date'], 'dateModified': m.get('mod', m['date']), 'author': {'@id': BASE + '#valentyn'}, 'publisher': {'@id': BASE + '#org'},
                      'image': BASE + 'assets/og/%s-%s.jpg' % (meta['og'], lang)})
            g.append(crumbs([(home, url('index.html', lang)), ('Блог' if lang == 'uk' else 'Blog', url('blog.html', lang)), (nm, u)]))
        if fq: g.append({'@type': 'FAQPage', 'mainEntity': fq, 'inLanguage': il})
    else:
        c = CASES[f]
        g.append({'@type': 'CreativeWork', 'name': c[0] + ' — ' + (c[3] if lang == 'uk' else c[2]), 'url': u, 'description': desc, 'inLanguage': il,
                  'image': BASE + 'assets/og/case-%s.jpg' % c[1], 'dateCreated': '2026', 'creator': {'@id': BASE + '#valentyn'},
                  'genre': 'Web design', 'keywords': 'web design, website development, UI/UX, GSAP animation'})
        g.append(crumbs([(home, url('index.html', lang)), ('Портфоліо' if lang == 'uk' else 'Work', url('work.html', lang)), (c[0], u)]))
    return json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False, separators=(',', ':'))


def seo_block(f, lang, s, d=None):
    t, desc = PAGES[f][lang]; og = PAGES[f]['og']
    img = BASE + 'assets/og/%s.jpg' % (og if og.startswith('case-') else og + ('-uk' if lang == 'uk' else '-en'))
    e = lambda x: H.escape(x, quote=True)
    return '\n'.join([
        '<!-- seo:start (generated by tools/seo_i18n.py) -->',
        # security baseline the static host lets a page set itself (no plugins, no <base> hijack, https only)
        '<meta http-equiv="Content-Security-Policy" content="base-uri \'self\'; form-action \'self\'; object-src \'none\'; upgrade-insecure-requests">',
        f'<title>{e(t)}</title>',
        f'<meta name="description" content="{e(desc)}">',
        '<meta name="robots" content="%s">' % ('noindex, nofollow' if os.environ.get('SEO_NOINDEX') else 'index, follow, max-image-preview:large'),
        f'<link rel="canonical" href="{url(f, lang)}">',
        f'<link rel="alternate" hreflang="en" href="{url(f, "en")}">',
        f'<link rel="alternate" hreflang="uk" href="{url(f, "uk")}">',
        f'<link rel="alternate" hreflang="x-default" href="{url(f, "en")}">',
        '<meta property="og:type" content="%s">' % ('article' if PAGES[f]['type'] == 'article' else 'website'),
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
        *analytics(),
        '<!-- seo:end -->'])


def put_seo(s, block):
    s = re.sub(r'<!-- seo:start.*?<!-- seo:end -->\n?', '', s, flags=re.S)
    for pat in [r'<title>.*?</title>\n?', r'<meta name="description"[^>]*>\n?', r'<meta property="og:[^"]+"[^>]*>\n?', r'<meta name="twitter:[^"]+"[^>]*>\n?',
                r'<meta name="robots"[^>]*>\n?', r'<link rel="canonical"[^>]*>\n?', r'<link rel="alternate" hreflang[^>]*>\n?']:
        s = re.sub(pat, '', s, flags=re.S)
    m = re.search(r'<meta name="viewport"[^>]*>\n', s)
    return s[:m.end()] + block + '\n' + s[m.end():]


ALT_UK = [(' — website design case"', ' — кейс вебдизайну"'), (' case cover"', ' — обкладинка кейсу"'), ('alt="Valentyn Bilan"', 'alt="Валентин Білан"'),
          ('alt="Valentyn Bilan, web designer and developer"', 'alt="Валентин Білан, вебдизайнер і розробник"')]


def to_uk(s, f, d):
    s = translate(s, d)
    for a, b in ALT_UK: s = s.replace(a, b)
    s = s.replace('<b>24 h</b>', '<b>24 год</b>')
    # the texts are already in the HTML: an empty dictionary keeps the page script from putting the older wording back
    # (only on pages whose script re-applies it; brief.js reads its messages from the dictionary)
    i = s.find('const UK = {')
    if i >= 0 and '\napply(lang)' in s:
        j = s.index('{', i); depth = 0; q = None; k = j
        while True:
            ch = s[k]
            if q:
                if ch == '\\': k += 2; continue
                if ch == q: q = None
            elif ch in '\'"`': q = ch
            elif ch == '{': depth += 1
            elif ch == '}':
                depth -= 1
                if depth == 0: break
            k += 1
        s = s[:j] + '{}' + s[k + 1:]
    if f == 'index.html':   # headline without JS (search engines, first paint)
        s = s.replace('id="sel">Website<', 'id="sel">Сайт<').replace('aria-label="Website development and business automation. Your business on autopilot."', 'aria-label="Створення сайтів під ключ і автоматизація бізнесу. Ваш бізнес на автопілоті."')
    s = re.sub(r'\$(\d{1,2}),(\d{3})(?=\D)', '$\\1\u00a0\\2', s)   # $1,100 → $1 100
    # Ukrainian pages paint their headline in the Cyrillic subsets: preload those too (the Latin serif still sets the line box)
    s = re.sub(r'<link rel="preload" href="fonts/instrument-serif-latin-400-italic\.woff2"[^>]*>\n', lambda m: m.group(0) + UK_FONTS, s, count=1)
    s = s.replace('<html lang="en"', '<html lang="uk" data-base="../"', 1)
    s = re.sub(r'(?<=[\s"\'(,])(assets|fonts|vendor)/', r'../\1/', s)
    s = re.sub(r'(?<=["\'])(all\.css|theme\.js|app\.js|pages\.css|pages\.js|site\.css|site\.js|game\.js|brief\.js)', r'../\1', s)
    return s


import hashlib
_HASH = {}


def bust(s):
    """?v=<content hash> on our own css/js, so browsers never keep an old copy after a deploy."""
    def h(m):
        f = m.group(1)
        if f not in _HASH:
            p = os.path.join(ROOT, f)
            _HASH[f] = hashlib.md5(open(p, 'rb').read()).hexdigest()[:8] if os.path.exists(p) else ''
        return f'{f}?v={_HASH[f]}"' if _HASH[f] else m.group(0)
    return re.sub(r'(?<=["/])((?:all|app|site|theme|pages|game)\.(?:js|css))(?:\?v=[^"]*)?"', h, s)


def prerender_work(s, lang):
    """work.html draws its grid with JS; put the same cards into the HTML so crawlers see every case (JS re-renders on load)."""
    if 'id="wkg"' not in s: return s
    js = s[s.index('const CASES = ['):]
    js = js[:js.index('const UK = {')]
    out = subprocess.run(['node', '-e', js.replace('const ', 'var ') + ';process.stdout.write(JSON.stringify({CASES, SOON, T}))'], capture_output=True, text=True)
    if out.returncode: sys.exit('work prerender failed: ' + out.stderr)
    D = json.loads(out.stdout); L = 1 if lang == 'uk' else 0
    GO = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>'
    e = lambda x: H.escape(x, quote=True)
    cards = []
    for i, c in enumerate(D['CASES']):
        ty, p = c[lang]; src = lambda x: f"{c['img']}{x}.webp{c.get('q', '')}"
        cards.append(f'<article class="wk-c" data-cat="{c["cat"]}" style="--c:{c["c"]}"><a class="wk-cv" href="{c["url"]}">'
                     f'<img src="{src("-sm")}" srcset="{src("-th")} 800w, {src("-sm")} 1200w, {src("-md")} 1800w" sizes="(max-width:700px) 100vw, (max-width:1100px) 50vw, 56vw" '
                     f'alt="{e(c["n"])} — {e(ty)}" loading="{"eager" if i < 1 else "lazy"}"{"" if i else ' fetchpriority="high"'} decoding="async" width="1600" height="1100">'
                     f'<span class="wk-tg"><span>{D["T"][c["k"]][L]}</span><span>{c.get("y", 2026)}</span></span><span class="wk-go" aria-hidden="true">{GO}</span></a>'
                     f'<div class="wk-i"><span class="n">{i + 1:02d}</span><h2><a href="{c["url"]}">{e(c["n"])}</a></h2><span class="ty">{e(ty)}</span><p>{p}</p></div></article>')
    s = re.sub(r'<div class="wk-g" id="wkg">.*?</div>\n</section>', lambda _: '<div class="wk-g" id="wkg">' + ''.join(cards) + '</div>\n</section>', s, count=1, flags=re.S)
    c0 = D['CASES'][0]; src = lambda x: f"{c0['img']}{x}.webp{c0.get('q', '')}"   # first cover = LCP: fetch it right away
    s = re.sub(r'<link rel="preload" as="image"[^>]*>\n', '', s)
    s = s.replace('<link rel="preload"', f'<link rel="preload" as="image" fetchpriority="high" imagesrcset="{src("-th")} 800w, {src("-sm")} 1200w, {src("-md")} 1800w" imagesizes="(max-width:700px) 100vw, (max-width:1100px) 50vw, 56vw">\n<link rel="preload"', 1)
    s = re.sub(r'<sup id="wkn">[^<]*</sup>', '<sup id="wkn">(%02d)</sup>' % len(D['CASES']), s, count=1)
    return s


def bundle_css():
    """theme.css + site.css + ds.css → all.css: one minified, render-blocking request instead of three."""
    c = '\n'.join(open(os.path.join(ROOT, f), encoding='utf-8').read() for f in ('theme.css', 'site.css', 'ds.css'))
    c = re.sub(r'/\*.*?\*/', '', c, flags=re.S)
    c = re.sub(r'\s*\n\s*', '', c)
    c = re.sub(r'\s*([{};,])\s*', r'\1', c).replace(';}', '}')
    open(os.path.join(ROOT, 'all.css'), 'w', encoding='utf-8').write('/* generated from theme.css + site.css + ds.css by tools/seo_i18n.py */' + c)


UK_FONTS = ''.join('<link rel="preload" href="fonts/%s.woff2" as="font" type="font/woff2" crossorigin>\n' % f
                   for f in ('inter-tight-cyrillic-wght-normal', 'cormorant-garamond-cyrillic-500-italic'))


def prerender_slide(s, appjs, lang):
    """home page: the first card of the hero slider goes into the HTML (app.js adds the other cards)"""
    i = appjs.index('const CASES = ['); src = appjs[i:appjs.index('\n];', i) + 3]
    out = subprocess.run(['node', '-e', src + ';process.stdout.write(JSON.stringify(CASES[0]))'], capture_output=True, text=True)
    if out.returncode: sys.exit('slide prerender failed: ' + out.stderr)
    n, art, sub, link, col = json.loads(out.stdout)[:5]
    base = '../' if lang == 'uk' else ''; sm = base + art[4:]; th = sm.replace('-sm.webp', '-th.webp'); e = lambda x: H.escape(x, quote=True)
    go = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>'
    card = (f'<a class="hs-c cur" data-pre data-c="{col}" href="{link}"><div class="cv"><img class="art" src="{th}" srcset="{th} 800w, {sm} 1200w" sizes="(max-width:900px) 66vw, 23vw" '
            f'alt="{e(n)} — {e(sub[lang])}" fetchpriority="high" style="width:100%;height:100%;object-fit:cover"><div class="tg"><span>{"Кейс" if lang == "uk" else "Case"} 01</span></div></div>'
            f'<div class="row3"><div class="r2"><b>{e(n)}</b><small>{e(sub[lang])}</small></div><span class="go2" aria-hidden="true">{go}</span></div></a>')
    return re.sub(r'(<div class="hs-track" id="hst" tabindex="0">).*?</div>(?=\n\s*<div class="hs-ctl">)', lambda m: m.group(1) + card + '</div>', s, count=1, flags=re.S)


def prerender_packages(s, appjs, lang):
    """home + prices: the package list with prices goes into the HTML for bots without JS (app.js draws it again)"""
    i = appjs.index('const PKG = ['); src = appjs[i:appjs.index('\n];', i) + 3]
    out = subprocess.run(['node', '-e', src + ';process.stdout.write(JSON.stringify(PKG))'], capture_output=True, text=True)
    if out.returncode: sys.exit('packages prerender failed: ' + out.stderr)
    b = ''.join('<button type="button" class="pb" role="tab" id="tab-%s" aria-controls="pp" aria-selected="%s" tabindex="%d"><span class="n">0%d</span><span class="nm">%s<span class="ser">%s</span></span><span class="pr">%s</span></button>'
                % (p['id'], 'true' if n == 3 else 'false', 0 if n == 3 else -1, n + 1, p['name'], p[lang]['k'], p[lang]['pr']) for n, p in enumerate(json.loads(out.stdout)))
    return re.sub(r'(<div class="pl" id="pl"[^>]*>).*?</div>(?=\n\s*<div class="pp" id="pp")', lambda m: m.group(1) + b + '</div>', s, count=1, flags=re.S)


def main():
    # design system guard: any raw font-size that slipped in becomes a --t-* token before the build
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'type_scale.py')], check=True)
    bundle_css()
    os.makedirs(os.path.join(ROOT, 'uk'), exist_ok=True)
    appjs = open(os.path.join(ROOT, 'app.js'), encoding='utf-8').read()
    global BASE_UK
    BASE_UK = dict(extract_obj(appjs, 'const UK = {'))
    sj = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shared_uk.json')
    if os.path.exists(sj): BASE_UK.update(json.load(open(sj, encoding='utf-8')))
    urls = []
    for f in PAGES:
        p = os.path.join(ROOT, f)
        if not os.path.exists(p): continue
        s = open(p, encoding='utf-8').read()
        own = f in APPJS_PAGES
        d = extract_obj(appjs if own else s, 'const UK = {')
        if not own: d = {**BASE_UK, **d}   # shared footer / contact form texts
        s0 = s
        if f == 'work.html': s = prerender_work(s, 'en')
        if f == 'index.html': s = prerender_slide(s, appjs, 'en')
        if f in ('index.html', 'pricing.html'): s = prerender_packages(s, appjs, 'en')
        en = bust(put_seo(s, seo_block(f, 'en', s)))
        if en != s0: open(p, 'w', encoding='utf-8').write(en)
        uk = to_uk(en, f, d)
        if f == 'work.html': uk = prerender_work(uk, 'uk')
        if f == 'index.html': uk = prerender_slide(uk, appjs, 'uk')
        if f in ('index.html', 'pricing.html'): uk = prerender_packages(uk, appjs, 'uk')
        uk = put_seo(uk, seo_block(f, 'uk', en, d))
        open(os.path.join(ROOT, 'uk', f), 'w', encoding='utf-8').write(uk)
        urls.append(f)
    # sitemap with hreflang alternates
    pr = lambda f: '1.0' if f == 'index.html' else '0.9' if f in ('automation.html', 'work.html', 'pricing.html') or PAGES[f]['type'] == 'service' else '0.8' if PAGES[f]['type'] in ('blog', 'article') else '0.7'
    items = []
    for f in urls:
        for lang in ('en', 'uk'):
            items.append('  <url><loc>%s</loc><lastmod>%s</lastmod><priority>%s</priority>\n'
                         '    <xhtml:link rel="alternate" hreflang="en" href="%s"/>\n    <xhtml:link rel="alternate" hreflang="uk" href="%s"/>\n'
                         '    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>\n  </url>' % (url(f, lang), TODAY, pr(f), url(f, 'en'), url(f, 'uk'), url(f, 'en')))
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(items) + '\n</urlset>\n')
    bots = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot-Extended', 'Bingbot', 'Googlebot']
    rb = 'User-agent: *\nAllow: /\n\n# AI search & assistants are welcome\n' + ''.join('User-agent: %s\nAllow: /\n\n' % b for b in bots)
    open(os.path.join(ROOT, 'robots.txt'), 'w').write(rb + 'Sitemap: %ssitemap.xml\n' % BASE)
    open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8').write(llms())
    print('built', len(urls), 'pages ×2 languages')


def llms():
    L = ['# Bilan Design — Valentyn Bilan', '',
         '> Ukrainian web designer & developer (Volyn, Ukraine; works with clients in Ukraine, Poland and worldwide). '
         'Turnkey websites, online stores (WooCommerce, Shopify), landing pages with motion design, AI chatbots, AI agents and business process automation (n8n, Make.com). '
         'Site in English and Ukrainian (/uk/). Contact: Telegram @bilan_valentyn, Instagram @bilan.valentyn.', '',
         '## Services and starting prices (USD)',
         '- [Website development](%swebsites.html): business website from $950, creative multi-page site from $1,750' % BASE,
         '- [Online store development](%sonline-store.html): store from $1,100, brand store from $1,900, store care $50/month' % BASE,
         '- [Landing page development](%slanding-page.html): from $400, premium with advanced animation from $700' % BASE,
         '- [AI chatbots for business](%schatbots.html): FAQ bot from $280, AI sales bot from $550, AI agent from $700' % BASE,
         '- [Telegram bots for business](%stelegram-bot.html): simple bot from $280, bot with payments or bookings from $550, bot with an AI agent from $700' % BASE,
         '- [Website development in Lutsk and Volyn](%swebsites-lutsk.html): from $400' % BASE,
         '- [AI business automation](%sautomation.html): single flow from $200, Autopilot package from $400' % BASE,
         '- [All prices and a project cost calculator](%spricing.html)' % BASE,
         '- [Project brief](%sbrief.html): takes about 7 minutes, price and timeline within 24 hours' % BASE,
         '- [Live AI assistant demo](%sai-demo.html)' % BASE,
         '- [About Valentyn Bilan: experience, working terms, client reviews and profiles](%sabout.html)' % BASE, '',
         '## Portfolio', '- [All work](%swork.html)' % BASE]
    L += ['- [%s](%s): %s' % (c[0], url(cf, 'en'), c[4]) for cf, c in CASES.items()]
    L += ['', '## Automation cases (Make.com, ChatGPT, Telegram, Google Sheets and other services)',
          '- [Content factory](%sautomation.html#case-content): AI writes quotes, makes pictures, translates into three languages and publishes posts to Instagram, Facebook and X' % BASE,
          '- [School on autopilot](%sautomation.html#case-school): after payment a Telegram bot gives the first lesson and then sends a new one every day' % BASE,
          '- [Store in your pocket](%sautomation.html#case-store): WooCommerce cart contents arrive in the owner\'s Telegram' % BASE,
          '- [Telegram channel on autopilot](%sautomation.html#case-channel): news from RSS rewritten by AI, illustrated and published automatically' % BASE,
          '- [AI assistant in Telegram](%sautomation.html#case-assistant): ChatGPT inside a Telegram bot' % BASE]
    L += ['', '## Blog']
    for f, m in GEN.items():
        if m['type'] == 'article': L.append('- [%s](%s): %s' % (m['name'][0], url(f, 'en'), m['en'][1]))
    L += ['', '## Ukrainian versions', '- Every page has a Ukrainian version at %suk/<page>' % BASE, '']
    return '\n'.join(L)


if __name__ == '__main__':
    main()
