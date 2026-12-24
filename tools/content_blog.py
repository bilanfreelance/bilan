# Blog: index + articles. Every text piece is (English, Ukrainian).
DATE = '2026-12-16'
DATE_H = ('16 Dec 2026', '16 грудня 2026')
GO = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>'
BACK = '<svg width="16" height="16" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M15 9H3M8 4 3 9l5 5"/></svg>'


# H1 in the site-wide style (marker + quiet serif part), same words as `title`
H1 = {
    'blog.html': ('<span class="l"><span class="mk">Blog</span> about websites,</span> <span class="l"><span class="ser">AI and</span> automation<span class="acc">.</span></span>',
        '<span class="l"><span class="mk">Блог</span> про веб-сайти,</span> <span class="l"><span class="ser">AI та</span> автоматизацію<span class="acc">.</span></span>'),
    'blog-business-automation.html': ('<span class="l"><span class="mk">Business</span> automation:</span> <span class="l sub"><span class="ser">7 processes to automate first</span></span>',
        '<span class="l"><span class="mk">Автоматизація</span> бізнесу:</span> <span class="l sub"><span class="ser">7 процесів, які варто автоматизувати в першу чергу</span></span>'),
    'blog-chatbot-vs-ai-agent.html': ('<span class="l"><span class="mk">Chatbot</span> or AI agent:</span> <span class="l sub"><span class="ser">what your business really needs</span></span>',
        '<span class="l"><span class="mk">Чат-бот</span> чи AI-агент:</span> <span class="l sub"><span class="ser">що насправді потрібно вашому бізнесу</span></span>'),
    'blog-landing-vs-website.html': ('<span class="l"><span class="mk">Landing page</span> or multi-page website:</span> <span class="l sub"><span class="ser">what to choose</span></span>',
        '<span class="l"><span class="mk">Лендінг</span> чи багато&shy;сторінковий веб-сайт:</span> <span class="l sub"><span class="ser">що вибрати</span></span>'),
    'blog-website-cost.html': ('<span class="l"><span class="mk">How much</span> does a website cost in 2027:</span> <span class="l sub"><span class="ser">landing page, online store, business site</span></span>',
        '<span class="l"><span class="mk">Скільки</span> коштує веб-сайт у 2027 році:</span> <span class="l sub"><span class="ser">лендінг, інтернет-магазин, бізнес-сайт</span></span>'),
    'blog-telegram-bot-cost.html': ('<span class="l"><span class="mk">How much</span> does a Telegram bot cost:</span> <span class="l sub"><span class="ser">prices, monthly fees and ways to save</span></span>',
        '<span class="l"><span class="mk">Скільки</span> коштує Telegram-бот:</span> <span class="l sub"><span class="ser">ціни, щомісячні витрати і як заощадити</span></span>'),
    'blog-online-store-cost.html': ('<span class="l"><span class="mk">How much</span> does an online store cost:</span> <span class="l sub"><span class="ser">development, launch and monthly costs</span></span>',
        '<span class="l"><span class="mk">Скільки</span> коштує інтернет-магазин:</span> <span class="l sub"><span class="ser">розробка, запуск і щомісячні витрати</span></span>'),
    'blog-shopify-vs-woocommerce.html': ('<span class="l"><span class="mk">Shopify</span> or WooCommerce:</span> <span class="l sub"><span class="ser">what to choose for your store</span></span>',
        '<span class="l"><span class="mk">Shopify</span> чи WooCommerce:</span> <span class="l sub"><span class="ser">що обрати для магазину</span></span>'),
    'blog-automation-cost.html': ('<span class="l"><span class="mk">How much</span> does business automation cost</span> <span class="l sub"><span class="ser">and when does it pay off</span></span>',
        '<span class="l"><span class="mk">Скільки</span> коштує автоматизація бізнесу</span> <span class="l sub"><span class="ser">і коли вона окупиться</span></span>'),
    'blog-lead-automation.html': ('<span class="l">How to automate <span class="mk">leads</span></span> <span class="l sub"><span class="ser">from your website, Instagram and Telegram</span></span>',
        '<span class="l">Як автоматизувати <span class="mk">заявки</span></span> <span class="l sub"><span class="ser">з сайту, Instagram і Telegram</span></span>'),
    'blog-website-no-leads.html': ('<span class="l"><span class="mk">Why your website</span> does not bring in leads:</span> <span class="l sub"><span class="ser">7 things to check</span></span>',
        '<span class="l"><span class="mk">Чому сайт</span> не приносить заявок:</span> <span class="l sub"><span class="ser">7 речей, які варто перевірити</span></span>'),
}

def ul(*items):
    return ('<ul>' + ''.join('<li>%s</li>' % a for a, _ in items) + '</ul>', '<ul>' + ''.join('<li>%s</li>' % b for _, b in items) + '</ul>')


def table(head, rows):
    # first column = row headers (th scope=row), so every data cell has a header (a11y: td-has-header)
    def t(i):
        hd = ''.join(('<td></td>' if not h[i] else '<th scope="col">%s</th>' % h[i]) for h in head)
        cell = lambda c: c[i] if isinstance(c, tuple) else c
        body = ''.join('<tr>' + ''.join(('<th scope="row">%s</th>' if j == 0 else '<td>%s</td>') % cell(c) for j, c in enumerate(r)) + '</tr>' for r in rows)
        return '<table><thead><tr>' + hd + '</tr></thead><tbody>' + body + '</tbody></table>'
    return (t(0), t(1))


# ---------------------------------------------------------------- articles
ARTICLES = []

ARTICLES.append(dict(
    f='blog-website-cost.html', tag=('Prices', 'Ціни'), read=7,
    title=('How much does a website cost in 2027: landing page, online store, business site', 'Скільки коштує сайт у 2027 році: лендінг, інтернет-магазин, сайт для бізнесу'),
    seo=('How Much Does a Website Cost in 2027? Real Prices | Bilan Design', 'Скільки коштує сайт у 2027: реальні ціни на лендінг і магазин | Bilan Design'),
    desc=('Real prices for a landing page, business website and online store in 2027, what affects the cost and what you pay after launch. A freelancer\'s honest breakdown.',
          'Реальні ціни на лендінг, сайт для бізнесу й інтернет-магазин у 2027 році: від чого залежить вартість і що ви платите після запуску. Чесний розбір від розробника.'),
    lead=('Prices on the market range from "a site for $100" to tens of thousands. Here is what really sits behind the number — and how much you should plan for each type of site.',
          'Ціни на ринку — від «сайту за $100» до десятків тисяч. Розбираю, що насправді стоїть за цифрою, і скільки варто закладати на кожен тип сайту.'),
    body=[
        ('tldr', ('A landing page costs from $400, a business website from $950, a creative multi-page site from $1,750, an online store from $1,100. After launch, plan $25–60 a year for a domain and hosting, plus optional support.',
                  'Лендінг — від $400, сайт для бізнесу — від $950, креативний багатосторінковий сайт — від $1 750, інтернет-магазин — від $1 100. Після запуску закладіть $25–60 на рік за домен і хостинг та, за бажанням, супровід.')),
        ('h2', 'prices', ('Prices by type of site', 'Ціни за типом сайту')),
        ('p', ('These are my own starting prices for turnkey work — design, development, launch and basic SEO included. The final number depends on the scope, but they give a realistic picture.',
               'Це мої стартові ціни на роботу під ключ — з дизайном, розробкою, запуском і базовим SEO. Фінальна сума залежить від обсягу, але картина реалістична.')),
        ('raw', table([('Type', 'Тип'), ('Price', 'Ціна'), ('Timeline', 'Термін')], [
            (('Landing page', 'Лендінг'), ('from $400', 'від $400'), ('1–2 weeks', '1–2 тижні')),
            (('Premium landing page with motion', 'Преміум-лендінг з анімацією'), ('from $700', 'від $700'), ('2–3 weeks', '2–3 тижні')),
            (('Business website (up to 7 pages)', 'Сайт для бізнесу (до 7 сторінок)'), ('from $950', 'від $950'), ('3–4 weeks', '3–4 тижні')),
            (('Online store', 'Інтернет-магазин'), ('from $1,100', 'від $1 100'), ('3–6 weeks', '3–6 тижнів')),
            (('Creative multi-page website', 'Креативний багатосторінковий сайт'), ('from $1,750', 'від $1 750'), ('4–6 weeks', '4–6 тижнів')),
            (('Brand store with custom design', 'Брендовий магазин з унікальним дизайном'), ('from $1,900', 'від $1 900'), ('5–8 weeks', '5–8 тижнів'))])),
        ('h2', 'factors', ('What affects the price', 'Від чого залежить ціна')),
        ('raw', ul(('<strong>Design.</strong> A template is cheaper; a unique design in Figma costs more but makes you stand out.', '<strong>Дизайн.</strong> Шаблон дешевший; унікальний дизайн у Figma дорожчий, зате вирізняє вас серед конкурентів.'),
                   ('<strong>Number of pages and templates.</strong> Ten pages built on two templates cost less than five unique ones.', '<strong>Кількість сторінок і шаблонів.</strong> Десять сторінок на двох шаблонах коштують менше, ніж пʼять унікальних.'),
                   ('<strong>Animation.</strong> Simple fades are almost free; scroll storytelling with GSAP takes days of work.', '<strong>Анімація.</strong> Прості появи майже нічого не коштують; сторітелінг на скролі з GSAP — це дні роботи.'),
                   ('<strong>Integrations.</strong> Payments, delivery, CRM, Telegram notifications, 1C import.', '<strong>Інтеграції.</strong> Оплата, доставка, CRM, сповіщення в Telegram, імпорт з 1С.'),
                   ('<strong>Content.</strong> Ready texts and photos speed things up; writing and shooting from scratch adds time.', '<strong>Контент.</strong> Готові тексти й фото прискорюють роботу; написання й зйомка з нуля додають часу.'),
                   ('<strong>Languages.</strong> Each extra language version is extra layout and SEO work.', '<strong>Мови.</strong> Кожна додаткова мовна версія — це додаткова верстка й SEO.'))),
        ('h2', 'after', ('What you pay after launch', 'Що ви платите після запуску')),
        ('p', ('The site itself is a one-time cost, but a few things are paid regularly. Plan them in advance so there are no surprises.', 'Сам сайт — разова витрата, але деякі речі оплачуються регулярно. Закладіть їх заздалегідь, щоб не було сюрпризів.')),
        ('raw', ul(('<strong>Domain:</strong> usually $10–20 a year for .com or .com.ua.', '<strong>Домен:</strong> зазвичай $10–20 на рік за .com чи .com.ua.'),
                   ('<strong>Hosting:</strong> $15–40 a year for a landing page or business site; stores need more.', '<strong>Хостинг:</strong> $15–40 на рік для лендінгу чи сайту-візитки; магазинам потрібно більше.'),
                   ('<strong>Platform:</strong> Shopify has a monthly plan; WooCommerce and custom sites do not.', '<strong>Платформа:</strong> у Shopify щомісячний тариф; WooCommerce і власний код — без нього.'),
                   ('<strong>Support:</strong> from $50 a month for updates, backups and small edits — optional.', '<strong>Супровід:</strong> від $50 на місяць за оновлення, бекапи й дрібні правки — за бажанням.'))),
        ('h2', 'cheap', ('Why a "$100 website" ends up expensive', 'Чому «сайт за $100» обходиться дорого')),
        ('p', ('A cheap template site is usually slow, looks like hundreds of others and is hard to change. Slow pages lose visitors and make ads more expensive; a generic look does not build trust. In a year, such a site is often rebuilt from scratch — so you pay twice.',
               'Дешевий шаблонний сайт зазвичай повільний, схожий на сотні інших і складний у змінах. Повільні сторінки втрачають відвідувачів і здорожчують рекламу, а типовий вигляд не викликає довіри. Через рік такий сайт часто переробляють з нуля — тобто ви платите двічі.')),
        ('h2', 'save', ('How to save without losing quality', 'Як заощадити без втрати якості')),
        ('raw', ul(('Start with a landing page for your main offer and grow it into a full site later.', 'Почніть з лендінгу під головну пропозицію і пізніше розширте його до повноцінного сайту.'),
                   ('Prepare texts, photos and prices before the project starts.', 'Підготуйте тексти, фото й ціни ще до старту проєкту.'),
                   ('Reuse page templates: one strong template for all services instead of a unique page for each.', 'Використовуйте шаблони сторінок: один сильний шаблон для всіх послуг замість унікальної сторінки під кожну.'),
                   ('Automate routine from day one — order notifications and lead forms pay back fast.', 'Автоматизуйте рутину з першого дня — сповіщення про замовлення й форми заявок окупаються швидко.'))),
        ('cta', ('Want an exact price for your project? I reply within 24 hours.', 'Хочете точну ціну саме для вашого проєкту? Відповім протягом 24 годин.'), './#contact'),
    ],
    faq=[(("How much does a simple website cost?", "Скільки коштує простий сайт?"), ("A landing page starts at $400, a business website with up to 7 pages at $950.", "Лендінг — від $400, сайт для бізнесу до 7 сторінок — від $950.")),
         (("How much does an online store cost?", "Скільки коштує інтернет-магазин?"), ("A complete store on WooCommerce or Shopify starts at $1,100; a brand store with custom design starts at $1,900.", "Повноцінний магазин на WooCommerce чи Shopify — від $1 100; брендовий магазин з унікальним дизайном — від $1 900.")),
         (("What do I pay every year?", "Що потрібно платити щороку?"), ("A domain (about $10–20) and hosting (about $15–40 for a small site). Support is optional.", "Домен (приблизно $10–20) і хостинг (приблизно $15–40 для невеликого сайту). Супровід — за бажанням."))],
    rel=('websites.html', 'Website development', 'Створення сайтів')))

