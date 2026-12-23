#!/usr/bin/env python3
"""
Bilan Design — automation cases (automation.html: two sections; work.html: a short list with links).

  python3 tools/auto_cases.py      # then tools/seo_i18n.py

Idempotent: replaces the blocks between <!-- auto:… --> markers. Every text is written here in English + Ukrainian;
Ukrainian goes to tools/uk_deepl.json, from which seo_i18n.py builds /uk/. Pictures are HTML/SVG scenes: no image files.
A scene is a list of [data-s="n"] elements; the script switches them on one by one while the scene is on screen.
"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', 'v2')
UK = {}; N = [0]
GO = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>'
OK = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m3 8.5 3 3 7-7"/></svg>'
TG = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="currentColor"><path d="M21.5 4 2.8 11.3c-.9.4-.9 1.2 0 1.5l4.6 1.4 1.8 5.4c.3.7.9.8 1.4.3l2.6-2.4 4.7 3.4c.8.5 1.5.2 1.7-.8L22.8 5c.2-1-.5-1.4-1.3-1z"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>'


def t(tag, en, uk, attrs=''):
    N[0] += 1; UK[en] = uk
    return f'<{tag}{" " + attrs if attrs else ""} data-i="ac.{N[0]}">{en}</{tag}>'


def btn(name, ghost=False):
    en, uk = 'I want the same', 'Хочу так само'
    return (f'<a class="btn{" ghost" if ghost else ""} sm" href="#contact" data-want="{name[0]}" data-want-uk="{name[1]}"><span class="t">' + t('span', en, uk) + t('span', en, uk) + f'</span><span class="ic">{GO}{GO}</span></a>')


def art(k):
    """small generated-looking landscapes for the demo posts"""
    c = [('#1b2a6b', '#f08a5d', '#ffd9a0', '#26305f', '#121736'), ('#0c3b3a', '#5fd0a8', '#e9fff4', '#145450', '#08211f'), ('#3a1550', '#e0679b', '#ffe0ee', '#4d1e63', '#1d0a2b')][k]
    d = [('M0 92 38 58l26 22 34-40 42 44 24-18 36 34v48H0z', 'M0 122 48 92l40 24 46-30 66 38v24H0z'), ('M0 96q26-22 52 0t52 0 52 0 44-6v58H0z', 'M0 120q32-18 64 0t64 0 72 0v28H0z'), ('M0 104 60 60l50 38 40-26 50 36v40H0z', 'M0 126q50-34 100-6t100-10v38H0z')][k]
    return (f'<svg class="art" viewBox="0 0 200 148" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="ag{k}" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{c[0]}"/><stop offset="1" stop-color="{c[1]}"/></linearGradient></defs>'
            f'<path fill="url(#ag{k})" d="M0 0h200v148H0z"/><circle cx="{[118, 78, 104][k]}" cy="{[50, 44, 46][k]}" r="{[17, 13, 21][k]}" fill="{c[2]}"/><path fill="{c[3]}" d="{d[0]}"/><path fill="{c[4]}" d="{d[1]}"/></svg>')


# ---------- scenes ----------
def sc_content():
    st = [('Idea', 'Ідея'), ('Text', 'Текст'), ('Picture', 'Картинка'), ('Design', 'Дизайн'), ('Publishing', 'Публікація')]
    rail = ''.join(f'<li class="lt" data-s="{i + 1}"><i>{i + 1}</i>' + t('span', *x) + '</li>' for i, x in enumerate(st))
    q = [('EN', 'Small steps beat big plans.'), ('UA', 'Малі кроки сильніші за великі плани.'), ('DE', 'Kleine Schritte schlagen große Pläne.')]
    cards = ''.join(f'<div class="post" data-s="{4 + i * .5:g}">{art(i)}<b>{l}</b><p>{x}</p><span class="pub" data-s="{6 + i * .5:g}">{OK}{n}</span></div>' for i, ((l, x), n) in enumerate(zip(q, ('Instagram', 'Facebook', 'X'))))
    return f'<div class="scn sc1" data-n="9"><ol class="rail">{rail}</ol><div class="posts">{cards}</div><div class="sbar" data-s="8">' + t('span', 'One idea', 'Одна ідея') + '<i></i>' + t('span', 'three languages', 'три мови') + '<i></i>' + t('span', 'three networks', 'три соцмережі') + '</div></div>'


def sc_school():
    les = lambda n, s, time: (f'<div class="bub vd" data-s="{s}"><span class="pl">{PLAY}</span><span>' + t('b', f'Lesson {n}', f'Урок {n}') + f'<small>{time}</small></span></div>')
    chat = ('<div class="tgw"><div class="tgw-h"><span class="av">' + TG + '</span><span>' + t('b', 'School bot', 'Бот школи') + t('small', 'online', 'онлайн') + '</span></div><div class="tgw-b">'
            + '<div class="sys" data-s="1">' + OK + t('span', 'Payment received', 'Оплату отримано') + '</div>'
            + '<div class="bub" data-s="2">' + t('span', 'Welcome! Your first lesson is already here.', 'Вітаю! Ваш перший урок уже тут.') + '</div>'
            + les(1, 3, '14:02') + les(2, 5, '09:00') + les(3, 6, '09:00') + '</div></div>')
    days = ''.join(f'<li class="lt" data-s="{s}">' + t('small', 'Day', 'День') + f'<b>{d}</b></li>' for d, s in zip(range(1, 8), (3, 5, 6, 7, 7.4, 7.8, 8.2)))
    return (f'<div class="scn sc2" data-n="10">{chat}<div class="cal"><div class="cal-t"><b>09:00</b>' + t('span', 'a new lesson every day', 'щодня новий урок')
            + f'</div><ol>{days}<li class="lt fin" data-s="9">' + t('small', 'Finish', 'Фініш') + OK + '</li></ol></div></div>')


def sc_cart():
    row = lambda s, en, uk, pr: f'<div class="it" data-s="{s}"><i></i>' + t('span', en, uk) + f'<b>{pr}</b></div>'
    return ('<div class="scn sc3" data-n="6"><div class="cart"><div class="c-h">' + t('span', 'Your cart', 'Кошик') + '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M3 5h3l2 11h11l2-8H7"/><circle cx="10" cy="20" r="1.3"/><circle cx="17" cy="20" r="1.3"/></svg></div>'
            + row(1, 'Sneakers', 'Кросівки', '$89') + row(2, 'Backpack', 'Рюкзак', '$59') + '</div>'
            + '<div class="ntf" data-s="3.6"><span class="tg"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M21.5 4 2.8 11.3c-.9.4-.9 1.2 0 1.5l4.6 1.4 1.8 5.4c.3.7.9.8 1.4.3l2.6-2.4 4.7 3.4c.8.5 1.5.2 1.7-.8L22.8 5c.2-1-.5-1.4-1.3-1z"/></svg></span><div>'
            + t('b', 'New cart in your store', 'Новий кошик у магазині') + t('span', 'Sneakers × 1, Backpack × 1', 'Кросівки × 1, Рюкзак × 1') + '<em>$148</em></div></div></div>')


def sc_news():
    ln = ''.join(f'<li data-s="{i + 1}" style="--w:{w}%"><i></i></li>' for i, w in enumerate((92, 74, 86)))
    return (f'<div class="scn sc4" data-n="7"><div class="feed"><small>RSS</small><ul>{ln}</ul></div><div class="ai lt" data-s="3.6">AI</div><div class="tp" data-s="4.6">' + art(1) + '<div>'
            + t('b', 'The main news of the hour', 'Головна новина години') + t('span', 'Short, clear, with a picture.', 'Коротко, зрозуміло, з картинкою.') + '</div></div></div>')


def sc_ai():
    return ('<div class="scn sc5" data-n="6"><div class="tm">03:12</div><div class="bub me" data-s="1">' + t('span', 'Which plan suits a small shop?', 'Який тариф підійде малому магазину?') + '</div>'
            + '<div class="slot"><div class="bub dots" data-s="2" data-off="3.4"><i></i><i></i><i></i></div><div class="bub" data-s="3.6">' + t('small', 'AI assistant', 'AI-асистент')
            + t('span', 'Tell me how many orders you get a day, and I will suggest one.', 'Скажіть, скільки замовлень на день, і я підкажу.') + '</div></div></div>')


# ---------- cases ----------
CASES = [
 dict(id='content', name=('Content factory', 'Контент-завод'), sc=sc_content, big=True,
      pain=('“We never have time for social media.”', '«До соцмереж ніколи не доходять руки»'),
      h=('Your posts come out <span class="ser">by themselves.</span>', 'Пости виходять <span class="ser">самі.</span>'),
      p=('AI comes up with a quote and a picture, translates it into three languages, puts the text on the image and publishes finished posts. You only watch the result.',
         'AI придумує цитату й картинку, перекладає трьома мовами, накладає текст на фото й публікує готові пости. Вам лишається дивитися на результат.'),
      li=[('Social media stay alive without an SMM manager', 'Соцмережі живуть без окремого SMM-ника'), ('Three audiences in three languages from one idea', 'Одна ідея працює на три аудиторії трьома мовами'), ('Want control? Publish by hand straight from the table', 'Хочете контролю? Публікуйте вручну прямо з таблиці')],
      st=['ChatGPT', 'Make', 'Placid', 'Google Sheets', 'Buffer'], short=('Posts in three languages, published by themselves', 'Пости трьома мовами виходять самі')),
 dict(id='school', name=('School on autopilot', 'Школа на автопілоті'), sc=sc_school, big=True,
      pain=('“After every payment I send the lessons by hand.”', '«Після кожної оплати надсилаю уроки вручну»'),
      h=('The student pays. <span class="ser">The course runs itself.</span>', 'Учень оплатив. <span class="ser">Далі курс веде себе сам.</span>'),
      p=('A person fills in the form and pays on the website, then opens the Telegram bot. The bot finds the payment, sends the first lesson at once and a new one every day until the end of the course.',
         'Людина заповнює форму й платить на сайті, а потім відкриває бота в Telegram. Бот знаходить оплату, одразу надсилає перший урок, а далі по одному щодня, аж до кінця курсу.'),
      li=[('Course sales don’t stop when you sleep', 'Курс продається, навіть коли ви спите'), ('Nobody waits for access and nobody is forgotten', 'Ніхто не чекає на доступ і ніхто не забутий'), ('Ten students or a thousand: the same zero manual work', 'Десять учнів чи тисяча: ручної роботи однаково нуль')],
      st=['Stripe', 'Make', 'Google Sheets', 'Gmail', 'Telegram'], short=('Paid, and lessons arrive every day at 9:00', 'Оплатив, і уроки приходять щодня о 9:00')),
 dict(id='store', name=('Store in your pocket', 'Магазин на зв’язку'), sc=sc_cart,
      pain=('“I find out about buyers too late.”', '«Дізнаюся про покупця, коли вже пізно»'),
      h=('A buyer picks. <span class="ser">You already know.</span>', 'Покупець вибирає. <span class="ser">Ви вже знаєте.</span>'),
      p=('Someone puts products in the cart, and the whole list lands in your Telegram in one tidy message. No need to live in the admin panel.', 'Хтось кладе товари в кошик, і весь список приходить вам у Telegram одним акуратним повідомленням. Сидіти в адмінці більше не треба.'),
      st=['WooCommerce', 'Make', 'Telegram'], short=('A buyer’s cart in your Telegram at once', 'Кошик покупця одразу у вашому Telegram')),
 dict(id='channel', name=('Telegram channel on autopilot', 'Telegram-канал на автопілоті'), sc=sc_news,
      pain=('“The channel is silent: nobody has time to write.”', '«Канал мовчить, бо писати нікому»'),
      h=('A channel that lives <span class="ser">without an editor.</span>', 'Канал, що живе <span class="ser">без редактора.</span>'),
      p=('Every 30 minutes the system checks the news, AI rewrites it into a short post, draws a picture and publishes it in the channel.', 'Кожні 30 хвилин система перевіряє новини, AI переписує їх у короткий пост, малює картинку й публікує в каналі.'),
      st=['RSS', 'Make', 'ChatGPT', 'Telegram'], short=('News found, rewritten and published by AI', 'AI сам знаходить, переписує й публікує новини')),
 dict(id='assistant', name=('AI assistant in Telegram', 'AI-асистент у Telegram'), sc=sc_ai,
      pain=('“Clients write at night, and nobody answers.”', '«Клієнти пишуть уночі, а відповісти нікому»'),
      h=('An answer in seconds. <span class="ser">Even at 3 a.m.</span>', 'Відповідь за секунди. <span class="ser">Навіть о третій ночі.</span>'),
      p=('ChatGPT right inside a Telegram bot: a person writes as usual and gets a clear answer in the same chat, with no extra apps or sign-ups.', 'ChatGPT прямо в Telegram-боті: людина пише як завжди й отримує зрозумілу відповідь у тому ж чаті. Без зайвих програм і реєстрацій.'),
      st=['Telegram', 'Make', 'ChatGPT'], short=('Answers in seconds, day and night', 'Відповідає за секунди, вдень і вночі')),
]
SEEN = []

# figures under each case: only what the scenarios themselves show (30 min interval = 48 checks a day)
NUM = {
 'content': [('3', ('languages from one idea', 'мови з однієї ідеї')), ('9', ('post designs', 'варіантів дизайну постів')), ('3', ('networks at once', 'соцмережі одразу'))],
 'school': [('0', ('lessons sent by hand', 'уроків вручну')), ('24/7', ('sales and access', 'продаж і доступ')), ('09:00', ('a new lesson daily', 'щодня новий урок'))],
 'store': [('1', ('message with the whole cart', 'повідомлення з усім кошиком')), ('0', ('trips to the admin panel', 'заходів в адмінку'))],
 'channel': [('48', ('news checks a day', 'перевірок новин на добу')), ('0', ('posts written by hand', 'постів вручну'))],
 'assistant': [('24/7', ('no days off', 'без вихідних')), ('0', ('new apps for the client', 'нових програм для клієнта'))],
}


def nums(cid):
    return f'<div class="nb">' + ''.join(f'<div><b>{n}</b>' + t('span', *x) + '</div>' for n, x in NUM[cid]) + '</div>'


# real Make.com screenshots (v2/assets/auto/*.webp, client names removed): file, width, height, caption
SHOTS = {
 'content': [('content-1', 555, 550, ('Publishing: 3 languages, 9 post designs', 'Публікація: 3 мови, 9 варіантів посту')), ('content-2', 1400, 210, ('Quotes, pictures and design', 'Цитати, картинки й оформлення'))],
 'school': [('school-1', 600, 190, ('1. Payment goes to the table', '1. Оплата потрапляє в таблицю')), ('school-2', 1355, 367, ('2. The bot checks payment and opens access', '2. Бот перевіряє оплату й відкриває доступ')), ('school-3', 1365, 265, ('3. A new lesson every day', '3. Щодня новий урок'))],
 'store': [('store-1', 965, 223, ('Cart to Telegram', 'Кошик у Telegram'))],
 'channel': [('channel-1', 1395, 335, ('From a news feed to a post', 'Від стрічки новин до посту'))],
 'assistant': [('assistant-1', 960, 167, ('Question and answer', 'Запитання й відповідь')), ('assistant-2', 1075, 415, ('Text and voice go separate ways', 'Текст і голос ідуть різними шляхами'))],
}
ZOOM = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M9.5 2.5h4v4M6.5 13.5h-4v-4M13.5 2.5 9 7M2.5 13.5 7 9"/></svg>'


def shots(cid, label=True):
    b = ''.join(f'<button type="button" class="shb"><span class="shi"><img src="assets/auto/{f}.webp" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"></span>' + t('span', *cap, attrs='class="shc"') + f'<i>{ZOOM}</i></button>' for f, w, h, cap in SHOTS[cid])
    return f'<div class="sh n{len(SHOTS[cid])}">' + (t('p', 'The real scenario in Make.com', 'Справжній сценарій у Make.com', attrs='class="shl"') if label else '') + f'<div class="shg">{b}</div></div>'


LB = ('<dialog class="lb" id="lb" aria-label="Make.com" data-lenis-prevent><div class="lb-b" data-lenis-prevent><img alt=""></div><div class="lb-f"><p></p><span><button type="button" data-d="-1" aria-label="←">←</button><button type="button" data-d="1" aria-label="→">→</button><button type="button" data-x aria-label="✕">✕</button></span></div></dialog>')


def case(i, c):
    big = c.get('big'); k = f'{i + 1:02d}'
    li = '<ul>' + ''.join(f'<li>{OK}' + t('span', *x) + '</li>' for x in c['li']) + '</ul>' if big else ''
    chips = ''.join(f'<span>{x}</span>' for x in c['st'])
    txt = (f'<div class="ac-t"><div class="ac-k"><i>{k}</i>' + t('span', *c['name']) + '</div>' + t('p', *c['pain'], attrs='class="pain ser"') + t('h3', *c['h']) + t('p', *c['p'], attrs='class="d"') + nums(c['id']) + li + ('' if big else shots(c['id']))
           + f'<div class="ac-f"><div class="stk">{chips}</div>{btn(c["name"], not big)}</div></div>')
    return f'<article class="ac{" lg" if big else ""}{" rev" if big and i % 2 else ""}" id="case-{c["id"]}" data-r><div class="ac-v" aria-hidden="true">{c["sc"]()}</div>{txt}{shots(c["id"]) if big else ""}</article>'


def head(lab, h, idx, hid):
    return '<div class="grid sec-head">' + t('div', *lab, attrs='class="lbl sq"') + t('h2', *h, attrs=f'class="h2" id="{hid}" data-r') + f'<div class="lbl mute idx">({idx:02d})</div></div>'


def reliability():
    it = [(('Checks before it acts', 'Спершу перевіряє, потім діє'), ('The school bot first finds the payment in the table, and only then opens the lessons.', 'Бот школи спочатку знаходить оплату в таблиці й лише тоді відкриває уроки.'), ('School on autopilot', 'Школа на автопілоті')),
          (('Knows what to do in every case', 'Знає, що робити в кожному випадку'), ('Paid or not, with a picture or without: every situation has its own path, so nothing gets stuck.', 'Оплачено чи ні, з картинкою чи без: для кожної ситуації є свій шлях, тож нічого не зависає.'), ('School · Telegram channel', 'Школа · Telegram-канал')),
          (('Leaves a trace', 'Залишає слід'), ('Every post and every lesson sent is marked in a table. You always see what went out and when.', 'Кожен пост і кожен надісланий урок відмічається в таблиці. Ви завжди бачите, що й коли пішло.'), ('Content factory · School', 'Контент-завод · Школа')),
          (('Leaves you in charge', 'Залишає вас головним'), ('An administrator can step in and publish by hand at any moment. Automation helps, it doesn’t take over.', 'Адміністратор може будь-коли втрутитися й опублікувати вручну. Автоматизація допомагає, а не командує.'), ('Content factory', 'Контент-завод'))]
    cards = ''.join(f'<li data-r><i>{i + 1:02d}</i>' + t('b', *a) + t('p', *b) + t('em', *c) + '</li>' for i, (a, b, c) in enumerate(it))
    svc = sorted({x for c in CASES for x in c['st']})
    stats = (f'<div><b>{len(CASES)}</b>' + t('span', 'automations on this page, built by me', 'автоматизацій на цій сторінці зібрав я сам') + f'</div><div><b>{len(svc)}</b>' + t('span', 'services working together in them', 'сервісів працюють у них разом') + '</div>')
    q = ('Very happy with our collaboration — I got all the help I needed, plus great, clear explanations of how the automation works.', 'Дуже задоволена співпрацею, вся потрібна мені допомога була надана. Також чудові та чіткі пояснення про роботу автоматизації.')
    rev = ('<figure data-r><span class="stars" role="img" aria-label="5 / 5">★★★★★</span>' + t('blockquote', *q) + '<figcaption>' + t('b', 'Maryna Shvets', 'Марина Швець') + t('span', 'Eywa, AI automation setup', 'Eywa, налаштування AI-автоматизації')
           + '<a class="link" href="https://freelancehunt.com/freelancer/bilanfreelance.html#reviews" target="_blank" rel="noopener">Freelancehunt ↗</a></figcaption></figure>')
    return ('<section class="sec wrap ac-r" aria-labelledby="rl-h" style="padding-top:0">' + head(('Why it works', 'Чому це працює'), ('Set up once. <span class="ser">Then it works without you.</span>', 'Налаштував раз. <span class="ser">Далі працює без вас.</span>'), 3, 'rl-h')
            + f'<div class="grid"><ol class="rl">{cards}</ol><div class="rl-b"><div class="rl-s" data-r>{stats}</div>{rev}</div></div></section>')


CSS = open(os.path.join(HERE, 'auto_cases.css'), encoding='utf-8').read().strip()
JS = open(os.path.join(HERE, 'auto_cases.js'), encoding='utf-8').read().strip()


def put(s, name, html, before):
    s = re.sub(r'<!-- auto:%s -->.*?<!-- /auto:%s -->\n\n?' % (name, name), '', s, flags=re.S)
    assert s.count(before) == 1, before
    return s.replace(before, f'<!-- auto:{name} -->\n{html}\n<!-- /auto:{name} -->\n\n' + before)


def main():
    p = os.path.join(ROOT, 'automation.html'); s = open(p, encoding='utf-8').read()
    html = ('<style>\n' + CSS + '\n</style>\n<section class="sec wrap" id="cases" aria-labelledby="ac-h" style="padding-top:0">'
            + head(('Automation cases', 'Кейси автоматизації'), ('5 business headaches <span class="ser">I’ve already cured.</span>', '5 головних болів бізнесу, <span class="ser">які я вже зняв.</span>'), 2, 'ac-h')
            + '<div class="grid">' + t('p', 'Posting, sending lessons, watching carts, answering the same questions: people usually do all this by hand. I made a system do it. Recognise your problem? I’ll do the same for you.', 'Публікувати пости, надсилати уроки, стежити за кошиками, відповідати на ті самі питання: усе це зазвичай роблять вручну. Я зробив так, щоб це робила система. Впізнали свою проблему? Зроблю так само для вас.', attrs='class="ac-in" data-r') + '</div>'
            + '<div class="acs">' + '\n'.join(case(i, c) for i, c in enumerate(CASES)) + '</div></section>\n' + reliability() + '\n' + LB + '\n<script>\n' + JS + '\n</script>')
    s = put(s, 'cases', html, '<section class="sec wrap" aria-labelledby="vs-h"')
    n = 3                                             # the sections after the cases are numbered again
    for h in ('vs-h', 'in-h', 'st-h', 'tl-h', 'pz-h', 'fq-h'):
        n += 1; i = s.index(f'aria-labelledby="{h}"')
        s = s[:i] + re.sub(r'(<div class="lbl mute idx">\()\d\d(\)</div>)', lambda m: f'{m.group(1)}{n:02d}{m.group(2)}', s[i:], count=1) if 'idx">(' in s[i:s.index('</section>', i)] else s
    open(p, 'w', encoding='utf-8').write(s)

    p = os.path.join(ROOT, 'work.html'); s = open(p, encoding='utf-8').read()
    rows = ''.join(f'<li><a href="automation.html#case-{c["id"]}"><i>{i + 1:02d}</i>' + t('b', *c['name']) + t('span', *c['short']) + f'<em aria-hidden="true">{GO}</em></a>{shots(c["id"], False)}</li>' for i, c in enumerate(CASES))
    css = re.search(r'/\* shots \*/.*', CSS, re.S).group(0)
    s = put(s, 'list', f'<style>\n{css}\n</style>\n<section class="wrap wl" aria-labelledby="wl-h"><div class="grid">' + t('div', 'Automation', 'Автоматизація', attrs='class="lbl sq"')
            + t('h2', 'Not only websites. <span class="ser">Systems that work for you.</span>', 'Не тільки сайти. <span class="ser">Системи, що працюють за вас.</span>', attrs='class="h2" id="wl-h" data-r') + f'<ol>{rows}</ol></div></section>\n' + LB + '\n<script>\n' + JS + '\n</script>', '<!-- shared:contact -->')
    open(p, 'w', encoding='utf-8').write(s)

    f = os.path.join(HERE, 'uk_deepl.json'); d = json.load(open(f, encoding='utf-8'))
    for k, v in UK.items():
        if k in d and d[k] != v and k not in SEEN: print('changed:', k[:50], '|', d[k][:50], '→', v[:50])
    d.update(UK); json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
    print('automation cases:', len(CASES), '· texts:', len(UK))


if __name__ == '__main__': main()
