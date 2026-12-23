#!/usr/bin/env python3
"""
Bilan Design — builds v2/brief.html (client brief → brief.php → Telegram).

  python3 tools/make_brief.py     # then tools/shared.py and tools/seo_i18n.py

Questions live here once, in English + Ukrainian. Logic: v2/brief.js, styles: tools/brief.css (inlined).
Links for clients:  /uk/brief.html?type=store&for=Company     type = landing | website | store | automation
"""
import importlib.util, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', 'v2')
_s = importlib.util.spec_from_file_location('bp', os.path.join(HERE, 'build_pages.py')); bp = importlib.util.module_from_spec(_s); _s.loader.exec_module(bp)

TYPES = [
 ('landing', ('Landing page', 'Лендінг'), ('One page for one offer or ad campaign', 'Одна сторінка під одну пропозицію або рекламу')),
 ('website', ('Website', 'Сайт'), ('A company, expert or portfolio site with several pages', 'Сайт компанії, експерта чи портфоліо на кілька сторінок')),
 ('store', ('Online store', 'Інтернет-магазин'), ('Catalogue, cart, payment and delivery', 'Каталог, кошик, оплата й доставка')),
 ('automation', ('Automation or a bot', 'Автоматизація або бот'), ('Routine work is done without people', 'Рутина робиться без людей')),
]
SITE = 'landing website store'
# (id, for, kind, label, hint/placeholder, options)   kind: text | area | one | many
STEPS = [
 (('Project', 'Проєкт'), ('What are we <span class="ser">making?</span>', 'Що <span class="ser">робимо?</span>'), None, []),
 (('Business', 'Бізнес'), ('Tell me about <span class="ser">your business.</span>', 'Розкажіть <span class="ser">про бізнес.</span>'),
  ('Answer in your own words. Skip anything you don’t know yet.', 'Пишіть своїми словами. Чого не знаєте, пропускайте.'), [
  ('company', '', 'text', ('What is your company called?', 'Як називається ваша компанія?'), ('Name or brand', 'Назва або бренд'), None),
  ('about', '', 'area', ('What do you sell, and who buys it?', 'Що ви продаєте і хто це купує?'), ('For example: we repair flats in Lutsk, mostly for young families', 'Наприклад: робимо ремонти квартир у Луцьку, найчастіше для молодих сімей'), None),
  ('adv', 'website store', 'area', ('Why do clients choose you and not others?', 'Чому клієнти обирають вас, а не інших?'), ('Price, speed, warranty, experience, own production…', 'Ціна, швидкість, гарантія, досвід, власне виробництво…'), None),
  ('link', '', 'text', ('Where can I see you online?', 'Де вас можна подивитися в інтернеті?'), ('Website, Instagram, Google Maps', 'Сайт, Instagram, Google Карти'), None),
 ]),
 (('Task', 'Задача'), ('What should it <span class="ser">do for you?</span>', 'Що це <span class="ser">має вам дати?</span>'), None, [
  ('why', SITE, 'area', ('Why do you need it now? What is missing or not working?', 'Чому це потрібно саме зараз? Чого бракує або що не працює?'), ('For example: we get clients only by word of mouth, the old site is slow and brings nobody', 'Наприклад: клієнти приходять лише за порадами, старий сайт повільний і нікого не приводить'), None),
  # landing
  ('l_goal', 'landing', 'one', ('What should a visitor do?', 'Що має зробити відвідувач?'), None, [('Leave a request', 'Залишити заявку'), ('Buy right away', 'Одразу купити'), ('Sign up for an event', 'Записатися на подію'), ('Message or call', 'Написати або подзвонити')]),
  ('l_offer', 'landing', 'area', ('What are we promoting, and why should people choose you?', 'Що просуваємо і чому мають обрати саме вас?'), ('Product or service, price, main advantage', 'Товар або послуга, ціна, головна перевага'), None),
  ('l_traffic', 'landing', 'many', ('Where will visitors come from?', 'Звідки приходитимуть люди?'), None, [('Google Ads', 'Реклама в Google'), ('Instagram / Facebook ads', 'Реклама в Instagram / Facebook'), ('TikTok', 'TikTok'), ('My own audience', 'Моя аудиторія'), ('Not decided yet', 'Ще не вирішили')]),
  # website
  ('w_goal', 'website', 'many', ('What is the website for?', 'Для чого потрібен сайт?'), None, [('Get requests', 'Отримувати заявки'), ('Be found in Google', 'Щоб знаходили в Google'), ('Show our work', 'Показати роботи'), ('Look more solid', 'Виглядати солідніше'), ('Replace an old site', 'Замінити старий сайт')]),
  ('w_pages', 'website', 'many', ('Which pages do you need?', 'Які сторінки потрібні?'), None, [('Home', 'Головна'), ('Services', 'Послуги'), ('Prices', 'Ціни'), ('Portfolio', 'Портфоліо'), ('About us', 'Про нас'), ('Blog', 'Блог'), ('Contacts', 'Контакти'), ('Help me decide', 'Підкажіть самі')]),
  ('func', 'landing website', 'many', ('What should it be able to do?', 'Що сайт має вміти?'), None, [('Send requests to Telegram', 'Надсилати заявки в Telegram'), ('Online booking', 'Онлайн-запис'), ('Online payment', 'Онлайн-оплата'), ('A price calculator', 'Калькулятор ціни'), ('Chatbot', 'Чат-бот'), ('Map and directions', 'Мапа й проїзд'), ('Not sure yet', 'Ще не знаю')]),
  ('w_langs', 'website', 'many', ('Which languages?', 'Якими мовами?'), None, [('Ukrainian', 'Українська'), ('English', 'Англійська'), ('Polish', 'Польська'), ('Another one', 'Інша')]),
  # store
  ('s_count', 'store', 'one', ('How many products?', 'Скільки товарів?'), None, [('Up to 50', 'До 50'), ('50–300', '50–300'), ('300–1,000', '300–1000'), ('More than 1,000', 'Понад 1000')]),
  ('s_src', 'store', 'many', ('Where are the products now?', 'Де товари зараз?'), None, [('Excel or CSV', 'Excel або CSV'), ('On another site', 'На іншому сайті'), ('In 1C or accounting', 'У 1С чи обліковій програмі'), ('On Instagram', 'В Instagram'), ('Nowhere yet', 'Ще ніде')]),
  ('s_pay', 'store', 'many', ('How will people pay?', 'Як платитимуть клієнти?'), None, [('Card online', 'Карткою онлайн'), ('On delivery', 'Під час отримання'), ('Bank transfer', 'На рахунок'), ('In instalments', 'Частинами'), ('Help me choose', 'Допоможіть обрати')]),
  ('s_ship', 'store', 'many', ('How do you deliver?', 'Як доставляєте?'), None, [('Nova Poshta', 'Нова пошта'), ('Ukrposhta', 'Укрпошта'), ('InPost', 'InPost'), ('Own courier', 'Свій кур’єр'), ('Pickup', 'Самовивіз'), ('Another way', 'Інакше')]),
  ('s_link', 'store', 'area', ('What should the store be connected to?', 'З чим має бути пов’язаний магазин?'), ('CRM, accounting, marketplaces, orders in Telegram…', 'CRM, облік, маркетплейси, замовлення в Telegram…'), None),
  # automation
  ('a_pain', 'automation', 'many', ('What takes the most time?', 'Що забирає найбільше часу?'), None, [('Replying to clients', 'Відповіді клієнтам'), ('Processing orders', 'Обробка замовлень'), ('Bookings', 'Запис клієнтів'), ('Copying data', 'Перенесення даних'), ('Reports', 'Звіти'), ('Social media posts', 'Пости в соцмережах')]),
  ('a_flow', 'automation', 'area', ('How does it work today, step by step?', 'Як це відбувається зараз, крок за кроком?'), ('For example: a client writes on Instagram, the manager replies, then types the order into a table', 'Наприклад: клієнт пише в Instagram, менеджер відповідає, потім вписує замовлення в таблицю'), None),
  ('a_tools', 'automation', 'many', ('What do you already use?', 'Чим уже користуєтеся?'), None, [('Telegram', 'Telegram'), ('Instagram', 'Instagram'), ('WhatsApp', 'WhatsApp'), ('Viber', 'Viber'), ('Google Sheets', 'Google Таблиці'), ('CRM', 'CRM'), ('Website', 'Сайт'), ('1C', '1С')]),
  ('a_hours', 'automation', 'one', ('How many hours a week does it eat?', 'Скільки годин на тиждень це з’їдає?'), None, [('Up to 5', 'До 5'), ('5–10', '5–10'), ('10–20', '10–20'), ('More than 20', 'Понад 20')]),
  ('done', '', 'area', ('How will you know it worked?', 'За чим зрозумієте, що все вийшло?'), ('For example: 20 requests a month, or every client gets a reply within a minute', 'Наприклад: 20 заявок на місяць або кожен клієнт отримує відповідь за хвилину'), None),
 ]),
 (('Details', 'Деталі'), ('Style, materials <span class="ser">and timing.</span>', 'Стиль, матеріали <span class="ser">й терміни.</span>'), None, [
  ('look', SITE, 'many', ('What should it feel like?', 'Яким має бути настрій?'), None, [('Calm and minimal', 'Спокійний, мінімальний'), ('Bold and loud', 'Сміливий, гучний'), ('Premium', 'Преміальний'), ('Warm and friendly', 'Теплий, дружній'), ('Technical', 'Технологічний')]),
  ('refs', SITE, 'area', ('Which sites do you like, and why?', 'Які сайти вам подобаються і чим?'), ('2–3 links, competitors too', '2–3 посилання, можна й конкурентів'), None),
  ('have', SITE, 'many', ('What is ready already?', 'Що вже готове?'), None, [('Logo', 'Логотип'), ('Brand colours and fonts', 'Фірмові кольори й шрифти'), ('Texts', 'Тексти'), ('Photos or video', 'Фото або відео'), ('Price list', 'Прайс'), ('Domain', 'Домен'), ('Hosting', 'Хостинг'), ('Nothing yet', 'Поки нічого')]),
  ('when', '', 'one', ('When do you need it?', 'Коли потрібно?'), None, [('Urgently', 'Терміново'), ('Within a month', 'Протягом місяця'), ('In 1–3 months', 'За 1–3 місяці'), ('No rush', 'Не поспішаю')]),
  ('budget', '', 'one', ('What budget do you have in mind?', 'На який бюджет розраховуєте?'), None, [('Up to $500', 'До $500'), ('$500–1,000', '$500–1000'), ('$1,000–3,000', '$1000–3000'), ('$3,000+', 'Від $3000'), ('Suggest options', 'Запропонуйте варіанти')]),
 ]),
 (('Your contact', 'Контакт'), ('Where do I send <span class="ser">the price?</span>', 'Куди надіслати <span class="ser">ціну?</span>'), None, [
  ('name', '', 'text', ('Your name', 'Ваше ім’я'), ('Your name', 'Ваше ім’я'), None),
  ('contact', '', 'text', ('Telegram, phone or email', 'Telegram, телефон або email'), ('@telegram, number or email', '@telegram, номер або email'), None),
  ('how', '', 'one', ('How is it easier to talk?', 'Як зручніше спілкуватися?'), None, [('Messages', 'Листування'), ('A call', 'Дзвінок'), ('Either way', 'Без різниці')]),
  ('extra', '', 'area', ('Anything else I should know?', 'Що ще мені варто знати?'), ('Worries, wishes, past experience', 'Побоювання, побажання, попередній досвід'), None),
 ]),
]
# short "why I ask" under the questions where it helps to answer
HINT = {
 'about': ('So the site speaks to the right people.', 'Щоб сайт говорив саме з вашими клієнтами.'),
 'adv': ('This goes on the first screen.', 'Це піде на перший екран.'),
 'why': ('The most important question: it shows me the real task.', 'Найважливіше питання: з нього видно справжню задачу.'),
 'l_traffic': ('People from search and from Instagram need different first screens.', 'Людям із пошуку та з Instagram потрібні різні перші екрани.'),
 's_src': ('Then I’ll know how to move them without retyping.', 'Так я зрозумію, як перенести їх без ручної роботи.'),
 'a_flow': ('Write it as you would explain it to a new employee.', 'Опишіть так, ніби пояснюєте новому працівнику.'),
 'refs': ('Colours, layout, animation: say what exactly caught your eye.', 'Кольори, структура, анімація: що саме зачепило?'),
 'budget': ('I’ll suggest what is realistic for this money, not spend it to the last cent.', 'Так я запропоную реальний варіант, а не найдорожчий.'),
}
REQ = {'name', 'contact'}
FREE = ('Included in the price', 'Входить у ціну'), [
 ('Design for phone and computer', 'Дизайн для телефона й комп’ютера'), ('Help with structure and texts', 'Допомога зі структурою й текстами'),
 ('An admin panel to edit texts and photos yourself', 'Адмінка, де ви самі міняєте тексти й фото'), ('Speed, security and basic SEO', 'Швидкість, безпека й базове SEO'),
 ('Setting up the domain and hosting', 'Підключення домену й хостингу'), ('2 revision rounds', '2 кола правок'), ('30 days of free fixes after launch', '30 днів безкоштовних виправлень після запуску')]