ARTICLES.append(dict(
    f='blog-business-automation.html', tag=('Automation', 'Автоматизація'), read=6,
    title=('Business automation: 7 processes to automate first', 'Автоматизація бізнесу: 7 процесів, які варто автоматизувати першими'),
    seo=('Business Automation: 7 Processes to Automate First | Bilan Design', 'Автоматизація бізнесу: що автоматизувати першим — 7 процесів | Bilan Design'),
    desc=('Which business processes to automate first: lead handling, order notifications, replies to clients, reports and more. Practical examples for small business.',
          'Які бізнес-процеси автоматизувати першими: заявки, сповіщення про замовлення, відповіді клієнтам, звіти та інше. Практичні приклади для малого бізнесу.'),
    lead=('Automation is not about robots replacing people. It is about removing the copy-paste work that eats hours every week — and the mistakes that come with it.',
          'Автоматизація — це не про роботів замість людей. Це про те, щоб прибрати копіювання й ручну рутину, яка щотижня зʼїдає години, — і помилки, що з нею приходять.'),
    body=[
        ('tldr', ('Start with what repeats every day and costs you money when it is late: incoming leads, order notifications, replies to typical questions, invoices and reports. These usually pay back in the first months.',
                  'Почніть з того, що повторюється щодня і коштує грошей, коли запізнюється: вхідні заявки, сповіщення про замовлення, відповіді на типові питання, рахунки й звіти. Зазвичай це окупається в перші місяці.')),
        ('h2', 'how', ('How to choose what to automate', 'Як обрати, що автоматизувати')),
        ('p', ('Take a week and write down every task that is repeated, follows the same rules and does not need creative decisions. Then mark which ones lose clients or money when they are done late. That is your list.',
               'Протягом тижня записуйте кожну задачу, яка повторюється, виконується за однаковими правилами й не потребує творчих рішень. Потім позначте, які з них втрачають клієнтів чи гроші, коли зроблені із запізненням. Це і є ваш список.')),
        ('h2', 'list', ('7 processes worth automating first', '7 процесів, які варто автоматизувати першими')),
        ('h3', ('1. Lead handling', '1. Обробка заявок')),
        ('p', ('A lead from the site, Instagram or ads lands in Telegram and CRM instantly, the client gets a confirmation, and the manager gets a reminder if nobody replied in 15 minutes.', 'Заявка з сайту, Instagram чи реклами миттєво потрапляє в Telegram і CRM, клієнт отримує підтвердження, а менеджер — нагадування, якщо ніхто не відповів за 15 хвилин.')),
        ('h3', ('2. Order notifications and statuses', '2. Сповіщення й статуси замовлень')),
        ('p', ('New order → message to the team, tracking number → message to the client, delivered → a request for a review. No manual typing.', 'Нове замовлення → повідомлення команді, ТТН → повідомлення клієнту, доставлено → прохання залишити відгук. Без ручного набору.')),
        ('h3', ('3. Replies to typical questions', '3. Відповіді на типові питання')),
        ('p', ('Price, availability, delivery and working hours make up a large share of messages. An AI chatbot trained on your data answers them in seconds, 24/7.', 'Ціна, наявність, доставка й графік роботи — значна частина всіх повідомлень. AI чат-бот, навчений на ваших даних, відповідає на них за секунди, 24/7.')),
        ('h3', ('4. Bookings and reminders', '4. Запис і нагадування')),
        ('p', ('Clients pick a free slot themselves, the calendar updates, and a reminder goes out the day before — fewer no-shows.', 'Клієнти самі обирають вільний час, календар оновлюється, а за день до візиту надходить нагадування — менше неявок.')),
        ('h3', ('5. Invoices and documents', '5. Рахунки й документи')),
        ('p', ('Invoices, contracts and acts are generated from a template with client data and sent automatically.', 'Рахунки, договори й акти формуються з шаблону з даними клієнта й надсилаються автоматично.')),
        ('h3', ('6. Stock and prices', '6. Залишки й ціни')),
        ('p', ('Stock and prices sync between the supplier, warehouse and store — no more selling what is out of stock.', 'Залишки й ціни синхронізуються між постачальником, складом і магазином — більше ніяких продажів того, чого немає.')),
        ('h3', ('7. Reports', '7. Звіти')),
        ('p', ('Sales, leads and ad spend gathered into one daily or weekly report in Telegram or Google Sheets.', 'Продажі, заявки й витрати на рекламу збираються в один щоденний чи щотижневий звіт у Telegram або Google Sheets.')),
        ('h2', 'tools', ('Which tools are used', 'Які інструменти використовуються')),
        ('p', ('Most of these flows are built with n8n or Make.com, connected to the services you already use: Telegram, Google Sheets, CRM, payment and delivery services. Where text needs to be understood or written, an AI model is added to the flow. You do not need to learn these tools — you just get the result.',
               'Більшість таких процесів будуються на n8n або Make.com і підключаються до сервісів, якими ви вже користуєтесь: Telegram, Google Sheets, CRM, сервіси оплати й доставки. Там, де потрібно зрозуміти чи написати текст, у процес додається AI-модель. Вивчати ці інструменти вам не потрібно — ви просто отримуєте результат.')),
        ('h2', 'start', ('Where to start', 'З чого почати')),
        ('raw', ul(('Pick one process that hurts the most right now.', 'Оберіть один процес, який болить найбільше просто зараз.'),
                   ('Automate it and measure the time saved for a month.', 'Автоматизуйте його й місяць міряйте зекономлений час.'),
                   ('Move to the next one — automation grows step by step.', 'Переходьте до наступного — автоматизація росте крок за кроком.'))),
        ('cta', ('Not sure what to automate first? I\'ll suggest 2–3 quick wins for your business for free.', 'Не знаєте, що автоматизувати першим? Безкоштовно підкажу 2–3 швидкі рішення для вашого бізнесу.'), 'automation.html'),
    ],
    faq=[(("What is business automation?", "Що таке автоматизація бізнесу?"), ("Setting up services to do repeated tasks automatically: pass leads, send notifications, reply to typical questions, create documents and reports.", "Налаштування сервісів, які автоматично виконують повторювані задачі: передають заявки, надсилають сповіщення, відповідають на типові питання, формують документи й звіти.")),
         (("How much does automation cost?", "Скільки коштує автоматизація?"), ("A single flow starts at $200; a set of flows with an AI assistant starts at $400.", "Один процес — від $200; набір процесів з AI-асистентом — від $400.")),
         (("Do I need to change my CRM or services?", "Чи потрібно міняти CRM чи сервіси?"), ("Usually not — automation connects the tools you already use.", "Зазвичай ні — автоматизація зʼєднує інструменти, якими ви вже користуєтесь."))],
    rel=('automation.html', 'AI automation', 'AI-автоматизація')))

