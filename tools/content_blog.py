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
        ('tldr', ('A landing page costs from $450, a business website from $1,200, a creative multi-page site from $2,200, an online store from $1,400. After launch, plan $25–60 a year for a domain and hosting, plus optional support.',
                  'Лендінг — від $450, сайт для бізнесу — від $1 200, креативний багатосторінковий сайт — від $2 200, інтернет-магазин — від $1 400. Після запуску закладіть $25–60 на рік за домен і хостинг та, за бажанням, супровід.')),
        ('h2', 'prices', ('Prices by type of site', 'Ціни за типом сайту')),
        ('p', ('These are my own starting prices for turnkey work — design, development, launch and basic SEO included. The final number depends on the scope, but they give a realistic picture.',
               'Це мої стартові ціни на роботу під ключ — з дизайном, розробкою, запуском і базовим SEO. Фінальна сума залежить від обсягу, але картина реалістична.')),
        ('raw', table([('Type', 'Тип'), ('Price', 'Ціна'), ('Timeline', 'Термін')], [
            (('Landing page', 'Лендінг'), ('from $450', 'від $450'), ('1–2 weeks', '1–2 тижні')),
            (('Premium landing page with motion', 'Преміум-лендінг з анімацією'), ('from $900', 'від $900'), ('2–3 weeks', '2–3 тижні')),
            (('Business website (up to 7 pages)', 'Сайт для бізнесу (до 7 сторінок)'), ('from $1,200', 'від $1 200'), ('3–4 weeks', '3–4 тижні')),
            (('Online store', 'Інтернет-магазин'), ('from $1,400', 'від $1 400'), ('3–6 weeks', '3–6 тижнів')),
            (('Creative multi-page website', 'Креативний багатосторінковий сайт'), ('from $2,200', 'від $2 200'), ('4–6 weeks', '4–6 тижнів')),
            (('Brand store with custom design', 'Брендовий магазин з унікальним дизайном'), ('from $2,400', 'від $2 400'), ('5–8 weeks', '5–8 тижнів'))])),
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
                   ('<strong>Support:</strong> from $60 a month for updates, backups and small edits — optional.', '<strong>Супровід:</strong> від $60 на місяць за оновлення, бекапи й дрібні правки — за бажанням.'))),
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
    faq=[(("How much does a simple website cost?", "Скільки коштує простий сайт?"), ("A landing page starts at $450, a business website with up to 7 pages at $1,200.", "Лендінг — від $450, сайт для бізнесу до 7 сторінок — від $1 200.")),
         (("How much does an online store cost?", "Скільки коштує інтернет-магазин?"), ("A complete store on WooCommerce or Shopify starts at $1,400; a brand store with custom design starts at $2,400.", "Повноцінний магазин на WooCommerce чи Shopify — від $1 400; брендовий магазин з унікальним дизайном — від $2 400.")),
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
         (("How much does automation cost?", "Скільки коштує автоматизація?"), ("A single flow starts at $250; a set of flows with an AI assistant starts at $500.", "Один процес — від $250; набір процесів з AI-асистентом — від $500.")),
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
            (('Starting price', 'Стартова ціна'), ('$350', '$350'), ('$900', '$900'))])),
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
         (("How much does a chatbot cost?", "Скільки коштує чат-бот?"), ("From $350 for a FAQ bot and from $700 for an AI sales bot in several channels. AI model fees are usually $10–40 a month for a small business.", "Від $350 за FAQ-бота і від $700 за AI-бота продажів у кількох каналах. Оплата AI-моделі для малого бізнесу зазвичай $10–40 на місяць.")),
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
            (('Starting price', 'Стартова ціна'), ('$450', '$450'), ('$1,200', '$1 200'))])),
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
         (("What is cheaper, a landing page or a website?", "Що дешевше — лендінг чи сайт?"), ("A landing page: from $450 versus from $1,200 for a business website.", "Лендінг: від $450 проти від $1 200 за сайт для бізнесу.")),
         (("Can a landing page be turned into a website later?", "Чи можна згодом перетворити лендінг на сайт?"), ("Yes — the design system and texts are reused, so you do not pay for the same work twice.", "Так — дизайн-система й тексти використовуються повторно, тож ви не платите двічі за ту саму роботу."))],
    rel=('landing-page.html', 'Landing pages', 'Лендінги')))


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
    auth = ('<div class="auth"><img src="assets/valentyn-xs.webp" alt="Valentyn Bilan" width="52" height="52" loading="lazy"><div><b>Valentyn Bilan</b>' +
            p.tx('span', 'Web designer & developer, AI automation · Bilan Design', 'Веб-дизайнер і розробник, AI-автоматизація · Bilan Design') + '</div></div>')
    head = ('<div class="prog" aria-hidden="true"></div><section class="wrap grid art-h"><div class="crumbs"><a href="blog.html">' + BACK + p.tx('span', 'Blog', 'Блог', key='nav.blog') + '</a></div>'
            '<div class="mt"><span>' + p.tx('span', *a['tag']) + '</span><span>' + p.tx('span', *DATE_H) + f'</span><span>{a["read"]} ' + p.tx('span', 'min read', 'хв читання') + '</span></div>' +
            p.tx('h1', *H1[a['f']], attrs='class="h1"') + p.tx('p', *a['lead'], attrs='class="art-lead"') + '</section>')
    body = (f'<article class="wrap grid art"><nav class="toc" aria-label="Contents"><b data-i="x.toc">Contents</b>{"".join(toc)}</nav>'
            f'<div class="prose">{"".join(prose)}</div>{auth}</article>')
    p.uk['x.toc'] = 'Зміст'
    more = ''.join(card(p, o) for o in others)
    body += ('<section class="sec wrap tight">' + p.head(('Read next', 'Читайте також'), 'More <span class="ser">from the blog.</span>', 'Ще <span class="ser">з блогу.</span>', 1, key='x.next') +
             f'<div class="grid"><div class="bl-g">{more}</div></div></section>' + p.endcta())
    info = {'type': 'article', 'og': a['f'][:-5], 'en': (a['seo'][0], a['desc'][0]), 'uk': (a['seo'][1], a['desc'][1]),
            'name': a['title'], 'date': DATE, 'faq': [(q, an) for q, an in a['faq']]}
    return assemble(p, head + body), info


def card(p, a, n=None):
    return (f'<a class="bl-c" href="{a["f"]}" data-r><div class="mt"><span>' + p.tx('span', *a['tag']) + f'</span><span>{a["read"]} ' + p.tx('span', 'min', 'хв') + '</span></div>' +
            p.tx('h2', *a['title']) + p.tx('p', *a['desc']) + '<span class="go">' + p.tx('span', 'Read article', 'Читати статтю') + GO + '</span></a>')


def blog(P, assemble):
    p = P('blog.html')
    head = ('<section class="wrap grid art-h bl-h"><div class="crumbs"><a href="./">' + BACK + p.tx('span', 'Home', 'Головна', key='w.home') + '</a></div>' +
            p.tx('h1', *H1['blog.html'], attrs='class="h1"') +
            p.tx('p', 'Practical articles for business owners: website prices, online stores, chatbots, AI agents and process automation — without jargon.',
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
        others = [o for o in ARTICLES if o is not a][:2]
        out[a['f']] = article(P, assemble, a, others)
    return out
