"""About page (v2/about.html). Ukrainian: DeepL + proofreading. Public, professional facts only."""
import importlib.util, os
_s = importlib.util.spec_from_file_location('bp', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_pages.py')); bp = importlib.util.module_from_spec(_s); _s.loader.exec_module(bp)
S = '<span class="ser">%s</span>'

LINKS = [('Freelancehunt', 'https://freelancehunt.com/freelancer/bilanfreelance.html', 'Reviews and completed projects', 'Відгуки й завершені проєкти'),
         ('Behance', 'https://www.behance.net/1d002c84', 'Cases and design', 'Кейси й дизайн'),
         ('GitHub', 'https://github.com/bilanfreelance', 'Code and concept websites', 'Код і концепти сайтів'),
         ('Instagram', 'https://instagram.com/bilan.valentyn', 'Videos of my work', 'Відео моїх робіт'),
         ('Telegram', 'https://t.me/bilan_valentyn', 'Write to me directly', 'Напишіть мені напряму'),
         ('Email', 'mailto:bilan.webdesign@gmail.com', 'bilan.webdesign@gmail.com', 'bilan.webdesign@gmail.com')]


def about(P, assemble):
    p = P('about.html')
    main = p.hero(('About', 'Про мене'),
        [('Available for projects', 'Приймаю проєкти'), ('Designer', 'Дизайнер'), ('Developer', 'Розробник'), ('Volyn, Ukraine', 'Волинь, Україна')],
        ('<span class="l">Valentyn <span class="mk">Bilan</span></span> <span class="l"><span class="ser">web designer &amp; developer</span></span>',
         '<span class="l">Валентин <span class="mk">Білан</span></span> <span class="l"><span class="ser">вебдизайнер і розробник</span></span>'),
        ('I make <b>websites with bold design and motion</b>, and <b>automation</b> that takes routine off your team. You talk directly to the person who designs, builds and launches your project.',
         'Я створюю <b>сайти з яскравим дизайном та анімацією</b>, а також <b>автоматизацію</b>, яка позбавляє вашу команду рутини. Ви спілкуєтеся безпосередньо з тим, хто проєктує, розробляє і запускає ваш проєкт.'),
        '', [('20+', 'projects launched', 'запущених проєктів'), ('5+', 'years making websites', 'років створюю сайти'),
             ('5.0', 'rating, 10 reviews on Freelancehunt', 'рейтинг, 10 відгуків на Freelancehunt'), ('90+', 'PageSpeed at launch, guaranteed', 'PageSpeed на момент запуску, гарантовано')],
        cta2=('#reviews', 'Read the reviews', 'Прочитати відгуки'))
    main += ('<section class="sec wrap">' + p.head(('About', 'Про мене'), 'The whole project <span class="ser">in one pair of hands.</span>', 'Весь проєкт <span class="ser">в одних руках.</span>', 1) +
             '<div class="grid me-g"><figure class="me-ph" data-r><picture><source media="(max-width:600px)" srcset="assets/valentyn-sm.webp"><img src="assets/valentyn.webp" width="760" height="900" loading="lazy" decoding="async" alt="Valentyn Bilan, web designer and developer"></picture>'
             '<figcaption><b>' + p.tx('span', 'Valentyn Bilan', 'Валентин Білан') + '</b>' + p.tx('span', 'Volyn, Ukraine', 'Волинь, Україна') + '</figcaption></figure><div class="me-t" data-r>' +
             p.tx('p', 'I do the whole project myself: structure, design in Figma, development, launch and support. You do not need to look for a designer and a developer separately.',
                  'Я сам веду весь проєкт: структура, дизайн у Figma, розробка, запуск і супровід. Вам не потрібно окремо шукати дизайнера й розробника.', attrs='class="big"') +
             p.tx('p', 'I choose the platform for your task: <b>custom code with a simple admin panel, WordPress or Shopify</b>. After launch, you change texts, photos and prices yourself.',
                  'Платформу підбираю під вашу задачу: <b>власний код із простою адмінкою, WordPress або Shopify</b>. Після запуску ви самостійно змінюєте тексти, фотографії та ціни.') +
             p.tx('p', 'The second part of my work is <b>automation</b>. I connect your website, messengers, spreadsheets and CRM so that requests do not get lost and clients get a reply even at night.',
                  'Друга частина моєї роботи — <b>автоматизація</b>. Я поєдную ваш сайт, месенджери, таблиці та CRM, щоб заявки не губилися, а клієнти отримували відповідь навіть уночі.') +
             p.tx('p', 'I also make concept websites. There I try out bold ideas, complex motion and 3D.',
                  'Ще я роблю концепти сайтів. Там я пробую сміливі ідеї, складну анімацію та 3D.') + '</div></div></section>')
    L = lambda f, en, uk: ('<a class="link" href="%s">%s</a>' % (f, en), '<a class="link" href="%s">%s</a>' % (f, uk))
    main += p.cards(('What I do', 'Чим я займаюся'), ('What you can <span class="ser">order from me.</span>', 'Що ви можете <span class="ser">замовити в мене.</span>'), [
        (L('websites.html', 'Websites and landing pages', 'Сайти й лендінги'), ('From one page for an advert to a large website with animation.', 'Від однієї сторінки для реклами до великого сайту з анімацією.')),
        (L('online-store.html', 'Online stores', 'Інтернет-магазини'), ('WooCommerce or Shopify with payment, delivery and order notifications.', 'WooCommerce або Shopify з оплатою, доставкою та сповіщеннями про замовлення.')),
        (L('chatbots.html', 'Chatbots and AI assistants', 'Чат-боти та AI-асистенти'), ('They answer clients in Telegram, Instagram and on the website 24/7.', 'Відповідають клієнтам у Telegram, Instagram і на сайті 24/7.')),
        (L('automation.html', 'Business automation', 'Автоматизація бізнесу'), ('Requests, replies and reports work without manual copying.', 'Заявки, відповіді та звіти працюють без ручного копіювання.'))], 2, c4=True)
    main += p.included(('How I work', 'Як я працюю'), ('Clear terms <span class="ser">before we start.</span>', 'Чіткі умови <span class="ser">до початку роботи.</span>'), [
        (('You know the price in advance', 'Ви знаєте ціну заздалегідь'), ('I name the exact price within 24 hours after a short conversation.', 'Називаю точну ціну протягом 24 годин після короткої розмови.')),
        (('50% prepayment', 'Передоплата 50%'), ('I start work after a prepayment of half the amount.', 'Починаю роботу після передоплати половини суми.')),
        (('Two rounds of revisions', 'Два раунди правок'), ('They are already included in the price.', 'Вони вже включені у вартість.')),
        (('We communicate directly', 'Спілкуємося напряму'), ('No managers in between. I reply within a day, usually much sooner.', 'Без посередників. Відповідаю протягом доби, зазвичай набагато швидше.')),
        (('Speed, security and SEO in every project', 'Швидкість, безпека та SEO в кожному проєкті'), ('PageSpeed 90+ at launch, SSL, spam protection and basic SEO are not extra services.', 'PageSpeed 90+ на момент запуску, SSL, захист від спаму та базове SEO — це не додаткові послуги.')),
        (('Help after launch', 'Допомога після запуску'), ('30 days of free fixes, then support from $50 a month if you need it.', '30 днів безкоштовних виправлень, а потім супровід від $50 на місяць, якщо він вам потрібен.'))], 3)
    same = lambda *x: [(t, t) for t in x]
    main += p.cards(('Tools', 'Інструменти'), ('What I <span class="ser">work with.</span>', 'З чим <span class="ser">я працюю.</span>'), [
        (('Design and motion', 'Дизайн та анімація'), ('From the first layout to smooth movement on the page.', 'Від першого макета до плавного руху на сторінці.'), same('Figma', 'GSAP', 'WebGL / 3D')),
        (('Websites and stores', 'Сайти й магазини'), ('The platform depends on your task and budget.', 'Платформа залежить від вашої задачі й бюджету.'), [('Custom code', 'Власний код')] + same('WordPress', 'WooCommerce', 'Shopify')),
        (('Automation', 'Автоматизація'), ('I connect the services you already use.', 'Поєдную сервіси, якими ви вже користуєтеся.'), same('Make, n8n', 'Telegram', 'ChatGPT', 'Google Sheets, CRM'))], 4)
    main += p.related(['sitaz', 'ronin', 'nox'], 5)
    cards, uk = bp.review_cards(bp.REVIEWS_ALL); p.uk.update(uk)
    main += ('<section class="sec wrap tight" id="reviews">' + p.head(('Client reviews', 'Відгуки клієнтів'), 'What my clients say <span class="ser">about working with me.</span>', 'Що кажуть клієнти <span class="ser">про співпрацю зі мною.</span>', 6) +
             f'<div class="grid"><div class="rv-s all">{cards}</div><div class="rv-a">' + p.btn(bp.RV_LINK, 'Verify on Freelancehunt', 'Перевірити на Freelancehunt', ghost=True, sm=True).replace('<a ', '<a target="_blank" rel="noopener" ', 1) +
             p.tx('span', 'All reviews are real: only clients who paid for the work can leave them on Freelancehunt.', 'Усі відгуки справжні: залишити їх на Freelancehunt можуть лише клієнти, які оплатили роботу.', attrs='class="mute"') + '</div></div></section>')
    main += ('<section class="sec wrap tight">' + p.head(('Where to find me', 'Де мене знайти'), 'My profiles <span class="ser">and work.</span>', 'Мої профілі <span class="ser">та роботи.</span>', 7) + '<div class="grid"><div class="me-l">' +
             ''.join(f'<a href="{u}"' + ('' if u.startswith('mailto') else ' target="_blank" rel="me noopener"') + f'><b>{n}</b>' + p.tx('span', en, ukr) + bp.GO + '</a>' for n, u, en, ukr in LINKS) + '</div></div></section>')
    return assemble(p, main + p.endcta()), {'type': 'about', 'og': 'about', 'name': ('About', 'Про мене'),
        'en': ('Valentyn Bilan — Web Designer & Developer | About', 'Valentyn Bilan, web designer and developer from Ukraine: 20+ projects, 5.0 rating, client reviews. Websites, online stores and business automation. How I work and my terms.'),
        'uk': ('Валентин Білан — вебдизайнер і розробник | Про мене', 'Валентин Білан, вебдизайнер і розробник з Волині: 20+ проєктів, рейтинг 5.0, відгуки клієнтів. Сайти, інтернет-магазини й автоматизація бізнесу. Умови роботи.')}


def build(P, assemble):
    return {'about.html': about(P, assemble)}