ARTICLES.append(dict(
    f='blog-chatbot-vs-ai-agent.html', tag=('AI', 'AI'), read=5,
    title=('Chatbot or AI agent: what your business really needs', 'Чат-бот чи AI-агент: що насправді потрібно вашому бізнесу'),
    seo=('Chatbot vs AI Agent: What Your Business Needs | Bilan Design', 'Чат-бот чи AI-агент: у чому різниця і що обрати бізнесу | Bilan Design'),
    desc=('The difference between a chatbot and an AI agent in plain words: what each can do, when it is enough, how much it costs and how to choose for your business.',
          'Різниця між чат-ботом і AI-агентом простими словами: що вміє кожен, коли його достатньо, скільки коштує і як обрати для свого бізнесу.'),
    lead=('Both talk to clients. But one only answers, and the other can act — check stock, create an order, book a call. Here is how to tell which one you need.',
          'Обидва спілкуються з клієнтами. Але один лише відповідає, а інший може діяти — перевірити наявність, створити замовлення, записати на дзвінок. Розбираємось, що потрібно саме вам.'),
    body=[
        ('tldr', ('A chatbot answers questions from your knowledge base. An AI agent also performs actions in your systems. If most messages are typical questions — start with a chatbot; if managers spend time on routine actions — you need an agent.',
                  'Чат-бот відповідає на питання з вашої бази знань. AI-агент ще й виконує дії у ваших системах. Якщо більшість повідомлень — типові питання, почніть з чат-бота; якщо менеджери витрачають час на рутинні дії — вам потрібен агент.')),
        ('h2', 'bot', ('What a chatbot is', 'Що таке чат-бот')),
        ('p', ('A modern chatbot understands free text and replies from your prices, catalogue and FAQ. It works in Telegram, Instagram, WhatsApp, Viber or on your website and passes complex cases to a person.',
               'Сучасний чат-бот розуміє вільний текст і відповідає на основі ваших цін, каталогу й FAQ. Він працює в Telegram, Instagram, WhatsApp, Viber чи на сайті й передає складні запити людині.')),
        ('h2', 'agent', ('What an AI agent is', 'Що таке AI-агент')),
        ('p', ('An AI agent is a chatbot with "hands". It is connected to your tools and can take steps on its own: check stock in the store, create an order in CRM, book a slot in the calendar, send an invoice. Important actions can be set to require a person\'s approval.',
               'AI-агент — це чат-бот з «руками». Він підключений до ваших сервісів і може сам виконувати кроки: перевірити наявність у магазині, створити замовлення в CRM, записати в календар, надіслати рахунок. Для важливих дій можна налаштувати підтвердження людиною.')),
        ('h2', 'diff', ('The difference in one table', 'Різниця в одній таблиці')),
        ('raw', table([('', ''), ('Chatbot', 'Чат-бот'), ('AI agent', 'AI-агент')], [
            (('Answers questions', 'Відповідає на питання'), '✓', '✓'),
            (('Collects leads', 'Збирає заявки'), '✓', '✓'),
            (('Checks stock and orders live', 'Перевіряє наявність і замовлення наживо'), '—', '✓'),
            (('Creates orders, bookings, invoices', 'Створює замовлення, записи, рахунки'), '—', '✓'),
            (('Launch time', 'Термін запуску'), ('a few days', 'кілька днів'), ('1–2 weeks', '1–2 тижні')),
            (('Starting price', 'Стартова ціна'), ('$280', '$280'), ('$700', '$700'))])),
        ('h2', 'when-bot', ('When a chatbot is enough', 'Коли достатньо чат-бота')),
        ('raw', ul(('Most messages are about price, delivery, hours and availability.', 'Більшість повідомлень — про ціну, доставку, графік і наявність.'),
                   ('You want to reply instantly at night and on weekends.', 'Ви хочете відповідати миттєво вночі й на вихідних.'),
                   ('Orders are still processed by a manager — the bot just brings ready leads.', 'Замовлення все ще оформлює менеджер — бот лише приводить готові заявки.'))),
        ('h2', 'when-agent', ('When you need an AI agent', 'Коли потрібен AI-агент')),
        ('raw', ul(('Managers spend hours on the same actions: checking, booking, copying data.', 'Менеджери витрачають години на однакові дії: перевірити, записати, перенести дані.'),
                   ('You have many requests and want the full cycle — from question to order — without a person.', 'Запитів багато, і ви хочете повний цикл — від питання до замовлення — без участі людини.'),
                   ('Your systems have APIs or integrations: CRM, store, calendar, accounting.', 'Ваші системи мають API чи інтеграції: CRM, магазин, календар, облік.'))),
        ('h2', 'safe', ('Is it safe?', 'Чи це безпечно?')),
        ('p', ('A well-built bot answers only from your data and says honestly when it does not know. Prices, discounts and refunds follow fixed rules, and sensitive actions go to a person for approval.',
               'Правильно налаштований бот відповідає лише з ваших даних і чесно каже, коли не знає. Ціни, знижки й повернення — за чіткими правилами, а чутливі дії йдуть на підтвердження людині.')),
        ('cta', ('Tell me how clients write to you — I\'ll suggest a bot or an agent and estimate the price.', 'Розкажіть, як вам пишуть клієнти, — підкажу, бот чи агент, і оціню вартість.'), 'chatbots.html'),
    ],
    faq=[(("What is the difference between a chatbot and an AI agent?", "У чому різниця між чат-ботом і AI-агентом?"), ("A chatbot answers questions; an AI agent also performs actions in your systems — orders, bookings, CRM updates.", "Чат-бот відповідає на питання; AI-агент ще й виконує дії у ваших системах — замовлення, записи, оновлення CRM.")),
         (("How much does a chatbot cost?", "Скільки коштує чат-бот?"), ("From $280 for a FAQ bot and from $550 for an AI sales bot in several channels. AI model fees are usually $10–40 a month for a small business.", "Від $280 за FAQ-бота і від $550 за AI-бота продажів у кількох каналах. Оплата AI-моделі для малого бізнесу зазвичай $10–40 на місяць.")),
         (("Can I start with a chatbot and upgrade later?", "Чи можна почати з чат-бота, а потім розширити?"), ("Yes — the knowledge base and channels stay, and actions are added step by step.", "Так — база знань і канали залишаються, а дії додаються поступово."))],
    rel=('chatbots.html', 'Chatbots for business', 'Чат-боти для бізнесу')))

ARTICLES.append(dict(
    f='blog-landing-vs-website.html', tag=('Websites', 'Сайти'), read=5,
    title=('Landing page or multi-page website: what to choose', 'Лендінг чи багатосторінковий сайт: що обрати'),
    seo=('Landing Page vs Website: What to Choose for Business | Bilan Design', 'Лендінг чи сайт: що обрати для бізнесу — порівняння | Bilan Design'),
    desc=('Landing page or full website? Compare goals, SEO, ads, price and timeline — and find out which one fits your business right now.',
          'Лендінг чи повноцінний сайт? Порівнюємо цілі, SEO, рекламу, ціну й терміни — і визначаємо, що підходить вашому бізнесу саме зараз.'),
    lead=('One page with one goal, or a full site with many pages? The answer depends on where your clients come from and what you sell.',
          'Одна сторінка з однією ціллю чи повноцінний сайт з багатьма сторінками? Відповідь залежить від того, звідки приходять клієнти і що ви продаєте.'),
    body=[
        ('tldr', ('Choose a landing page for one offer and paid ads. Choose a multi-page website if you have several services, want traffic from Google and need to build long-term trust.',
                  'Обирайте лендінг для однієї пропозиції й платної реклами. Обирайте багатосторінковий сайт, якщо у вас кілька послуг, ви хочете трафік з Google і будуєте довіру надовго.')),
        ('h2', 'landing', ('What a landing page is good for', 'Для чого підходить лендінг')),
        ('p', ('A landing page leads the visitor along one path — from the offer to the button. It launches fast, is easy to test and works best with ads in Google, Instagram and Facebook.',
               'Лендінг веде відвідувача одним шляхом — від пропозиції до кнопки. Він швидко запускається, його легко тестувати, і він найкраще працює з рекламою в Google, Instagram і Facebook.')),
        ('h2', 'site', ('What a multi-page website is good for', 'Для чого підходить багатосторінковий сайт')),
        ('p', ('A website gives each service, product or city its own page. That is what search engines and AI assistants need to recommend you: more relevant pages mean more queries you can appear for. It also builds trust with cases, prices and articles.',
               'Сайт дає окрему сторінку кожній послузі, товару чи місту. Саме це потрібно пошуковикам і AI-асистентам, щоб рекомендувати вас: більше релевантних сторінок — більше запитів, за якими вас можуть знайти. Також сайт будує довіру завдяки кейсам, цінам і статтям.')),
        ('h2', 'compare', ('Side-by-side comparison', 'Порівняння')),
        ('raw', table([('', ''), ('Landing page', 'Лендінг'), ('Website', 'Сайт')], [
            (('Goal', 'Ціль'), ('one offer', 'одна пропозиція'), ('several services', 'кілька послуг')),
            (('Traffic', 'Трафік'), ('ads', 'реклама'), ('ads + Google + AI search', 'реклама + Google + AI-пошук')),
            (('SEO potential', 'SEO-потенціал'), ('low', 'низький'), ('high', 'високий')),
            (('Launch', 'Запуск'), ('1–2 weeks', '1–2 тижні'), ('3–6 weeks', '3–6 тижнів')),
            (('Starting price', 'Стартова ціна'), ('$400', '$400'), ('$950', '$950'))])),
        ('h2', 'choose', ('How to choose in 3 questions', 'Як обрати за 3 питання')),
        ('raw', ul(('<strong>How many offers do you sell?</strong> One — landing page. Several — website.', '<strong>Скільки пропозицій ви продаєте?</strong> Одну — лендінг. Кілька — сайт.'),
                   ('<strong>Where will clients come from?</strong> Only ads — landing page. Search too — website.', '<strong>Звідки прийдуть клієнти?</strong> Лише з реклами — лендінг. Ще й з пошуку — сайт.'),
                   ('<strong>How soon do you need results?</strong> Next week — landing page. Steady growth — website.', '<strong>Як швидко потрібен результат?</strong> Наступного тижня — лендінг. Стабільний ріст — сайт.'))),
        ('h2', 'both', ('Can you have both?', 'Чи можна мати і те, й інше?')),
        ('p', ('Yes, and it often works best: a website for search and trust, plus separate landing pages for each ad campaign. You can also start with a landing page and grow it into a full site later — the design and texts are reused.',
               'Так, і часто це працює найкраще: сайт — для пошуку й довіри, плюс окремі лендінги під кожну рекламну кампанію. Також можна почати з лендінгу й пізніше розширити його до сайту — дизайн і тексти використовуються повторно.')),
        ('cta', ('Not sure which format fits you? Describe your business — I\'ll recommend one in 24 hours.', 'Не впевнені, який формат вам підходить? Опишіть бізнес — порекомендую протягом 24 годин.'), 'landing-page.html'),
    ],
    faq=[(("Is a landing page good for SEO?", "Чи підходить лендінг для SEO?"), ("Only for one narrow query. For steady search traffic you need separate pages for each service and articles.", "Лише під один вузький запит. Для стабільного пошукового трафіку потрібні окремі сторінки під кожну послугу й статті.")),
         (("What is cheaper, a landing page or a website?", "Що дешевше — лендінг чи сайт?"), ("A landing page: from $400 versus from $950 for a business website.", "Лендінг: від $400 проти від $950 за сайт для бізнесу.")),
         (("Can a landing page be turned into a website later?", "Чи можна згодом перетворити лендінг на сайт?"), ("Yes — the design system and texts are reused, so you do not pay for the same work twice.", "Так — дизайн-система й тексти використовуються повторно, тож ви не платите двічі за ту саму роботу."))],
    rel=('landing-page.html', 'Landing pages', 'Лендінги')))


# ---------------------------------------------------------------- money articles (Dec 2026)
def a_(href, text):
    return '<a href="%s">%s</a>' % (href, text)