PAID = ('Paid separately', 'Оплачується окремо'), [
 ('Domain and hosting: about $25–60 a year for a small site', 'Домен і хостинг: приблизно $25–60 на рік для невеликого сайту'),
 ('Subscriptions to services and AI, if the project needs them: usually $10–50 a month', 'Підписки на сервіси й AI, якщо вони потрібні: зазвичай $10–50 на місяць'),
 ('Payment system fees', 'Комісія платіжної системи'),
 ('New features that weren’t in the task. I name the price first, you decide', 'Нові функції, яких не було в задачі. Спершу називаю ціну, а вирішуєте ви')]
OK = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m3 8.5 3 3 7-7"/></svg>'
PLUS = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M8 3v10M3 8h10"/></svg>'


def build():
    p = bp.Page('brief.html'); tx = p.tx
    def button(en, uk, cls='', attrs='type="button"', icon=bp.GO):
        k = p.k(); p.uk[k] = uk
        return f'<button class="btn {cls}" {attrs}><span class="t"><span data-i="{k}">{en}</span><span data-i="{k}">{en}</span></span><span class="ic">{icon}{icon}</span></button>'
    def field(qid, fr, kind, lab, ph, opts):
        a = f' data-for="{fr}"' if fr else ''
        key = 'q.' + qid; req = ' <i aria-hidden="true">*</i>' if qid in REQ else ''
        hint = tx('small', *HINT[qid], key='h.' + qid, attrs=f'class="hn" id="h-{qid}"') if qid in HINT else ''
        desc = f' aria-describedby="h-{qid}"' if hint else ''
        if kind in ('one', 'many'):
            t = 'radio' if kind == 'one' else 'checkbox'
            o = ''.join(f'<input type="{t}" name="{qid}" id="{qid}{i}" value="{i}">' + tx('label', en, uk, key=f'o.{qid}.{i}', attrs=f'for="{qid}{i}"') for i, (en, uk) in enumerate(opts))
            many = tx('small', 'several answers are fine', 'можна кілька', key='q.many', attrs='class="mn"') if kind == 'many' else ''
            return f'<fieldset class="q" data-q="{qid}"{a}{desc}><legend>' + tx('span', *lab, key=key) + many + f'</legend>{hint}<div class="chs">{o}</div></fieldset>'
        p.uk['p.' + qid] = ph[1]
        r = ' required aria-required="true"' if qid in REQ else ''
        ac = {'name': ' autocomplete="name"', 'company': ' autocomplete="organization"'}.get(qid, '')
        at = f'id="b-{qid}" name="{qid}" data-ph="p.{qid}" placeholder="{ph[0]}"{r}{ac}{desc}'
        el = f'<textarea {at} rows="2" maxlength="2000"></textarea>' if kind == 'area' else f'<input type="text" {at} maxlength="300">'
        return f'<div class="q" data-q="{qid}"{a}><label class="ql" for="b-{qid}">' + tx('span', *lab, key=key) + req + f'</label>{hint}{el}</div>'

    acts = p.btn('#brief', 'Start the brief', 'Заповнити бриф', icon=bp.DOWN)
    main = ('<style>\n' + open(os.path.join(HERE, 'brief.css'), encoding='utf-8').read().strip() + '\n</style>\n'
            f'<section class="wrap grid pg-h" aria-labelledby="pg-t"><div class="crumbs"><a href="./">{bp.BACK}' + tx('span', 'Home', 'Головна', key='w.home') + '</a><span>/</span>' + tx('span', 'Project brief', 'Бриф') + '</div>'
            '<div class="pg-pills pills"><span class="pill"><span class="dot"></span>' + tx('span', 'About 7 minutes', 'Близько 7 хвилин') + '</span><span class="pill">' + tx('span', 'Many answers in one tap', 'Багато відповідей в один дотик') + '</span><span class="pill">' + tx('span', 'No obligation', 'Ні до чого не зобов’язує') + '</span></div>' +
            tx('h1', '<span class="l"><span class="mk">Brief</span> in 7 minutes,</span> <span class="l"><span class="ser">price</span> in 24 hours<span class="acc">.</span></span>',
               '<span class="l"><span class="mk">Бриф</span> за 7 хвилин,</span> <span class="l"><span class="ser">ціна</span> за 24 години<span class="acc">.</span></span>', attrs='class="h1" id="pg-t"') +
            '<div class="pg-r">' + tx('p', 'Answer a few simple questions about your business and the task. I’ll read them and <b>name the price and timeline within 24 hours.</b>',
                                      'Дайте відповідь на кілька простих питань про бізнес і задачу. Я все прочитаю й <b>за 24 години назву ціну та термін.</b>') + f'<div class="acts">{acts}</div></div></section>\n')
    # ---- form
    nav = ''.join(f'<li><button type="button" data-go="{i}"><i>{i + 1:02d}</i>' + tx('span', *s[0], key=f's.{i}') + '</button></li>' for i, s in enumerate(STEPS))
    panes = ''
    for i, (nm, h, note, qs) in enumerate(STEPS):
        body = ''
        if i == 0:
            body = '<div class="ty" role="radiogroup" aria-labelledby="bh0">' + ''.join(
                f'<input type="radio" name="type" id="ty-{t}" value="{t}"><label for="ty-{t}"><b data-i="ty.{t}">{n[0]}</b>' + tx('span', *d) + f'<em aria-hidden="true">{bp.GO}</em></label>' for t, n, d in TYPES) + '</div>'
            for t, n, d in TYPES: p.uk['ty.' + t] = n[1]
        body += ''.join(field(*q) for q in qs)
        panes += f'<div class="pn" data-step="{i}"{"" if i == 0 else " hidden"}>' + tx('h2', *h, attrs=f'id="bh{i}" tabindex="-1"') + (tx('p', *note, attrs='class="nt"') if note else '') + body + '</div>'
    main += ('<section class="wrap" id="brief" aria-label="Brief"><div class="grid bf-g"><form class="bf" id="bf" novalidate>'
             '<input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">'
             f'<ol class="st">{nav}</ol>{panes}'
             '<div class="bf-f"><p class="note" id="bn" role="status"></p><div class="bf-b">' + button('Back', 'Назад', 'ghost bk', 'type="button" id="bb" hidden', bp.BACK) +
             button('Next', 'Далі', '', 'type="button" id="bx"') + button('Send the brief', 'Надіслати бриф', '', 'type="submit" id="bs" hidden') + '</div>' +
             tx('p', 'By sending this, you agree to the <a class="link" href="privacy.html">privacy policy</a>.', 'Надсилаючи, ви погоджуєтеся з <a class="link" href="privacy.html">політикою конфіденційності</a>.', key='fm.pv', attrs='class="pvn" id="bp" hidden') + '</div></form>'
             '<div class="bf bf-ok" id="bk" hidden tabindex="-1"><span class="okc">' + OK + '</span>' + tx('h2', 'Got it. <span class="ser">Now it’s my turn.</span>', 'Бриф у мене. <span class="ser">Далі справа за мною.</span>') +
             tx('p', 'I’ll reply within 24 hours with the price and timeline, or with a couple of questions if something is unclear.', 'Відповім за 24 години: назву ціну й термін або поставлю кілька уточнень, якщо чогось забракне.', attrs='class="nt"') +
             '<div class="bf-b">' + button('Download my copy', 'Завантажити копію', '', 'type="button" data-copy', bp.DOWN) + p.btn('work.html', 'See my work', 'Подивитися роботи', ghost=True) + '</div></div>'
             # ---- live sheet
             '<aside class="sh" aria-label="Your brief"><div class="sh-h"><span class="lbl">' + tx('span', 'Your brief', 'Ваш бриф') + '</span><b id="sp">0%</b></div><div class="sh-b"><i id="sb"></i></div>'
             '<div class="sh-t" id="st">' + tx('span', 'New project', 'Новий проєкт', key='sh.new') + '</div><p class="sh-m" id="sm" aria-live="polite"></p><ul id="sl" data-lenis-prevent></ul>' +
             tx('p', 'Your answers will appear here. The draft stays in this browser until you send it.', 'Тут з’являться ваші відповіді. Чернетка лежить лише у вашому браузері, доки ви її не надішлете.', attrs='class="sh-n"') + '</aside></div></section>\n')
    # ---- after the brief
    main += p.steps(('What happens <span class="ser">after the brief.</span>', 'Що буде <span class="ser">після брифу.</span>'), [
        (('I read the brief', 'Читаю бриф'), ('If something is unclear, I write to you with short questions.', 'Якщо чогось бракує, напишу вам і коротко уточню.'), ('within 24 hours', 'до 24 годин')),
        (('You get the price', 'Називаю ціну'), ('The exact sum, the timeline and a list of what is included. The price stays the same unless the task changes.', 'Точна сума, термін і список того, що входить. Ціна не зміниться, якщо не зміниться сама задача.'), ('50% to start, 50% before launch', '50% на старті, 50% перед запуском')),
        (('Design and development', 'Дизайн і розробка'), ('You see the work by link at every stage and tell me what to change.', 'На кожному етапі бачите роботу за посиланням і кажете, що змінити.'), ('1–6 weeks', '1–6 тижнів')),
        (('Launch', 'Запуск'), ('I check everything, launch and show you how to use it.', 'Усе перевіряю, запускаю й показую, як користуватися.'), ('+30 days of free fixes', '+30 днів виправлень'))], 1)
    col = lambda c, d, ic: f'<div class="io {c}" data-r>' + tx('h3', *d[0]) + '<ul>' + ''.join(f'<li>{ic}' + tx('span', *x) + '</li>' for x in d[1]) + '</ul></div>'
    main += ('<section class="sec wrap tight">' + p.head(('Honest about money', 'Чесно про гроші'), 'What’s in the price <span class="ser">and what isn’t.</span>', 'Що входить у ціну, <span class="ser">а що ні.</span>', 2) +
             '<div class="grid ios">' + col('in', FREE, OK) + col('', PAID, PLUS) + '</div></section>')
    main += p.faq(('About <span class="ser">the brief.</span>', 'Про <span class="ser">сам бриф.</span>'), [
        (('What if I don’t know what to answer?', 'Що робити, якщо я не знаю, що відповісти?'), ('Skip the question. Only the project type, your name and a contact are required. We’ll work out the rest together.', 'Пропустіть питання. Обов’язкові лише тип проєкту, ім’я й контакт. З рештою розберемося разом.')),
        (('Does the brief oblige me to anything?', 'Чи зобов’язує мене бриф до чогось?'), ('No. You get a price and a timeline for free and then decide.', 'Ні. Ви безкоштовно отримуєте ціну й термін, а тоді вирішуєте.')),
        (('Can I finish it later?', 'Чи можна дописати пізніше?'), ('Yes. The draft is saved in your browser: open the page on the same device and continue.', 'Так. Чернетка зберігається у вашому браузері: відкрийте сторінку на тому самому пристрої й продовжуйте.')),
        (('Who sees my answers?', 'Хто бачить мої відповіді?'), ('Only me. The brief comes to my Telegram and email, and I use it only to prepare your offer.', 'Тільки я. Бриф приходить мені в Telegram і на пошту, і потрібен він лише для підготовки вашої пропозиції.'))])
    tg = '<a href="%s" target="_blank" rel="noopener"><span class="lbl">%s</span><b>%s</b>' + bp.GO + '</a>'
    main += ('<section class="sec wrap tight" id="contact"><div class="grid"><div class="tk" data-r>' + tx('h2', 'Easier to just write? <span class="ser">Write.</span>', 'Простіше просто написати? <span class="ser">Пишіть.</span>', attrs='class="h2"') + '<div class="tk-l">' +
             tg % ('https://t.me/bilan_valentyn', 'Telegram', '@bilan_valentyn') + tg % ('https://wa.me/380961109073', 'WhatsApp', '+38 096 110 90 73') + tg % ('mailto:bilan.webdesign@gmail.com', 'Email', 'bilan.webdesign@<wbr>gmail.com') + '</div></div></div></section>')
    # hand-written Ukrainian wins over machine translation: seed the DeepL memory with texts it doesn't have yet
    import json, re
    dp = os.path.join(HERE, 'uk_deepl.json'); mem = json.load(open(dp, encoding='utf-8')); new = 0
    for m in re.finditer(r'<(\w+)\b[^>]*?\sdata-i="([^"]+)"[^>]*>', main):
        end = re.compile(r'<(/?)' + m.group(1) + r'\b[^>]*>'); d, pos = 1, m.end()
        while d:
            e = end.search(main, pos); d += -1 if e.group(1) else 1; pos = e.end()
        en, u = main[m.end():e.start()].strip(), p.uk.get(m.group(2))
        if u and re.search('[A-Za-z]{2}', re.sub('<[^>]+>', '', en)):
            if en not in mem: mem[en] = u; new += 1
            elif mem[en] != u: print('  existing translation used:', en, '→', mem[en])
    for m in re.finditer(r'data-ph="([^"]+)" placeholder="([^"]*)"', main):
        if 'ph::' + m.group(2) not in mem: mem['ph::' + m.group(2)] = p.uk[m.group(1)]; new += 1
    json.dump(mem, open(dp, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True); print(' ', new, 'Ukrainian texts added')
    html = bp.assemble(p, main).replace('</body>', '<script src="brief.js?v=1" defer></script>\n</body>', 1)
    open(os.path.join(ROOT, 'brief.html'), 'w', encoding='utf-8').write(html)
    print('brief.html written')


if __name__ == '__main__':
    build()
