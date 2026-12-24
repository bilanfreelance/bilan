#!/usr/bin/env python3
"""
Bilan Design — builds v2/privacy.html (Privacy & cookie policy, EN + UK dictionary).

  python3 tools/make_privacy.py     # then tools/shared.py and tools/seo_i18n.py (the deploy runs seo_i18n.py)

Layout is taken from a blog article page (header, article styles, footer); only the article body
and the page's UK dictionary are replaced.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', 'v2')
TPL = os.path.join(ROOT, 'blog-website-cost.html')
OUT = os.path.join(ROOT, 'privacy.html')
UPDATED = ('24 December 2026', '24 грудня 2026')
EMAIL = 'bilan.webdesign@gmail.com'

# (id, en title, uk title, en html, uk html)
SECTIONS = [
 ('who', 'Who is responsible', 'Хто відповідає за дані',
  f'<p>This website is run by <strong>Valentyn Bilan</strong> (Bilan Design), a freelance web designer and developer based in Volyn Oblast, Ukraine. '
  f'I am the controller of the personal data described here. For any privacy question write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>',
  f'<p>Цей сайт веде <strong>Валентин Білан</strong> (Bilan Design), веб-дизайнер і розробник-фрилансер з Волинської області, Україна. '
  f'Я є контролером персональних даних, описаних нижче. З будь-яких питань щодо даних пишіть на <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'),
 ('data', 'What data I collect and why', 'Які дані я збираю і навіщо',
  '<ul><li><strong>Contact form and messages.</strong> Your name, contact (phone, email or messenger), project type, budget, message, answers in the project brief and the page you wrote from. If you send a request through the site helper, the questions you typed there are added to it; without a request the chat stays in your browser, with one exception: if the helper has no answer, the text of that question is saved for up to 3 months so that I can add an answer. It is stored without your name or IP address, and emails, phone numbers and links are removed automatically. '
  'I use them only to reply and prepare an offer. Legal basis: steps before a contract at your request and my legitimate interest in answering (GDPR Art. 6(1)(b), (f)).</li>'
  '<li><strong>Analytics — only with your consent.</strong> Google Analytics 4 and Microsoft Clarity show which pages are visited, from which device and source, '
  'how far people scroll and where they click (Clarity also records anonymised sessions; text you type into fields is masked). Legal basis: consent (Art. 6(1)(a)).</li>'
  '<li><strong>Own cookie-less counter.</strong> The site counts page views and clicks on contact links for my own weekly reports. It sets no cookies and stores no IP address — '
  'unique visits are counted with a hash that changes every day. Legal basis: legitimate interest in knowing that the site works (Art. 6(1)(f)).</li>'
  '<li><strong>Server logs.</strong> The hosting provider keeps standard technical logs (IP address, browser, time of request) for security and to keep the site running.</li></ul>'
  '<p>I do not sell data, use advertising cookies or build marketing profiles.</p>',
  '<ul><li><strong>Форма заявки й повідомлення.</strong> Ваше ім’я, контакт (телефон, email чи месенджер), тип проєкту, бюджет, повідомлення, відповіді в брифі і сторінка, з якої ви написали. Якщо ви надсилаєте заявку через помічника на сайті, до неї додаються питання, які ви там написали; без заявки розмова лишається у вашому браузері, з одним винятком: якщо помічник не знає відповіді, текст цього питання зберігається до 3 місяців, щоб я міг додати відповідь. Він зберігається без вашого імені та IP-адреси, а email, номери телефонів і посилання прибираються автоматично. '
  'Я використовую їх лише для відповіді та підготовки пропозиції. Правова підстава: дії до укладення договору на ваш запит і мій законний інтерес відповісти (GDPR ст. 6(1)(b), (f)).</li>'
  '<li><strong>Аналітика — лише з вашої згоди.</strong> Google Analytics 4 і Microsoft Clarity показують, які сторінки відвідують, з якого пристрою й джерела, '
  'як далеко гортають і куди клікають (Clarity також записує знеособлені сесії; текст, який ви вводите в поля, прихований). Правова підстава: згода (ст. 6(1)(a)).</li>'
  '<li><strong>Власний лічильник без cookie.</strong> Сайт рахує перегляди сторінок і кліки по контактах для моїх щотижневих звітів. Він не ставить cookie й не зберігає IP-адресу — '
  'унікальні візити рахуються за хешем, який змінюється щодня. Правова підстава: законний інтерес знати, що сайт працює (ст. 6(1)(f)).</li>'
  '<li><strong>Журнали сервера.</strong> Хостинг-провайдер зберігає стандартні технічні журнали (IP-адреса, браузер, час запиту) для безпеки й стабільної роботи сайту.</li></ul>'
  '<p>Я не продаю дані, не використовую рекламні cookie й не будую маркетингові профілі.</p>'),
 ('cookies', 'Cookies and local storage', 'Cookie та локальне сховище',
  '<p>Analytics cookies are set <strong>only after you click “Accept”</strong> in the banner. Without consent the site works fully, and no analytics scripts are loaded.</p>'
  '<table><thead><tr><th>Name</th><th>Purpose</th><th>Kept</th></tr></thead><tbody>'
  '<tr><td>ck</td><td>Remembers your cookie choice (necessary, local storage)</td><td>6 months</td></tr>'
  '<tr><td>theme, lang</td><td>Light/dark theme and language (necessary, local storage)</td><td>Until you clear the browser</td></tr><tr><td>brief</td><td>Draft of your project brief, stays in your browser (necessary, local storage)</td><td>Until you send it or clear the browser</td></tr><tr><td>bd-chat</td><td>Your conversation with the site helper, so it continues on the next page (necessary, session storage)</td><td>Until you close the tab</td></tr>'
  '<tr><td>_ga, _ga_*</td><td>Google Analytics — distinguishes visits (consent)</td><td>Up to 2 years</td></tr>'
  '<tr><td>_clck, _clsk, CLID, MUID</td><td>Microsoft Clarity — links pages of one visit (consent)</td><td>1 day – 1 year</td></tr>'
  '</tbody></table>'
  '<p>You can change your mind at any time: open <a href="#cookies" data-cookie-settings>cookie settings</a> (also in the footer of every page) and click “Decline” — analytics stops and its cookies are deleted.</p>',
  '<p>Аналітичні cookie ставляться <strong>лише після того, як ви натиснете «Прийняти»</strong> в банері. Без згоди сайт працює повністю, а скрипти аналітики не завантажуються.</p>'
  '<table><thead><tr><th>Назва</th><th>Для чого</th><th>Термін</th></tr></thead><tbody>'
  '<tr><td>ck</td><td>Пам’ятає ваш вибір щодо cookie (необхідне, локальне сховище)</td><td>6 місяців</td></tr>'
  '<tr><td>theme, lang</td><td>Світла/темна тема й мова (необхідне, локальне сховище)</td><td>Поки не очистите браузер</td></tr><tr><td>brief</td><td>Чернетка вашого брифу, лежить у вашому браузері (необхідне, локальне сховище)</td><td>Поки не надішлете або не очистите браузер</td></tr><tr><td>bd-chat</td><td>Ваша розмова з помічником на сайті, щоб вона продовжилася на наступній сторінці (необхідне, сховище сеансу)</td><td>Поки не закриєте вкладку</td></tr>'
  '<tr><td>_ga, _ga_*</td><td>Google Analytics — розрізняє візити (за згодою)</td><td>До 2 років</td></tr>'
  '<tr><td>_clck, _clsk, CLID, MUID</td><td>Microsoft Clarity — пов’язує сторінки одного візиту (за згодою)</td><td>1 день – 1 рік</td></tr>'
  '</tbody></table>'
  '<p>Ви можете змінити рішення будь-коли: відкрийте <a href="#cookies" data-cookie-settings>налаштування cookie</a> (посилання є й у футері кожної сторінки) і натисніть «Відхилити» — аналітика зупиниться, а її cookie буде видалено.</p>'),
 ('share', 'Who receives the data', 'Хто отримує дані',
  '<ul><li><strong>Telegram</strong> — form enquiries arrive in my private Telegram chat.</li>'
  '<li><strong>Google</strong> — enquiries are also sent to my Gmail; Google Analytics (Google Ireland Ltd.) if you consent.</li>'
  '<li><strong>Microsoft</strong> — Microsoft Clarity (Microsoft Ireland Operations Ltd.) if you consent.</li>'
  '<li><strong>Hosting Ukraine</strong> (ukraine.com.ua) — hosts the website and the enquiry records.</li></ul>'
  '<p>Some of these providers process data outside the EU/EEA, including in Ukraine and the USA. Where required, transfers rely on the EU–US Data Privacy Framework '
  'or the European Commission’s Standard Contractual Clauses used by these providers.</p>',
  '<ul><li><strong>Telegram</strong> — заявки з форми надходять у мій приватний чат у Telegram.</li>'
  '<li><strong>Google</strong> — заявки також надсилаються на мою пошту Gmail; Google Analytics (Google Ireland Ltd.), якщо ви дали згоду.</li>'
  '<li><strong>Microsoft</strong> — Microsoft Clarity (Microsoft Ireland Operations Ltd.), якщо ви дали згоду.</li>'
  '<li><strong>Хостинг Україна</strong> (ukraine.com.ua) — хостинг сайту й записів про заявки.</li></ul>'
  '<p>Частина цих сервісів обробляє дані за межами ЄС/ЄЕЗ, зокрема в Україні та США. Де це потрібно, передавання ґрунтується на EU–US Data Privacy Framework '
  'або стандартних договірних умовах Європейської комісії, які використовують ці сервіси.</p>'),
 ('keep', 'How long I keep it', 'Скільки зберігаються дані',
  '<ul><li>Enquiries — up to 2 years after our last contact; if we work together, as long as needed for the project and accounting.</li>'
  '<li>Google Analytics — 14 months. Microsoft Clarity — recordings 30 days, heatmaps up to 13 months.</li>'
  '<li>Own counter — aggregated, without personal data.</li></ul>',
  '<ul><li>Заявки — до 2 років після нашого останнього контакту; якщо ми співпрацюємо — скільки потрібно для проєкту й обліку.</li>'
  '<li>Google Analytics — 14 місяців. Microsoft Clarity — записи сесій 30 днів, теплові карти до 13 місяців.</li>'
  '<li>Власний лічильник — узагальнені дані без персональної інформації.</li></ul>'),
 ('rights', 'Your rights', 'Ваші права',
  f'<p>You can ask me to give you a copy of your data, correct it, delete it, restrict or object to its use, or move it to someone else, and you can withdraw consent at any time. '
  f'Just write to <a href="mailto:{EMAIL}">{EMAIL}</a> — I reply within 30 days. If you are in the EU, you can also complain to your national data protection authority '
  f'(for example, UODO in Poland); in Ukraine — to the Ukrainian Parliament Commissioner for Human Rights.</p>',
  f'<p>Ви можете попросити копію своїх даних, виправити їх, видалити, обмежити чи заперечити проти їх використання або передати іншій особі, а також будь-коли відкликати згоду. '
  f'Просто напишіть на <a href="mailto:{EMAIL}">{EMAIL}</a> — відповім протягом 30 днів. Якщо ви в ЄС, можете також поскаржитися до національного органу із захисту даних '
  f'(наприклад, UODO в Польщі); в Україні — до Уповноваженого Верховної Ради з прав людини.</p>'),
 ('security', 'Security and children', 'Безпека та діти',
  '<p>The site works only over HTTPS, the form is protected from spam and abuse, and enquiry records are not publicly accessible. '
  'The site is not intended for children under 16, and I do not knowingly collect their data.</p>',
  '<p>Сайт працює лише через HTTPS, форма захищена від спаму й зловживань, а записи про заявки недоступні публічно. '
  'Сайт не призначений для дітей до 16 років, і я свідомо не збираю їхніх даних.</p>'),
 ('changes', 'Changes', 'Зміни',
  '<p>If this policy changes, the new version will appear on this page with a new date. If analytics tools change, the cookie banner will ask for your consent again.</p>',
  '<p>Якщо політика зміниться, нова версія з’явиться на цій сторінці з новою датою. Якщо зміняться інструменти аналітики, банер cookie знову попросить вашої згоди.</p>'),
]

H1 = ('<span class="l"><span class="mk">Privacy</span></span> <span class="l"><span class="ser">&amp;</span> cookie policy<span class="acc">.</span></span>',
      '<span class="l"><span class="mk">Політика</span> конфіден&shy;ційності</span> <span class="l"><span class="ser">та</span> cookie<span class="acc">.</span></span>')
LEAD = ('What data this site collects, why, who sees it and how to say no. Short and in plain words.',
        'Які дані збирає цей сайт, навіщо, хто їх бачить і як відмовитися. Коротко й простими словами.')
TLDR = ('The form sends me only what you type in. Analytics (Google Analytics, Microsoft Clarity) runs only if you click “Accept”. No ads, no data selling.',
        'Форма надсилає мені лише те, що ви ввели. Аналітика (Google Analytics, Microsoft Clarity) працює лише після «Прийняти». Без реклами й продажу даних.')
BACK = '<svg width="16" height="16" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M15 9H3M8 4 3 9l5 5"/></svg>'


def main():
    s = open(TPL, encoding='utf-8').read()
    uk = {'pv.home': 'Головна', 'pv.upd': 'Оновлено', 'pv.date': UPDATED[1], 'pv.h1': H1[1], 'pv.lead': LEAD[1], 'pv.tldr': TLDR[1], 'x.toc': 'Зміст'}
    toc, body = [], []
    for i, (sid, te, tu, he, hu) in enumerate(SECTIONS):
        uk[f'pv.t{i}'] = tu; uk[f'pv.b{i}'] = hu
        toc.append(f'<a href="#{sid}"><span data-i="pv.t{i}">{te}</span></a>')
        body.append(f'<h2 id="{sid}" data-i="pv.t{i}">{te}</h2><div data-i="pv.b{i}">{he}</div>')
    main_html = (
        '<div class="prog" aria-hidden="true"></div>'
        f'<section class="wrap grid art-h"><div class="crumbs"><a href="./">{BACK}<span data-i="pv.home">Home</span></a></div>'
        f'<div class="mt"><span><span data-i="pv.upd">Updated</span></span><span><span data-i="pv.date">{UPDATED[0]}</span></span></div>'
        f'<h1 class="h1" data-i="pv.h1">{H1[0]}</h1><p class="art-lead" data-i="pv.lead">{LEAD[0]}</p></section>'
        '<article class="wrap grid art"><nav class="toc" aria-label="Contents"><b data-i="x.toc">Contents</b>' + ''.join(toc) + '</nav>'
        f'<div class="prose"><div class="tldr"><b>TL;DR</b><p style="margin:0" data-i="pv.tldr">{TLDR[0]}</p></div>' + ''.join(body) + '</div></article>\n')
    a = s.index('<div class="prog"'); b = s.index('<!-- shared:contact -->')
    s = s[:a] + main_html + s[b:]
    # page dictionary: keep the shared keys of the template, drop the article's own
    m = re.search(r'const UK = (\{.*?\n\});', s, re.S)
    old = json.loads(m.group(1))
    keep = {k: v for k, v in old.items() if not re.match(r'^blog', k)}
    keep.update(uk)
    s = s[:m.start(1)] + json.dumps(keep, ensure_ascii=False, indent=0) + s[m.end(1):]
    open(OUT, 'w', encoding='utf-8').write(s)
    print('privacy.html written,', len(SECTIONS), 'sections')


if __name__ == '__main__':
    main()