ARTICLES.append(dict(
    f='blog-telegram-bot-cost.html', tag=('Prices', 'Ціни'), read=5, date='2026-12-24', date_h=('24 Dec 2026', '24 грудня 2026'),
    next=['blog-chatbot-vs-ai-agent.html', 'blog-automation-cost.html'],
    title=('How much does a Telegram bot cost: prices, monthly fees and ways to save', 'Скільки коштує Telegram-бот: ціни, щомісячні витрати і як заощадити'),
    seo=('How Much Does a Telegram Bot Cost in 2027? | Bilan Design', 'Скільки коштує Telegram-бот у 2027: ціни на розробку | Bilan Design'),
    desc=('Telegram bot prices for business: a simple bot, a bot with payment and booking, a bot with AI. What affects the cost, what you pay monthly and how to save.',
          'Ціна Telegram-бота для бізнесу: простий бот, бот з оплатою і записом, бот з AI. Від чого залежить вартість, що платити щомісяця і як заощадити.'),
    lead=('One developer asks for $100, another for $2,000, and both say "a Telegram bot". Here is what the price is made of, so you can compare offers and not pay for extras.',
          'Один виконавець просить $100, інший $2 000, і обидва кажуть «Telegram-бот». Розбираю, з чого складається ціна, щоб ви могли порівняти пропозиції й не платити за зайве.'),
    body=[
        ('tldr', ('A simple bot costs from $280, a bot with payment or booking from $550, a bot with an AI agent from $700. Launch takes 1–2 weeks. After that you pay only for the services the bot runs on.',
                  'Простий бот коштує від $280, бот з оплатою чи записом від $550, бот з AI-агентом від $700. Запуск займає 1–2 тижні. Далі ви платите лише за сервіси, на яких бот працює.')),
        ('h2', 'prices', ('Prices by type of bot', 'Ціни за типом бота')),
        ('p', ('These are my starting prices for ' + a_('telegram-bot.html', 'turnkey Telegram bot development') + ': script, building, connecting services, testing and instructions.',
               'Це мої стартові ціни на ' + a_('telegram-bot.html', 'розробку Telegram-бота під ключ') + ': сценарій, збірка, підключення сервісів, тестування й інструкція.')),
        ('raw', table([('Bot', 'Бот'), ('What it does', 'Що робить'), ('Price', 'Ціна')], [
            (('Simple', 'Простий'), ('answers common questions, collects requests', 'відповідає на часті питання, збирає заявки'), ('from $280', 'від $280')),
            (('Sales and bookings', 'Продажі та запис'), ('catalogue, payment, booking, reminders', 'каталог, оплата, запис, нагадування'), ('from $550', 'від $550')),
            (('With an AI agent', 'З AI-агентом'), ('understands free text, creates orders and bookings', 'розуміє звичайну мову, створює замовлення й записи'), ('from $700', 'від $700'))])),
        ('h2', 'factors', ('What affects the price', 'Від чого залежить ціна')),
        ('raw', ul(('<strong>The script.</strong> Five questions and one form is a day of work. Ten branches with different conditions is a week.', '<strong>Сценарій.</strong> Пʼять питань і одна форма — це день роботи. Десять гілок з різними умовами — тиждень.'),
                   ('<strong>Payment.</strong> The bot has to take the money, check it arrived and react if it did not.', '<strong>Оплата.</strong> Бот має прийняти гроші, перевірити, що вони надійшли, і зреагувати, якщо ні.'),
                   ('<strong>Links to your services.</strong> Google Sheets is quick. A CRM, a calendar or a store takes longer.', '<strong>Звʼязок з вашими сервісами.</strong> Google Таблиці підключаються швидко. CRM, календар чи магазин — довше.'),
                   ('<strong>AI.</strong> It needs your prices, terms and answers, and then testing on real client questions.', '<strong>AI.</strong> Йому потрібні ваші ціни, умови й відповіді, а потім перевірка на реальних питаннях клієнтів.'))),
        ('p', ('Not sure whether you need AI at all? I compared both options in the article ' + a_('blog-chatbot-vs-ai-agent.html', 'chatbot or AI agent') + '.',
               'Не впевнені, чи потрібен вам AI? Я порівняв обидва варіанти у статті ' + a_('blog-chatbot-vs-ai-agent.html', '«Чат-бот чи AI-агент»') + '.')),
        ('h2', 'monthly', ('What you pay every month', 'Що платити щомісяця')),
        ('raw', ul(('<strong>Telegram:</strong> free. Creating a bot costs nothing.', '<strong>Telegram:</strong> безкоштовно. За створення бота нічого платити не треба.'),
                   ('<strong>Where the bot runs:</strong> a small server or an automation service, depending on the number of messages.', '<strong>Місце, де працює бот:</strong> невеликий сервер або сервіс автоматизації, залежно від кількості повідомлень.'),
                   ('<strong>AI, if there is one:</strong> usually $10–40 a month for a small business.', '<strong>AI, якщо він є:</strong> зазвичай $10–40 на місяць для малого бізнесу.'),
                   ('<strong>Payment service:</strong> a percentage of each payment, by its own rates.', '<strong>Платіжний сервіс:</strong> відсоток з кожної оплати за його тарифом.'))),
        ('p', ('One thing to know in advance: Telegram allows digital goods inside a bot to be sold only for its own currency, Stars. Physical goods and services can be paid for by card. If you sell courses, the payment can be taken on your website, and the bot then gives access.',
               'Варто знати заздалегідь: цифрові товари всередині бота Telegram дозволяє продавати лише за власну валюту, Stars. Фізичні товари й послуги можна оплачувати карткою. Якщо ви продаєте курси, оплату можна приймати на сайті, а бот після цього відкриє доступ.')),
        ('h2', 'builder', ('Free builder or a custom bot', 'Безкоштовний конструктор чи бот на замовлення')),
        ('p', ('If you need a menu with a few buttons and a phone number, take a builder and do not spend money on a developer. A custom bot makes sense when there is payment, booking, a link to a spreadsheet or CRM, or AI: this is exactly where builders put limits or ask for a monthly plan.',
               'Якщо потрібне меню з кількома кнопками й номером телефону, беріть конструктор і не витрачайте гроші на розробника. Бот на замовлення має сенс, коли є оплата, запис, звʼязок з таблицею чи CRM або AI: саме тут конструктори ставлять обмеження чи просять щомісячну плату.')),
        ('h2', 'save', ('How to save', 'Як заощадити')),
        ('raw', ul(('Start with one task, for example only booking. Add the rest when you see it works.', 'Почніть з однієї задачі, наприклад лише із запису. Решту додасте, коли побачите, що це працює.'),
                   ('Write down the 10–15 questions clients ask most often, with your answers. This is half of the script.', 'Запишіть 10–15 питань, які клієнти ставлять найчастіше, разом з відповідями. Це вже половина сценарію.'),
                   ('Keep prices in a Google Sheet: you will change them yourself, without a developer.', 'Тримайте ціни в Google Таблиці: змінюватимете їх самі, без розробника.'))),
        ('p', ('A bot is only one of the routines that can be handed over. What else to look at is in the list of ' + a_('blog-business-automation.html', '7 processes to automate first') + '.',
               'Бот — лише одна з рутин, яку можна віддати системі. На що ще звернути увагу, читайте у списку ' + a_('blog-business-automation.html', '7 процесів, які варто автоматизувати першими') + '.')),
        ('cta', ('Describe what the bot should do, and I will name the price within 24 hours.', 'Опишіть, що має робити бот, і я назву ціну протягом 24 годин.'), 'telegram-bot.html'),
    ],
    faq=[(("How much does a simple Telegram bot cost?", "Скільки коштує простий Telegram-бот?"), ("From $280: a menu, answers to common questions and requests sent to your Telegram.", "Від $280: меню, відповіді на часті питання й заявки у ваш Telegram.")),
         (("How long does it take to make a bot?", "Скільки часу займає розробка бота?"), ("A simple bot takes about a week, a bot with payment, booking or AI up to two weeks.", "Простий бот — приблизно тиждень, бот з оплатою, записом чи AI — до двох тижнів.")),
         (("Do I have to pay for the bot every month?", "Чи треба платити за бота щомісяця?"), ("Not to me, unless you want support. You pay directly for the services the bot uses: the server, AI and the payment service.", "Мені — ні, якщо вам не потрібен супровід. Ви платите напряму сервісам, які використовує бот: серверу, AI і платіжній системі."))],
    rel=('telegram-bot.html', 'Telegram bots', 'Telegram-боти')))

ARTICLES.append(dict(
    f='blog-online-store-cost.html', tag=('Prices', 'Ціни'), read=6, date='2026-12-24', date_h=('24 Dec 2026', '24 грудня 2026'),
    next=['blog-shopify-vs-woocommerce.html', 'blog-website-cost.html'],
    title=('How much does an online store cost: development, launch and monthly costs', 'Скільки коштує інтернет-магазин: розробка, запуск і щомісячні витрати'),
    seo=('How Much Does an Online Store Cost in 2027? | Bilan Design', 'Скільки коштує інтернет-магазин у 2027: повний розрахунок | Bilan Design'),
    desc=('Online store cost in full: development, platform, payment, delivery, photos and support. What to pay for at the start and what can wait.',
          'Повна вартість інтернет-магазину: розробка, платформа, оплата, доставка, фото й супровід. За що платити на старті, а що може зачекати.'),
    lead=('The price of development is only part of the budget. Here is everything a store owner pays for, before the launch and after it.',
          'Ціна розробки — лише частина бюджету. Розбираю все, за що платить власник магазину: і до запуску, і після.'),
    body=[
        ('tldr', ('A ready-to-sell store costs from $1,100, a brand store with custom design from $1,900. Launch takes 3–8 weeks. Set money aside for product photos, the domain, hosting or a platform plan, and advertising.',
                  'Готовий до продажів магазин коштує від $1 100, брендовий з унікальним дизайном — від $1 900. Запуск займає 3–8 тижнів. Окремо закладіть гроші на фото товарів, домен, хостинг або тариф платформи й рекламу.')),
        ('h2', 'prices', ('Development prices', 'Ціни на розробку')),
        ('p', ('My starting prices for ' + a_('online-store.html', 'turnkey online store development') + '. Speed, basic SEO and security are already included in both options.',
               'Мої стартові ціни на ' + a_('online-store.html', 'розробку інтернет-магазину під ключ') + '. Швидкість, базове SEO й захист уже входять в обидва варіанти.')),
        ('raw', table([('Store', 'Магазин'), ('What you get', 'Що отримуєте'), ('Price', 'Ціна'), ('Timeline', 'Термін')], [
            (('Ready to sell', 'Готовий до продажів'), ('catalogue, cart, payment, delivery, order alerts', 'каталог, кошик, оплата, доставка, сповіщення про замовлення'), ('from $1,100', 'від $1 100'), ('3–6 weeks', '3–6 тижнів')),
            (('Brand store', 'Брендовий'), ('unique design, animation, Google Shopping, automation', 'унікальний дизайн, анімація, Google Shopping, автоматизація'), ('from $1,900', 'від $1 900'), ('5–8 weeks', '5–8 тижнів'))])),
        ('h2', 'factors', ('What makes a store more expensive', 'Що робить магазин дорожчим')),
        ('raw', ul(('<strong>The catalogue.</strong> What matters is less the number of products than their variants, filters and the state of your spreadsheet.', '<strong>Каталог.</strong> Важлива не так кількість товарів, як варіанти, фільтри й стан вашої таблиці.'),
                   ('<strong>Design.</strong> A tidy design on a ready base is cheaper. A unique one costs more, but people remember the brand.', '<strong>Дизайн.</strong> Акуратний дизайн на готовій основі дешевший. Унікальний коштує більше, зате бренд запамʼятовують.'),
                   ('<strong>Links to other systems.</strong> Accounting software, a CRM, a supplier feed, stock synchronisation.', '<strong>Звʼязок з іншими системами.</strong> Облікова програма, CRM, прайс постачальника, синхронізація залишків.'),
                   ('<strong>Selling abroad.</strong> A second language, another currency, other payment and delivery services.', '<strong>Продажі за кордон.</strong> Друга мова, інша валюта, інші сервіси оплати й доставки.'))),
        ('h2', 'hidden', ('Costs people forget about', 'Витрати, про які забувають')),
        ('raw', ul(('<strong>Photos and descriptions.</strong> Without them even a beautiful store does not sell.', '<strong>Фото й описи.</strong> Без них не продає навіть гарний магазин.'),
                   ('<strong>Payment service fee.</strong> A percentage of every online payment.', '<strong>Комісія платіжного сервісу.</strong> Відсоток з кожної онлайн-оплати.'),
                   ('<strong>Hosting or a platform plan.</strong> A store needs stronger hosting than a landing page; Shopify takes a monthly fee instead.', '<strong>Хостинг або тариф платформи.</strong> Магазину потрібен потужніший хостинг, ніж лендінгу; у Shopify замість нього щомісячна плата.'),
                   ('<strong>Advertising.</strong> A new store has no search traffic yet, so the first buyers usually come from ads.', '<strong>Реклама.</strong> У нового магазину ще немає трафіку з пошуку, тому перші покупці зазвичай приходять з реклами.'),
                   ('<strong>Support.</strong> From $50 a month for updates, backups and small edits, if you do not want to do it yourself.', '<strong>Супровід.</strong> Від $50 на місяць за оновлення, резервні копії й дрібні правки, якщо не хочете робити це самі.'))),
        ('h2', 'platform', ('How the platform changes the budget', 'Як платформа впливає на бюджет')),
        ('p', ('WooCommerce has no monthly fee, but needs hosting and updates. Shopify is simpler to run, but you pay for it every month. A detailed calculation is in the article ' + a_('blog-shopify-vs-woocommerce.html', 'Shopify or WooCommerce') + '.',
               'У WooCommerce немає щомісячної плати, але потрібні хостинг і оновлення. Shopify простіший в роботі, але за нього платите щомісяця. Детальний розрахунок у статті ' + a_('blog-shopify-vs-woocommerce.html', '«Shopify чи WooCommerce»') + '.')),
        ('h2', 'start', ('What to do now and what can wait', 'Що зробити одразу, а що може зачекати')),
        ('raw', table([('At the start', 'На старті'), ('Later', 'Пізніше')], [
            (('Clear product pages', 'Зрозумілі сторінки товарів'), ('Reviews and loyalty programme', 'Відгуки й програма лояльності')),
            (('Payment and delivery', 'Оплата й доставка'), ('Second language', 'Друга мова')),
            (('Order alerts in Telegram', 'Сповіщення про замовлення в Telegram'), ('Stock and CRM synchronisation', 'Синхронізація залишків і CRM')),
            (('Fast work on phones', 'Швидка робота на телефоні'), ('Abandoned-cart reminders', 'Нагадування про покинутий кошик'))])),
        ('p', ('When there are more orders, the routine grows too. How much it costs to remove it, I explain in the article about ' + a_('blog-automation-cost.html', 'the price of business automation') + '.',
               'Коли замовлень більшає, росте й рутина. Скільки коштує її прибрати, пояснюю у статті про ' + a_('blog-automation-cost.html', 'вартість автоматизації бізнесу') + '.')),
        ('cta', ('Tell me what you sell and how many products you have. I will name the price within 24 hours.', 'Розкажіть, що продаєте і скільки маєте товарів. Назву ціну протягом 24 годин.'), 'online-store.html'),
    ],
    faq=[(("What is the minimum budget for an online store?", "Який мінімальний бюджет на інтернет-магазин?"), ("Development starts at $1,100. Add the domain, hosting or a platform plan, product photos and a budget for the first ads.", "Розробка — від $1 100. Додайте домен, хостинг або тариф платформи, фото товарів і бюджет на першу рекламу.")),
         (("Can I start with a landing page instead of a store?", "Чи можна почати з лендінгу замість магазину?"), ("Yes, if you have one or a few products. A landing page starts at $400 and quickly shows whether people buy.", "Так, якщо у вас один чи кілька товарів. Лендінг коштує від $400 і швидко покаже, чи є попит.")),
         (("Is a store builder cheaper?", "Чи дешевше взяти конструктор?"), ("At the start, yes. It suits you if you want to test demand. Over time the monthly fee adds up, and the design and functions are limited by the service.", "На старті так. Він підходить, щоб перевірити попит. Але з часом щомісячна плата накопичується, а дизайн і функції обмежує сам сервіс."))],
    rel=('online-store.html', 'Online stores', 'Інтернет-магазини')))

ARTICLES.append(dict(
    f='blog-shopify-vs-woocommerce.html', tag=('Online stores', 'Магазини'), read=5, date='2026-12-24', date_h=('24 Dec 2026', '24 грудня 2026'),
    next=['blog-online-store-cost.html', 'blog-landing-vs-website.html'],
    title=('Shopify or WooCommerce: what to choose for your store', 'Shopify чи WooCommerce: що обрати для магазину'),
    seo=('Shopify vs WooCommerce: Cost & How to Choose | Bilan Design', 'Shopify чи WooCommerce: порівняння і ціна для України | Bilan Design'),
    desc=('Shopify vs WooCommerce in plain words: monthly cost, payment fees, delivery and ease of use. Which one suits a store in Ukraine and which one suits sales abroad.',
          'Shopify чи WooCommerce простими словами: щомісячна вартість, комісії, доставка, зручність. Що краще для магазину в Україні, а що для продажів за кордон.'),
    lead=('I build stores on both, so I have no favourite. The choice depends on where you sell and who will look after the store.',
          'Я роблю магазини на обох платформах, тому улюбленої не маю. Вибір залежить від того, де ви продаєте і хто доглядатиме за магазином.'),
    body=[
        ('tldr', ('You sell mainly in Ukraine: WooCommerce is usually more profitable. You sell in Europe or the US and want fewer technical worries: Shopify.',
                  'Продаєте переважно в Україні — зазвичай вигідніший WooCommerce. Продаєте в Європу чи США й хочете менше технічних турбот — Shopify.')),
        ('h2', 'compare', ('Side-by-side comparison', 'Порівняння')),
        ('raw', table([('', ''), ('Shopify', 'Shopify'), ('WooCommerce', 'WooCommerce')], [
            (('Platform fee', 'Плата за платформу'), ('from $39 a month, or $29 if paid yearly', 'від $39 на місяць або $29 при оплаті за рік'), ('none', 'немає')),
            (('Hosting', 'Хостинг'), ('included', 'входить у тариф'), ('paid separately', 'оплачується окремо')),
            (('Updates and protection', 'Оновлення й захист'), ('done by the platform', 'робить платформа'), ('done by you or a developer', 'робите ви або розробник')),
            (('Ukrainian payment and delivery', 'Українська оплата й доставка'), ('through additional apps', 'через додаткові застосунки'), ('ready plugins', 'готові плагіни')),
            (('Freedom to change things', 'Свобода змін'), ('within the platform’s rules', 'у межах правил платформи'), ('almost unlimited', 'майже без обмежень'))])),
        ('h2', 'money', ('How much each one costs', 'Скільки коштує кожна')),
        ('p', ('The basic Shopify plan paid yearly is $29 a month, that is $348 a year. There is one more detail: Shopify’s own payment system does not work for businesses in Ukraine, so you connect another one, and the platform takes 2% of each sale on the basic plan on top of the payment service fee. With sales of $5,000 a month that is another $100.',
               'Базовий тариф Shopify при оплаті за рік — $29 на місяць, тобто $348 на рік. Є ще одна деталь: власна платіжна система Shopify не працює для бізнесу в Україні, тому ви підключаєте іншу, а платформа на базовому тарифі бере 2% з кожного продажу понад комісію платіжного сервісу. При продажах $5 000 на місяць це ще $100.')),
        ('p', ('WooCommerce itself is free. You pay for hosting, the domain and, if needed, support and paid plugins. But if nobody updates the store, sooner or later it breaks or gets hacked, so include care in the budget.',
               'Сам WooCommerce безкоштовний. Ви платите за хостинг, домен і, за потреби, супровід та платні плагіни. Але якщо магазин ніхто не оновлює, рано чи пізно він зламається або його зламають, тож закладіть догляд у бюджет.')),
        ('p', ('Development costs the same with me on either platform. All amounts are in the article ' + a_('blog-online-store-cost.html', 'how much an online store costs') + '.',
               'Розробка на обох платформах у мене коштує однаково. Усі суми є у статті ' + a_('blog-online-store-cost.html', '«Скільки коштує інтернет-магазин»') + '.')),
        ('h2', 'shopify', ('When to choose Shopify', 'Коли обрати Shopify')),
        ('raw', ul(('Your buyers are in Europe, the US or Canada.', 'Ваші покупці в Європі, США чи Канаді.'),
                   ('You want to launch quickly and not think about hosting and updates.', 'Хочете швидко запуститися й не думати про хостинг та оновлення.'),
                   ('You have a company in a country where Shopify Payments works, for example Poland.', 'Маєте компанію в країні, де працює Shopify Payments, наприклад у Польщі.'))),
        ('h2', 'woo', ('When to choose WooCommerce', 'Коли обрати WooCommerce')),
        ('raw', ul(('You sell in Ukraine and need Nova Poshta, LiqPay, WayForPay or Monobank.', 'Продаєте в Україні й потрібні Нова пошта, LiqPay, WayForPay чи Monobank.'),
                   ('You need unusual logic: complex prices, wholesale, a link with accounting software.', 'Потрібна нестандартна логіка: складні ціни, опт, звʼязок з обліковою програмою.'),
                   ('You already have a WordPress site and want to add a store to it.', 'Уже маєте сайт на WordPress і хочете додати до нього магазин.'))),
        ('h2', 'move', ('Can you move later?', 'Чи можна потім переїхати?')),
        ('p', ('Yes. Products, clients and orders are transferred, but the design has to be made again and the page addresses redirected so as not to lose positions in Google. So it is cheaper to choose correctly at once. Not sure you need a store at all? See ' + a_('blog-landing-vs-website.html', 'landing page or website') + '.',
               'Так. Товари, клієнтів і замовлення перенести можна, але дизайн доведеться робити заново, а адреси сторінок перенаправити, щоб не втратити позиції в Google. Тому дешевше одразу обрати правильно. Не впевнені, що вам узагалі потрібен магазин? Почитайте ' + a_('blog-landing-vs-website.html', '«Лендінг чи багатосторінковий сайт»') + '.')),
        ('cta', ('Tell me what you sell and where. I will suggest a platform and calculate the cost.', 'Розкажіть, що й де продаєте. Підкажу платформу й порахую вартість.'), 'online-store.html'),
    ],
    faq=[(("Which is cheaper, Shopify or WooCommerce?", "Що дешевше, Shopify чи WooCommerce?"), ("Usually WooCommerce: there is no platform fee or percentage of sales. But count hosting and support too.", "Зазвичай WooCommerce: немає плати за платформу й відсотка з продажів. Але врахуйте хостинг і супровід.")),
         (("Does Shopify work in Ukraine?", "Чи працює Shopify в Україні?"), ("Yes, you can open a store. But Shopify Payments is not available for Ukraine, so another payment service is connected.", "Так, магазин відкрити можна. Але Shopify Payments для України недоступний, тому підключають інший платіжний сервіс.")),
         (("Which platform is better for Google?", "Яка платформа краща для Google?"), ("Both can rank well. Speed, clear product pages and useful texts matter more than the platform.", "Добрі позиції можливі на обох. Важливіші швидкість, зрозумілі сторінки товарів і корисні тексти."))],
    rel=('online-store.html', 'Online stores', 'Інтернет-магазини')))

ARTICLES.append(dict(
    f='blog-automation-cost.html', tag=('Automation', 'Автоматизація'), read=5, date='2026-12-24', date_h=('24 Dec 2026', '24 грудня 2026'),
    next=['blog-business-automation.html', 'blog-telegram-bot-cost.html'],
    title=('How much does business automation cost and when does it pay off', 'Скільки коштує автоматизація бізнесу і коли вона окупиться'),
    seo=('Business Automation Cost & Payback for Small Business | Bilan Design', 'Скільки коштує автоматизація бізнесу: ціни й окупність | Bilan Design'),
    desc=('Business automation cost for small companies: one process, a system or an AI agent. Monthly service fees, a simple payback formula and cases when you should not automate.',
          'Вартість автоматизації для малого бізнесу: один процес, система чи AI-агент. Щомісячні витрати, проста формула окупності і коли автоматизувати не варто.'),
    lead=('Automation is worth the money only if it saves more than it costs. Here are the prices and a formula to check that for your business in five minutes.',
          'Автоматизація варта грошей, лише якщо економить більше, ніж коштує. Ось ціни й формула, щоб за пʼять хвилин перевірити це на своєму бізнесі.'),
    body=[
        ('tldr', ('One process costs from $200, a system of 3–5 processes from $400, an AI agent from $700. The services it runs on usually take another $10–50 a month. If the routine takes less than an hour a week, automating it is rarely worth it.',
                  'Один процес коштує від $200, система з 3–5 процесів від $400, AI-агент від $700. Сервіси, на яких усе працює, зазвичай беруть ще $10–50 на місяць. Якщо рутина забирає менше години на тиждень, автоматизувати її рідко є сенс.')),
        ('h2', 'prices', ('Prices', 'Ціни')),
        ('p', ('Starting prices for ' + a_('automation.html', 'business automation') + ' with testing and instructions for the team.',
               'Стартові ціни на ' + a_('automation.html', 'автоматизацію бізнесу') + ' разом з тестуванням і поясненням для команди.')),
        ('raw', table([('Option', 'Варіант'), ('Example', 'Приклад'), ('Price', 'Ціна')], [
            (('One process', 'Один процес'), ('leads from the site go to Telegram and a table', 'заявки з сайту йдуть у Telegram і таблицю'), ('from $200', 'від $200')),
            (('System of 3–5 processes', 'Система з 3–5 процесів'), ('leads, replies and a weekly report work together', 'заявки, відповіді й тижневий звіт працюють разом'), ('from $400', 'від $400')),
            (('AI agent', 'AI-агент'), ('advises clients, creates orders, books visits', 'консультує клієнтів, створює замовлення, записує на візит'), ('from $700', 'від $700')),
            (('Care', 'Супровід'), ('checks, fixes, small changes', 'перевірка, виправлення, дрібні зміни'), ('$50 a month', '$50 на місяць'))])),
        ('h2', 'payback', ('How to calculate the payback', 'Як порахувати окупність')),
        ('p', ('Multiply the hours a month spent on the routine by the cost of an hour of work. Subtract the monthly fee for services. Divide the price of automation by the result: that is the number of months.',
               'Помножте години на місяць, які йдуть на рутину, на вартість години роботи. Відніміть щомісячну плату за сервіси. Поділіть ціну автоматизації на результат — це і буде кількість місяців.')),
        ('p', ('<strong>Example.</strong> A manager spends an hour a day copying orders, about 22 hours a month. An hour costs $6, so the routine costs $132. Services take $20, leaving $112 of savings. Automation for $400 pays off in under four months, not counting the leads that are no longer lost.',
               '<strong>Приклад.</strong> Менеджер щодня годину переносить замовлення, це приблизно 22 години на місяць. Година коштує $6, отже рутина обходиться у $132. Сервіси беруть $20, лишається $112 економії. Автоматизація за $400 окупиться менш ніж за чотири місяці, і це без урахування заявок, які більше не губляться.')),
        ('h2', 'factors', ('What affects the price', 'Від чого залежить ціна')),
        ('raw', ul(('<strong>The number of services.</strong> Linking a form and Telegram is simple. A store, a CRM and delivery together take longer.', '<strong>Кількість сервісів.</strong> Звʼязати форму й Telegram просто. Магазин, CRM і доставка разом — довше.'),
                   ('<strong>Exceptions.</strong> “Always the same” is cheap. “It depends on the client” needs additional rules.', '<strong>Винятки.</strong> «Завжди однаково» — дешево. «Залежить від клієнта» потребує додаткових правил.'),
                   ('<strong>Order in the data.</strong> If prices are kept in three different files, they have to be put in order first.', '<strong>Порядок у даних.</strong> Якщо ціни живуть у трьох різних файлах, спершу їх треба звести.'),
                   ('<strong>AI.</strong> It is needed only where text has to be understood or written. Simple rules work without it.', '<strong>AI.</strong> Він потрібен лише там, де треба зрозуміти чи написати текст. Прості правила працюють і без нього.'))),
        ('h2', 'not', ('When you should not automate', 'Коли автоматизувати не варто')),
        ('raw', ul(('The process changes every week. Settle it first.', 'Процес змінюється щотижня. Спершу визначтеся з ним.'),
                   ('It happens a few times a month and takes minutes.', 'Він трапляється кілька разів на місяць і займає хвилини.'),
                   ('Personal contact is what the client pays for.', 'Клієнт платить саме за особисте спілкування.'))),
        ('h2', 'start', ('Where to start', 'З чого почати')),
        ('p', ('Choose the one routine that takes the most time or loses the most clients. If you do not know which, look at ' + a_('blog-business-automation.html', '7 processes to automate first') + '. If clients mostly write in Telegram, it is often reasonable to start with a bot: see ' + a_('blog-telegram-bot-cost.html', 'how much a Telegram bot costs') + '.',
               'Оберіть одну рутину, яка забирає найбільше часу або втрачає найбільше клієнтів. Якщо не знаєте, яку саме, перегляньте ' + a_('blog-business-automation.html', '7 процесів, які варто автоматизувати першими') + '. Якщо клієнти пишуть переважно в Telegram, часто логічно почати з бота: ось ' + a_('blog-telegram-bot-cost.html', 'скільки коштує Telegram-бот') + '.')),
        ('cta', ('Tell me about your routine. I will say honestly whether it is worth automating.', 'Розкажіть про свою рутину. Чесно скажу, чи варто її автоматизувати.'), 'automation.html'),
    ],
    faq=[(("What is the cheapest automation?", "Яка автоматизація найдешевша?"), ("One process that links up to three services, for example leads from the site to Telegram and a table: from $200.", "Один процес, що звʼязує до трьох сервісів, наприклад заявки з сайту в Telegram і таблицю: від $200.")),
         (("How long does it take?", "Скільки часу це займає?"), ("One process takes a few days, a system or an AI agent 1–3 weeks.", "Один процес — кілька днів, система чи AI-агент — 1–3 тижні.")),
         (("Are there monthly payments?", "Чи є щомісячні платежі?"), ("Yes, for the services: usually $10–50 a month for a small business. You pay them directly. Care for $50 a month is optional.", "Так, за сервіси: зазвичай $10–50 на місяць для малого бізнесу. Платите їм напряму. Супровід за $50 на місяць — за бажанням."))],
    rel=('automation.html', 'AI automation', 'AI-автоматизація')))


# ---------------------------------------------------------------- leads (Dec 2026, Ukrainian: DeepL + proofreading)
ARTICLES.append(dict(
    f='blog-lead-automation.html', tag=('Automation', 'Автоматизація'), read=4, date='2026-12-24', date_h=('24 Dec 2026', '24 грудня 2026'),
    next=['blog-website-no-leads.html', 'blog-business-automation.html'],
    title=('How to automate leads from your website, Instagram and Telegram', 'Як автоматизувати заявки з сайту, Instagram і Telegram'),
    seo=('How to Automate Leads: Website, Instagram, Telegram | Bilan Design', 'Автоматизація заявок із сайту, Instagram і Telegram | Bilan Design'),
    desc=('How to gather leads from your website, Instagram and Telegram in one place, reply at once and lose none of them. Step by step, with prices and a table or CRM comparison.',
          'Як зібрати заявки з сайту, Instagram і Telegram в одному місці, відповідати одразу й не губити клієнтів. Покроково, з цінами: таблиця чи CRM, що доручити боту.'),
    lead=('One client writes on Instagram, another fills in the form, a third messages on Telegram. And one of them gets lost. Here is how to gather all requests in one place and reply to each of them on time.',
          'Один клієнт пише в Instagram, інший заповнює форму, третій надсилає повідомлення в Telegram. І хтось із них губиться. Ось як зібрати всі заявки в одному місці та вчасно відповісти на кожну.'),
    body=[
        ('tldr', ('Send all requests to one place, usually a Telegram group and a spreadsheet. The client gets an instant reply, and the manager gets a reminder. A simple setup costs from $200 and takes a few days.',
                  'Направляйте всі заявки в одне місце — зазвичай це група в Telegram і таблиця. Клієнт отримує миттєву відповідь, а менеджер — нагадування. Просте налаштування коштує від $200 і займає кілька днів.')),
        ('h2', 'lost', ('Where leads get lost', 'Де губляться заявки')),
        ('raw', ul(('The form sends an email. Nobody checks the inbox in the evening, or the message ends up in spam.', 'Форма надсилає електронний лист. Увечері ніхто не перевіряє пошту, або повідомлення потрапляє у спам.'),
                   ('Messages come to different phones. Nobody knows who has already replied to the client.', 'Повідомлення надходять на різні телефони. Ніхто не знає, хто вже відповів клієнту.'),
                   ('Comments under posts. The question “How much?” is left unanswered.', 'Коментарі під публікаціями. Питання «Скільки коштує?» залишається без відповіді.'),
                   ('There are no records. A week later nobody remembers who asked and what they were promised.', 'Немає записів. Через тиждень ніхто не памʼятає, хто запитував і що йому обіцяли.'))),
        ('h2', 'how', ('How it works after automation', 'Як це працює після автоматизації')),
        ('raw', table([('Step', 'Крок'), ('What happens', 'Що відбувається')], [
            (('A request comes in', 'Надходить заявка'), ('from the form on the website, Instagram or Telegram', 'через форму на сайті, в Instagram або Telegram')),
            (('The client gets a reply', 'Клієнт отримує відповідь'), ('“Thank you, we will reply within 15 minutes”', '«Дякуємо, ми відповімо протягом 15 хвилин»')),
            (('The manager sees the request', 'Менеджер бачить заявку'), ('a message in the Telegram group with the name, contact and question', 'повідомлення в групі Telegram з імʼям, контактом і запитанням')),
            (('The request is saved', 'Заявка зберігається'), ('in Google Sheets or a CRM, with the date and source', 'у Google Таблицях або CRM із датою та джерелом')),
            (('Nobody forgets about it', 'Ніхто про неї не забуває'), ('if there is no reply within 15 minutes, a reminder is sent', 'якщо протягом 15 хвилин немає відповіді, надходить нагадування'))])),
        ('h2', 'channels', ('What to set up in each channel', 'Що налаштувати в кожному каналі')),
        ('raw', ul(('<strong>Website.</strong> The form sends the request straight to Telegram and a spreadsheet. Email stays as a backup.', '<strong>Сайт.</strong> Форма надсилає заявку одразу в Telegram і таблицю. Електронна пошта залишається як резерв.'),
                   ('<strong>Instagram.</strong> You need a professional account, because programs cannot work with messages in a personal one. The bot answers common questions and passes the conversation to a manager.', '<strong>Instagram.</strong> Вам потрібен професійний акаунт, оскільки програми не можуть обробляти повідомлення в особистому. Бот відповідає на типові запитання та передає розмову менеджеру.'),
                   ('<strong>Telegram.</strong> The bot asks two or three questions and passes on a ready request. More about this on the page about ' + a_('telegram-bot.html', 'Telegram bots') + '.', '<strong>Telegram.</strong> Бот ставить два-три запитання та передає готову заявку. Детальніше про це — на сторінці про ' + a_('telegram-bot.html', 'Telegram-ботів') + '.'))),
        ('p', ('If clients write to you in several messengers, one ' + a_('chatbots.html', 'AI chatbot') + ' can reply in all of them.',
               'Якщо клієнти пишуть вам у кількох месенджерах, один ' + a_('chatbots.html', 'AI чат-бот') + ' може відповідати в усіх.')),
        ('h2', 'crm', ('Where to store requests: a spreadsheet or a CRM', 'Де зберігати заявки: у таблиці чи в CRM')),
        ('p', ('If you get up to ten requests a day, Google Sheets is enough: it is free and easy to use. When you have several managers or long negotiations, it is time for a CRM. You will not have to redo everything: only the last step changes.',
               'Якщо ви отримуєте до десяти заявок на день, достатньо Google Таблиць: це безкоштовно й просто. Коли у вас кілька менеджерів або тривалі переговори, настає час для CRM. Усе переробляти не доведеться: зміниться лише останній крок.')),
        ('h2', 'nobot', ('What not to hand over to a bot', 'Що не варто доручати боту')),
        ('raw', ul(('<strong>Complaints and difficult situations.</strong> A person should reply to them.', '<strong>Скарги та складні ситуації.</strong> На них має відповідати людина.'),
                   ('<strong>Personal discounts.</strong> The bot should not promise anything that is not in your rules.', '<strong>Індивідуальні знижки.</strong> Бот не повинен обіцяти нічого, чого немає у ваших правилах.'),
                   ('<strong>Long questionnaires.</strong> If the bot asks ten questions, the client will leave. A name, a contact and the task are enough.', '<strong>Довгі анкети.</strong> Якщо бот поставить десять запитань, клієнт піде. Достатньо імені, контакту та завдання.'))),
        ('h2', 'price', ('How much it costs', 'Скільки це коштує')),
        ('p', ('Connecting one channel to Telegram and a spreadsheet costs from $200. Several channels with automatic replies and a weekly report cost from $400. How to check whether it will pay off is explained in the article about ' + a_('blog-automation-cost.html', 'the cost of automation') + '.',
               'Підключення одного каналу до Telegram і таблиці коштує від $200. Кілька каналів з автоматичними відповідями та щотижневим звітом — від $400. Як перевірити, чи це окупиться, пояснено в статті про ' + a_('blog-automation-cost.html', 'вартість автоматизації') + '.')),
        ('h2', 'today', ('What you can do today without a developer', 'Що ви можете зробити вже сьогодні без розробника')),
        ('raw', ul(('Create one Telegram group for all requests and agree on who replies.', 'Створіть одну групу в Telegram для всіх заявок і домовтеся, хто відповідає.'),
                   ('Set up saved replies on Instagram for the five most common questions.', 'Налаштуйте збережені відповіді в Instagram на пʼять найпоширеніших запитань.'),
                   ('Send a test request through your website and see how long the reply takes.', 'Надішліть тестову заявку через свій сайт і подивіться, скільки часу займе відповідь.'))),
        ('p', ('Do you get few requests from your website? Then first check ' + a_('blog-website-no-leads.html', 'why the website does not bring in leads') + '.',
               'Отримуєте мало заявок із сайту? Тоді спочатку зʼясуйте, ' + a_('blog-website-no-leads.html', 'чому сайт не приносить заявок') + '.')),
        ('cta', ('Tell me where clients write to you. I will suggest what to connect first.', 'Розкажіть, де вам пишуть клієнти. Я пораджу, що підключити в першу чергу.'), 'automation.html'),
    ],
    faq=[(("Can Instagram be connected to Telegram?", "Чи можна підключити Instagram до Telegram?"), ("Yes. Messages from a professional Instagram account can be sent to a Telegram group, a spreadsheet or a CRM.", "Так. Повідомлення з професійного акаунта в Instagram можна передавати в групу Telegram, таблицю або CRM.")),
         (("Will clients realise that a bot is replying?", "Чи зрозуміють клієнти, що їм відповідає бот?"), ("It is better to say so openly. People do not mind a bot if it replies quickly and calls in a person when needed.", "Краще сказати про це відкрито. Люди не мають нічого проти бота, якщо він швидко відповідає та кличе людину, коли це потрібно.")),
         (("Do I need a CRM for this?", "Чи потрібна для цього CRM?"), ("No. A Telegram group and Google Sheets are enough to start with.", "Ні. Для початку достатньо групи в Telegram і Google Таблиць."))],
    rel=('automation.html', 'AI automation', 'AI-автоматизація')))

ARTICLES.append(dict(
    f='blog-website-no-leads.html', tag=('Websites', 'Сайти'), read=4, date='2026-12-24', date_h=('24 Dec 2026', '24 грудня 2026'),
    next=['blog-lead-automation.html', 'blog-landing-vs-website.html'],
    title=('Why your website does not bring in leads: 7 things to check', 'Чому сайт не приносить заявок: 7 речей, які варто перевірити'),
    seo=('Why Your Website Gets No Leads: 7 Things to Check | Bilan Design', 'Чому сайт не приносить заявок: 7 причин і що робити | Bilan Design'),
    desc=('A website but no calls or requests? Seven things to check yourself: form, headline, speed, prices, trust, contacts and reply time. When to fix the site and when to rebuild it.',
          'Сайт є, а заявок немає? Сім речей, які можна перевірити самостійно: форма, заголовок, швидкість, ціни, довіра, контакти. Коли сайт виправити, а коли зробити новий.'),
    lead=('You have a website, but no calls or requests. Before you pay for a new one, check these seven things. Some of them can be fixed in one evening.',
          'У вас є сайт, але немає дзвінків чи заявок. Перш ніж платити за новий, перевірте ці сім речей. Деякі з них можна виправити за один вечір.'),
    body=[
        ('tldr', ('First find out whether people visit the website at all. If there are no visitors, you need promotion. If there are visitors but no requests, the reason is the offer, trust, speed or the form. Start with something simple: send a request from your own phone.',
                  'Спочатку зʼясуйте, чи люди взагалі заходять на сайт. Якщо відвідувачів немає, вам потрібне просування. Якщо відвідувачі є, а заявок немає, причина — у пропозиції, довірі, швидкості або формі. Почніть з простого: надішліть заявку зі свого телефону.')),
        ('h2', 'where', ('First, find out where the problem is', 'Спочатку зʼясуйте, де проблема')),
        ('p', ('Open Google Analytics and look at the last month: how many people visited the website and what they did there.',
               'Відкрийте Google Analytics і подивіться на дані за останній місяць: скільки людей відвідало сайт і що вони там робили.')),
        ('raw', table([('What you see', 'Що ви бачите'), ('What it means', 'Що це означає'), ('What to work on', 'Над чим працювати')], [
            (('Almost no visitors', 'Майже немає відвідувачів'), ('people cannot find the website', 'люди не можуть знайти сайт'), ('SEO, Google Maps, advertising', 'SEO, Google Maps, реклама')),
            (('Visitors leave immediately', 'Відвідувачі одразу йдуть'), ('the website is slow or it is not what they were looking for', 'сайт повільний або це не те, що вони шукали'), ('speed, first screen', 'швидкість, перший екран')),
            (('People read but do not write', 'Люди читають, але не пишуть'), ('they do not trust you enough or do not understand what to do next', 'вони недостатньо вам довіряють або не розуміють, що робити далі'), ('prices, reviews, buttons', 'ціни, відгуки, кнопки')),
            (('People write, but you do not know about it', 'Люди пишуть, але ви про це не знаєте'), ('the form is broken or requests get lost', 'форма не працює або заявки губляться'), ('form, notifications', 'форма, сповіщення'))])),
        ('h2', 'check', ('7 things to check', '7 речей, які варто перевірити')),
        ('h3', ('1. Does the form work?', '1. Чи працює форма?')),
        ('p', ('Send a test request from your phone. Make sure it arrived and did not end up in spam. This is the most frustrating reason: you pay for advertising, and the requests go nowhere.',
               'Надішліть тестову заявку зі свого телефону. Переконайтеся, що вона надійшла і не потрапила у спам. Це найприкріша причина: ви платите за рекламу, а заявки йдуть у нікуди.')),
        ('h3', ('2. Is it clear what you do?', '2. Чи зрозуміло, чим ви займаєтеся?')),
        ('p', ('Show the first screen for five seconds to someone who does not know your business. If they cannot say what you sell and to whom, rewrite the headline.',
               'Покажіть перший екран на пʼять секунд людині, яка не знає вашого бізнесу. Якщо вона не може сказати, що ви продаєте і кому, перепишіть заголовок.')),
        ('h3', ('3. Is the website fast on a phone?', '3. Чи швидко завантажується сайт на телефоні?')),
        ('p', ('Check it in Google PageSpeed Insights, it is free. If a page takes a long time to load on mobile internet, some people will simply not wait.',
               'Перевірте це в Google PageSpeed Insights — це безкоштовно. Якщо сторінка довго завантажується через мобільний інтернет, частина людей просто не чекатиме.')),
        ('h3', ('4. Are there prices?', '4. Чи вказані ціни?')),
        ('p', ('At least “from”. Without them, some people will not ask but will go to a competitor who shows prices.',
               'Хоча б «від». Без них частина людей не запитуватиме, а піде до конкурента, який показує ціни.')),
        ('h3', ('5. Is there a reason to trust you?', '5. Чи є причина вам довіряти?')),
        ('p', ('Real photos, reviews with names, completed projects and clear contact details. Stock photos and words about an “individual approach” convince no one.',
               'Справжні фотографії, відгуки з іменами, реалізовані проєкти та чіткі контакти. Стокові фотографії та слова про «індивідуальний підхід» нікого не переконують.')),
        ('h3', ('6. Is it easy to contact you?', '6. Чи легко з вами звʼязатися?')),
        ('p', ('A visible button, a form with two or three fields and a link to a messenger. Every extra field is a reason to close the page.',
               'Помітна кнопка, форма з двома-трьома полями та посилання на месенджер. Кожне зайве поле — це привід закрити сторінку.')),
        ('h3', ('7. How quickly do you reply?', '7. Як швидко ви відповідаєте?')),
        ('p', ('If you reply the next day, the client may have already bought from someone else. Here is ' + a_('blog-lead-automation.html', 'how to automate leads') + ' so that none of them get lost.',
               'Якщо ви відповісте наступного дня, клієнт, можливо, вже купить у когось іншого. Ось ' + a_('blog-lead-automation.html', 'як автоматизувати заявки') + ', щоб жодна з них не загубилася.')),
        ('h2', 'fix', ('Fix the old website or build a new one', 'Виправити старий сайт чи створити новий')),
        ('raw', ul(('<strong>Fix it</strong> if the website is fast, easy to edit, and the problem is in the texts, prices or form.', '<strong>Виправте його,</strong> якщо сайт працює швидко, його легко редагувати, а проблема в текстах, цінах або формі.'),
                   ('<strong>Build a new one</strong> if the website is slow, inconvenient on a phone, and every small change requires a developer.', '<strong>Створіть новий,</strong> якщо сайт повільний, незручний на телефоні, а для кожної дрібної зміни потрібен розробник.'))),
        ('p', ('To advertise one service, a ' + a_('landing-page.html', 'landing page') + ' is enough, from $400. If you have several services, compare ' + a_('blog-landing-vs-website.html', 'a landing page and a multi-page website') + '. All prices are in the article about ' + a_('blog-website-cost.html', 'the cost of a website') + '.',
               'Для реклами однієї послуги достатньо ' + a_('landing-page.html', 'лендінгу') + ' — від $400. Якщо у вас кілька послуг, порівняйте ' + a_('blog-landing-vs-website.html', 'лендінг і багатосторінковий сайт') + '. Усі ціни — у статті про ' + a_('blog-website-cost.html', 'вартість сайту') + '.')),
        ('cta', ('Tell me about your website and what is not working. I will suggest whether to fix it or build a new one.', 'Розкажіть про свій сайт і про те, що в ньому не працює. Я пораджу, виправити його чи краще створити новий.'), 'websites.html'),
    ],
    faq=[(("How many visitors does a website need to start getting requests?", "Скільки відвідувачів потрібно сайту, щоб почати отримувати заявки?"), ("It depends on the niche and the offer. But if none of 100–200 interested visitors wrote to you, the reason is most likely the website itself.", "Це залежить від ніші та пропозиції. Але якщо жоден зі 100–200 зацікавлених відвідувачів вам не написав, причина, найімовірніше, у самому сайті.")),
         (("Will advertising help if there are no requests?", "Чи допоможе реклама, якщо немає заявок?"), ("Only if the website is in order. Otherwise you will be paying for visitors who leave.", "Тільки якщо сайт у порядку. Інакше ви платитимете за відвідувачів, які одразу йдуть.")),
         (("Do I definitely need a new website?", "Чи обовʼязково мені потрібен новий сайт?"), ("No. Often it is enough to improve the first screen, the form and the speed.", "Ні. Часто достатньо вдосконалити перший екран, форму та швидкість роботи."))],
    rel=('websites.html', 'Website development', 'Розробка сайтів')))


# contextual links inside the first four articles: article → [(id of the h2 the paragraph goes before, text)]
INLINE = {
    'blog-automation-cost.html': [
        ('END', ('Businesses often start with leads: here is ' + a_('blog-lead-automation.html', 'how to gather requests from all channels in one place') + '.',
                 'Часто починають саме із заявок: ось ' + a_('blog-lead-automation.html', 'як зібрати заявки з усіх каналів в одному місці') + '.'))],
    'blog-website-cost.html': [
        ('END', ('Already have a website, but nobody writes to you? Check ' + a_('blog-website-no-leads.html', 'why it does not bring in leads') + '.',
                 'У вас уже є сайт, але ніхто вам не пише? Перевірте, ' + a_('blog-website-no-leads.html', 'чому він не приносить заявок') + '.')),
        ('factors', ('More detail on each type: ' + a_('landing-page.html', 'landing pages') + ', ' + a_('websites.html', 'business websites') + ' and ' + a_('blog-online-store-cost.html', 'the full cost of an online store') + '.',
                     'Детальніше про кожен тип: ' + a_('landing-page.html', 'лендінги') + ', ' + a_('websites.html', 'сайти для бізнесу') + ' і ' + a_('blog-online-store-cost.html', 'повна вартість інтернет-магазину') + '.')),
        ('cheap', ('For a store, the platform affects these costs the most: compare ' + a_('blog-shopify-vs-woocommerce.html', 'Shopify and WooCommerce') + '.',
                   'Для магазину на ці витрати найбільше впливає платформа: порівняйте ' + a_('blog-shopify-vs-woocommerce.html', 'Shopify і WooCommerce') + '.')),
        ('END', ('Still deciding on the format? Read ' + a_('blog-landing-vs-website.html', 'landing page or multi-page website') + ' or get a quick figure in the ' + a_('pricing.html', 'price calculator') + '.',
                 'Ще обираєте формат? Прочитайте ' + a_('blog-landing-vs-website.html', '«Лендінг чи багатосторінковий сайт»') + ' або швидко порахуйте суму в ' + a_('pricing.html', 'калькуляторі цін') + '.'))],
    'blog-business-automation.html': [
        ('tools', ('More about the first point: ' + a_('blog-lead-automation.html', 'how to automate leads from your website, Instagram and Telegram') + '.',
                   'Детальніше про перший пункт: ' + a_('blog-lead-automation.html', 'як автоматизувати заявки з сайту, Instagram і Telegram') + '.')),
        ('tools', ('Many of these tasks can be given to one ' + a_('telegram-bot.html', 'Telegram bot') + ': it takes requests, books clients and sends reminders. For replies in several messengers there are ' + a_('chatbots.html', 'AI chatbots') + '.',
                   'Багато з цих задач може взяти на себе один ' + a_('telegram-bot.html', 'Telegram-бот') + ': приймає заявки, записує клієнтів і нагадує про візит. Для відповідей у кількох месенджерах є ' + a_('chatbots.html', 'AI чат-боти') + '.')),
        ('END', ('Before you start, check whether it pays off: the formula and prices are in the article ' + a_('blog-automation-cost.html', 'how much business automation costs') + '.',
                 'Перед стартом перевірте, чи це окупиться: формула й ціни є у статті ' + a_('blog-automation-cost.html', '«Скільки коштує автоматизація бізнесу»') + '.'))],
    'blog-chatbot-vs-ai-agent.html': [
        ('when-bot', ('What the price depends on, with monthly costs: ' + a_('blog-telegram-bot-cost.html', 'how much a Telegram bot costs') + '.',
                      'Від чого залежить ціна, разом зі щомісячними витратами: ' + a_('blog-telegram-bot-cost.html', 'скільки коштує Telegram-бот') + '.')),
        ('END', ('Want to see it work? Write a question to the ' + a_('ai-demo.html', 'live AI assistant demo') + ' or look at ' + a_('automation.html', 'automations I have already built') + '.',
                 'Хочете побачити, як це працює? Поставте питання в ' + a_('ai-demo.html', 'демо AI-асистента') + ' або перегляньте ' + a_('automation.html', 'автоматизації, які я вже зробив') + '.'))],
    'blog-landing-vs-website.html': [
        ('END', ('Already have a website, but nobody writes to you? Check ' + a_('blog-website-no-leads.html', 'why it does not bring in leads') + '.',
                 'У вас уже є сайт, але ніхто вам не пише? Перевірте, ' + a_('blog-website-no-leads.html', 'чому він не приносить заявок') + '.')),
        ('choose', ('What each option costs and what you pay after launch: ' + a_('blog-website-cost.html', 'how much a website costs') + '.',
                    'Скільки коштує кожен варіант і що платити після запуску: ' + a_('blog-website-cost.html', 'скільки коштує сайт') + '.')),
        ('END', ('If you sell many products, you need neither a landing page nor a business site but a store: see ' + a_('blog-online-store-cost.html', 'how much an online store costs') + '. If one site for all services suits you, look at ' + a_('websites.html', 'website development') + '.',
                 'Якщо у вас багато товарів, потрібен не лендінг і не сайт-візитка, а магазин: ось ' + a_('blog-online-store-cost.html', 'скільки коштує інтернет-магазин') + '. Якщо ж підходить один сайт під усі послуги, перегляньте ' + a_('websites.html', 'розробку сайтів') + '.'))],
}
NEXT = {
    'blog-website-cost.html': ['blog-online-store-cost.html', 'blog-landing-vs-website.html'],
    'blog-business-automation.html': ['blog-lead-automation.html', 'blog-automation-cost.html'],
    'blog-chatbot-vs-ai-agent.html': ['blog-telegram-bot-cost.html', 'blog-business-automation.html'],
    'blog-landing-vs-website.html': ['blog-website-no-leads.html', 'blog-website-cost.html'],
}
for _a in ARTICLES:
    _a.setdefault('next', NEXT.get(_a['f']))
    for _id, _txt in INLINE.get(_a['f'], []):
        _i = next(i for i, b in enumerate(_a['body']) if (b[0] == 'cta' if _id == 'END' else b[0] == 'h2' and b[1] == _id))
        _a['body'].insert(_i, ('p', _txt))
        _a['mod'] = '2026-12-24'
ARTICLES.sort(key=lambda a: a.get('date', DATE), reverse=True)   # newest first in the blog


def article(P, assemble, a, others):
    p = P(a['f'])
    toc, prose = [], []
    for b in a['body']:
        k = b[0]
        if k == 'tldr':
            prose.append('<div class="tldr"><b>TL;DR</b>' + p.tx('p', *b[1], attrs='style="margin:0"') + '</div>')
        elif k == 'h2':
            prose.append(p.tx('h2', *b[2], attrs=f'id="{b[1]}"'))
            toc.append(f'<a href="#{b[1]}">' + p.tx('span', *b[2]) + '</a>')
        elif k == 'h3':
            prose.append(p.tx('h3', *b[1]))
        elif k == 'p':
            prose.append(p.tx('p', *b[1]))
        elif k == 'raw':
            prose.append(p.tx('div', *b[1]))
        elif k == 'cta':
            prose.append('<div class="cta-box">' + p.tx('p', *b[1]) + p.btn(b[2], 'Get in touch', 'Звʼязатися') + '</div>')
    faq = ''.join('<details><summary data-i="fq%d.q">%s</summary><p data-i="fq%d.a">%s</p></details>' % (i + 1, q[0], i + 1, an[0]) for i, (q, an) in enumerate(a['faq']))
    for i, (q, an) in enumerate(a['faq']): p.uk['fq%d.q' % (i + 1)] = q[1]; p.uk['fq%d.a' % (i + 1)] = an[1]
    prose.append(p.tx('h2', 'Frequently asked questions', 'Часті питання', attrs='id="faq"', key='x.faqh'))
    toc.append('<a href="#faq">' + p.tx('span', 'FAQ', 'Питання', key='x.faq') + '</a>')
    prose.append(f'<div class="fq art-fq">{faq}</div>')
    rf, ren, ruk = a['rel']
    prose.append('<p class="rel-l">' + p.tx('span', 'Related service:', 'Повʼязана послуга:') + f' <a href="{rf}">' + p.tx('span', ren, ruk) + '</a></p>')
    auth = ('<div class="auth"><img src="assets/valentyn-xs.webp" alt="Valentyn Bilan" width="52" height="52" loading="lazy"><div><b><a href="about.html" rel="author">Valentyn Bilan</a></b>' +
            p.tx('span', 'Web designer & developer, AI automation · Bilan Design', 'Веб-дизайнер і розробник, AI-автоматизація · Bilan Design') + '</div></div>')
    head = ('<div class="prog" aria-hidden="true"></div><section class="wrap grid art-h"><div class="crumbs"><a href="blog.html">' + BACK + p.tx('span', 'Blog', 'Блог', key='nav.blog') + '</a></div>'
            '<div class="mt"><span>' + p.tx('span', *a['tag']) + '</span><span>' + p.tx('span', *a.get('date_h', DATE_H)) + f'</span><span>{a["read"]} ' + p.tx('span', 'min read', 'хв читання') + '</span></div>' +
            p.tx('h1', *H1[a['f']], attrs='class="h1"') + p.tx('p', *a['lead'], attrs='class="art-lead"') + '</section>')
    body = (f'<article class="wrap grid art"><nav class="toc" aria-label="Contents"><b data-i="x.toc">Contents</b>{"".join(toc)}</nav>'
            f'<div class="prose">{"".join(prose)}</div>{auth}</article>')
    p.uk['x.toc'] = 'Зміст'
    more = ''.join(card(p, o) for o in others)
    body += ('<section class="sec wrap tight">' + p.head(('Read next', 'Читайте також'), 'More <span class="ser">from the blog.</span>', 'Ще <span class="ser">з блогу.</span>', 1, key='x.next') +
             f'<div class="grid"><div class="bl-g">{more}</div></div></section>' + p.endcta())
    info = {'type': 'article', 'og': a['f'][:-5], 'en': (a['seo'][0], a['desc'][0]), 'uk': (a['seo'][1], a['desc'][1]),
            'name': a['title'], 'date': a.get('date', DATE), 'mod': a.get('mod', a.get('date', DATE)), 'faq': [(q, an) for q, an in a['faq']]}
    return assemble(p, head + body), info


def card(p, a, n=None):
    return (f'<a class="bl-c" href="{a["f"]}" data-r><div class="mt"><span>' + p.tx('span', *a['tag']) + f'</span><span>{a["read"]} ' + p.tx('span', 'min', 'хв') + '</span></div>' +
            p.tx('h2', *a['title']) + p.tx('p', *a['desc']) + '<span class="go">' + p.tx('span', 'Read article', 'Читати статтю') + GO + '</span></a>')


def blog(P, assemble):
    p = P('blog.html')
    head = ('<section class="wrap grid art-h bl-h"><div class="crumbs"><a href="./">' + BACK + p.tx('span', 'Home', 'Головна', key='w.home') + '</a></div>' +
            p.tx('h1', *H1['blog.html'], attrs='class="h1"') +
            p.tx('p', 'What a website costs, what to automate first and whether you need a chatbot. Short and without complicated words, for business owners.',
                 'Практичні статті для власників бізнесу: ціни на сайти, інтернет-магазини, чат-боти, AI-агенти й автоматизація процесів — без жаргону.', attrs='class="art-lead"') +
            '<div class="bl-tk" aria-hidden="true"><div>' + ' · '.join(['WEBSITES', 'ONLINE STORES', 'LANDING PAGES', 'AI CHATBOTS', 'AI AGENTS', 'AUTOMATION'] * 2) + ' · </div></div></section>')
    cards = ''.join(card(p, a) for a in ARTICLES)
    body = f'<section class="sec wrap tight"><div class="grid"><div class="bl-g">{cards}</div></div></section>' + p.more(1) + p.endcta()
    info = {'type': 'blog', 'og': 'blog',
            'en': ('Blog — Websites, AI Chatbots & Business Automation | Bilan Design', 'Practical articles about website prices, online stores, landing pages, AI chatbots, AI agents and business automation.'),
            'uk': ('Блог — сайти, чат-боти та автоматизація бізнесу | Bilan Design', 'Практичні статті про ціни на сайти, інтернет-магазини, лендінги, AI чат-боти, AI-агентів і автоматизацію бізнесу.'),
            'name': ('Blog', 'Блог'), 'posts': [a['f'] for a in ARTICLES]}
    return assemble(p, head + body), info


def build(P, assemble):
    out = {'blog.html': blog(P, assemble)}
    for a in ARTICLES:
        by = {o['f']: o for o in ARTICLES}
        others = [by[f] for f in a['next']]
        out[a['f']] = article(P, assemble, a, others)
    return out
