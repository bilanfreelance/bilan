# Service pages: websites, online store, landing page, chatbots. Text: (English, Ukrainian).
CUR = '<svg class="cur" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 2l16 9-7 2-3 7z" fill="currentColor" stroke="#060606" stroke-width="1.2"/></svg>'
PTR = '<svg class="ptr" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 2l16 9-7 2-3 7z" fill="currentColor" stroke="#060606" stroke-width="1.2"/></svg>'
BAG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M5 8h14l-1 12H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>'

LIVE = ('Live example', 'Живий приклад')
STAGE_BUILD = (LIVE, ('From sketch to a live site', 'Від ескізу до готового сайту'), [
    ('Structure: what the client sees and in what order', 'Прототип: структура й шлях до кнопки'),
    ('Design: type, colour and motion for your brand', 'Дизайн: шрифти, колір і моушен під ваш бренд'),
    ('Live site: fast, responsive, ready for Google', 'Готовий сайт: швидкий, адаптивний, готовий для Google')])
STAGE_SHOP = (LIVE, ('An order that handles itself', 'Замовлення, що обробляється саме'), [
    ('Client adds a product to the cart', 'Клієнт додає товар у кошик'),
    ('Payment and delivery — in one short checkout', 'Оплата й доставка — в одному короткому оформленні'),
    ('Order lands in your Telegram, stock updates itself', 'Замовлення приходить у Telegram, залишок оновлюється сам')])
STAGE_LAND = (LIVE, ('Ad traffic → leads in Telegram', 'Трафік з реклами → заявки в Telegram'), [
    ('Visitors come from Google or Instagram ads', 'Відвідувачі приходять з реклами в Google чи Instagram'),
    ('The page answers their questions and shows the benefit', 'Історія, що веде кожного до пропозиції'),
    ('Form → lead in Telegram in a second', 'Форма → заявка в Telegram за секунду')])
STAGE_BOT = (LIVE, ('One bot, every channel', 'Один бот у всіх каналах'), [
    ('A client writes in Telegram, Instagram or on the site', 'Клієнт пише в Telegram, Instagram чи на сайті'),
    ('The bot answers from your prices and catalogue', 'Бот відповідає з ваших цін і каталогу'),
    ('Hot leads go to your manager with the full chat', 'Гарячі заявки йдуть менеджеру разом із розмовою')])


def scene_build(p):
    L = '<div class="nv"><b></b><span><i></i><i></i><i></i></span></div><div class="hh"><b>Bold <em>brand</em><br>website.</b><span class="cta"></span></div><div class="tl"><i></i><i></i><i></i></div>'
    return ('<div class="scn s-build" data-scene="build" aria-hidden="true"><span class="tag"><i></i>' + p.tx('span', 'Live build', 'Збираємо сайт') + '</span>'
            '<div class="bw"><div class="bar"><i></i><i></i><i></i><span></span></div>'
            f'<div class="lay l1">{L}</div><div class="lay l2">{L}</div><div class="lay l3">{L}</div></div>{CUR}'
            '<div class="stp">' + p.tx('span', 'Wireframe', 'Прототип') + p.tx('span', 'Design', 'Дизайн') + p.tx('span', 'Live site', 'Готовий сайт') + '</div></div>')


def scene_shop(p):
    return ('<div class="scn s-shop" data-scene="shop" aria-hidden="true"><span class="tag"><i></i>' + p.tx('span', 'Store · live', 'Магазин · наживо') + '</span>'
            f'<div class="grid2"><div class="prod"><div class="ph">{BAG}</div><div class="pi"><b>Hoodie 666</b>' + p.tx('span', '$129', '5 290 ₴') + '</div>' + p.tx('div', 'Add to cart', 'У кошик', attrs='class="add"') + '</div>'
            '<div class="side"><div class="cart">' + p.tx('span', 'Cart', 'Кошик') + '<b>2</b></div><div class="stk">' + p.tx('span', 'In stock', 'На складі') + '<b>12</b></div>'
            '<div class="ord">' + p.tx('span', 'Orders today', 'Замовлень сьогодні') + '<b>37</b></div></div></div>'
            f'<div class="toast"><i>TG</i><span>—</span><em></em></div>{PTR}</div>')


def scene_land(p):
    rail = '<b>Launch <em>faster.</em></b><i class="t"></i><i class="t2"></i><i class="c"></i><i class="h"></i><i class="t"></i><i class="t2"></i><i class="r"></i><i class="c"></i><i class="t"></i><i class="h"></i><i class="t2"></i><i class="c"></i>'
    return ('<div class="scn s-land" data-scene="land" aria-hidden="true"><span class="tag"><i></i>' + p.tx('span', 'Landing · today', 'Лендінг · сьогодні') + '</span>'
            f'<div class="phn"><div class="scr"><div class="rail">{rail}</div></div></div><div class="fn">'
            '<div>' + p.tx('span', 'Visitors from ads', 'Відвідувачі з реклами') + '<b>0</b></div><div>' + p.tx('span', 'Scrolled to the offer', 'Дійшли до пропозиції') + '<b>0</b></div>'
            '<div>' + p.tx('span', 'Leads in Telegram', 'Заявки в Telegram') + '<b>0</b></div><div class="cv">' + p.tx('span', 'Conversion', 'Конверсія') + '<b>0%</b></div></div></div>')


def scene_bot(p):
    return ('<div class="scn s-bot" data-scene="bot" aria-hidden="true"><span class="tag"><i></i>' + p.tx('span', 'AI bot · 24/7', 'AI-бот · 24/7') + '</span>'
            '<div class="ch"><span>Telegram</span><span>Instagram</span><span>WhatsApp</span>' + p.tx('span', 'Website', 'Сайт') + '</div><div class="ms"></div></div>')


STEPS = [(("Brief & research", "Бриф і аналіз"), ("A short call: goals, audience, competitors, what the site must achieve.", "Короткий дзвінок: цілі, аудиторія, конкуренти, що має робити сайт."), ("1–3 days", "1–3 дні")),
         (("Concept & design", "Концепція й дизайн"), ("Structure, copy and a unique design in Figma for desktop and mobile.", "Структура, тексти й унікальний дизайн у Figma для десктопа й мобільних."), ("1–2 weeks", "1–2 тижні")),
         (("Development", "Розробка"), ("Clean, fast code with animation, admin panel, forms and integrations.", "Чистий швидкий код з анімацією, адмінкою, формами й інтеграціями."), ("1–3 weeks", "1–3 тижні")),
         (("Launch & support", "Запуск і підтримка"), ("Domain, hosting, analytics, SEO basics — and 30 days of free fixes.", "Домен, хостинг, аналітика, базове SEO — і 30 днів безкоштовних правок."), ("+30 days", "+30 днів"))]


def websites(P, assemble):
    p = P('websites.html')
    main = p.hero(("Website development", "Створення сайтів"),
                  [("Turnkey", "Під ключ"), ("Unique design", "Унікальний дизайн"), ("Motion", "Анімація"), ("SEO-ready", "SEO з першого дня")],
                  ('<span class="l"><span class="mk">Website</span> development</span> <span class="l"><span class="ser">that sells and</span> stands out<span class="acc">.</span></span>',
                   '<span class="l"><span class="mk">Розробка</span> сайтів,</span> <span class="l"><span class="ser">які продають і</span> виділяються<span class="acc">.</span></span>'),
                  ("I make <b>turnkey websites for business</b>: design, development, launch. In a few seconds the client understands why you are better and leaves a request. And you change texts and photos yourself.",
                   "Проєктую й розробляю <b>сайти для бізнесу під ключ</b> — від першого ескізу до запуску: унікальний дизайн, плавна анімація, швидке завантаження й проста адмінка. Сайт, що виглядає преміально і приводить клієнтів."),
                  scene_build(p), [("90+", "PageSpeed score I build for", "бал PageSpeed, на який орієнтуюсь"), ("2–6", "weeks from brief to launch", "тижнів від брифу до запуску"),
                                   ("0", "templates — every design is unique", "шаблонів — кожен дизайн унікальний"), ("24 h", "and you know the exact price", "до вашої оцінки проєкту")],
                  cta2=('#included', 'What you get', 'Що ви отримаєте'), stage=STAGE_BUILD)
    main += p.cards(("Who it's for", "Для кого"), ('For those whose <span class="ser">website has to bring clients.</span>', 'Сайти для тих, <span class="ser">кого мають помітити.</span>'), [
        (("Companies & studios", "Компанії та студії"), ("The website shows your level at once, and clients haggle less over the price.", "Сайт, що відповідає рівню вашої роботи й показує його з першого екрана.")),
        (("Brands & products", "Бренди й продукти"), ("Brand sites with a story, motion and a clear path from interest to purchase.", "Сайти брендів з історією, моушеном і зрозумілим шляхом від інтересу до покупки.")),
        (("Service businesses", "Сфера послуг"), ("A clear offer, prices and a form that sends leads straight to your Telegram.", "Зрозуміла пропозиція, ціни й форма, яка надсилає заявки одразу у ваш Telegram."))], 1)
    main = main.replace('<section class="sec wrap">', '<section class="sec wrap" id="included">', 0)
    main += '<div id="included"></div>' + p.included(("What's included", "Що входить"), ('Everything for launch <span class="ser">in one project.</span>', 'Усе, що потрібно сучасному сайту — <span class="ser">в одному проєкті.</span>'), [
        (("Unique design in Figma", "Унікальний дизайн у Figma"), ("No templates: layout, type and visuals made for your brand.", "Без шаблонів: сітка, шрифти й візуал, створені під ваш бренд.")),
        (("Convenient on a phone", "Адаптив під усі екрани"), ("Desktop, tablet and mobile are designed, not just squeezed.", "Десктоп, планшет і мобільна версія продумані окремо, а не просто стиснуті.")),
        (("Animation & motion", "Анімація й моушен"), ("Smooth scroll effects that guide attention instead of distracting.", "Плавні ефекти на скролі, які ведуть увагу, а не відволікають.")),
        (("Fast loading, PageSpeed 90+", "Швидке завантаження, PageSpeed 90+"), ("Optimized images, clean code, no heavy builders.", "Оптимізовані зображення, чистий код, без важких конструкторів.")),
        (("SEO from day one", "SEO з першого дня"), ("Meta tags, sitemap, structured data and a fast, indexable site.", "Мета-теги, sitemap, структуровані дані й швидкий сайт, який добре індексується.")),
        (("Simple admin", "Проста адмінка"), ("WordPress, Shopify or a light custom admin — edit texts and photos yourself.", "WordPress, Shopify або легка власна адмінка — редагуєте тексти й фото самі.")),
        (("Forms & integrations", "Форми й інтеграції"), ("Leads to Telegram, email or CRM; Google Analytics and Meta Pixel.", "Заявки в Telegram, на пошту чи в CRM; Google Analytics і Meta Pixel.")),
        (("Launch & 30 days of support", "Запуск і 30 днів підтримки"), ("Domain, hosting, SSL — and free fixes during the first month.", "Домен, хостинг, SSL — і безкоштовні правки протягом першого місяця."))], 2)
    main += '<!-- shared:std --><!-- /shared:std -->'
    main += p.steps(('From a talk to launch <span class="ser">in four steps.</span>', 'Від ідеї до запуску <span class="ser">без хаосу.</span>'), STEPS, 3)
    main += p.reviews(['r8', 'r3', 'r5'], 4)
    main += p.pricing(('You know the price <span class="ser">before we start.</span>', 'Зрозумілі ціни <span class="ser">ще до старту.</span>'), [
        (("Landing page", "Лендінг"), ("$400", True), ("One page, one goal: leads from ads or a launch.", "Одна сторінка, одна ціль: заявки з реклами чи запуск."), [("Custom design", "Унікальний дизайн"), ("Scroll animation", "Анімація на скролі"), ("Leads → Telegram", "Заявки → Telegram")], False),
        (("Large animated website", "Креативний сайт"), ("$1,750", True), ("A bold multi-page site with motion that sets you apart.", "Сміливий багатосторінковий сайт з моушеном, що вирізняє вас."), [("5–10 pages", "5–10 сторінок"), ("Advanced GSAP motion", "Складна GSAP-анімація"), ("SEO + analytics", "SEO + аналітика"), ("Admin + training", "Адмінка + навчання")], True),
        (("Business website", "Сайт для бізнесу"), ("$950", True), ("A clear multi-page site for a company or service.", "Зрозумілий багатосторінковий сайт для компанії чи послуги."), [("Up to 7 pages", "До 7 сторінок"), ("Blog & SEO basics", "Блог і базове SEO"), ("Simple admin", "Проста адмінка")], False)],
        4, ("Starting prices. You get an exact quote within 24 hours after a short brief.", "Стартові ціни. Точну оцінку ви отримаєте протягом 24 годин після короткого брифу."))
    main += p.related(['immortality', 'monolit', 'ronin'], 5)
    main += p.faq(('What people ask <span class="ser">before ordering a website.</span>', 'Що питають <span class="ser">клієнти.</span>'), [
        (("How much does a website cost?", "Скільки коштує створення сайту?"), ("A landing page starts at $400, a business website at $950, a creative multi-page site with advanced animation at $1,750. The exact price depends on pages, features and content.", "Лендінг — від $400, сайт для бізнесу — від $950, креативний багатосторінковий сайт зі складною анімацією — від $1 750. Точна ціна залежить від кількості сторінок, функцій і контенту.")),
        (("How long does it take?", "Скільки часу займає розробка?"), ("A landing page takes 1–2 weeks, a multi-page site 3–6 weeks — including design, development and testing.", "Лендінг — 1–2 тижні, багатосторінковий сайт — 3–6 тижнів разом із дизайном, розробкою й тестуванням.")),
        (("WordPress or custom code?", "WordPress чи власний код?"), ("I choose for the task: custom code with a simple admin for maximum speed and design freedom, WordPress when you need plugins and a familiar admin, Shopify for stores.", "Обираю під задачу: власний код із простою адмінкою — для максимальної швидкості й свободи дизайну, WordPress — коли потрібні плагіни й звична адмінка, Shopify — для магазинів.")),
        (("Can I edit the site myself?", "Чи зможу я сам редагувати сайт?"), ("Yes. You get an admin panel and a short video guide; texts, photos and prices are edited without a developer.", "Так. Ви отримуєте адмінку й коротку відеоінструкцію — тексти, фото й ціни змінюєте без розробника.")),
        (("Do you write the texts?", "Ви пишете тексти?"), ("I help with structure and offer, and can prepare texts with you; product details and facts come from you.", "Допомагаю зі структурою й пропозицією і можу підготувати тексти разом з вами; деталі продукту й факти — від вас.")),
        (("Will the site be visible in Google?", "Чи буде сайт видно в Google?"), ("Every site gets technical SEO: speed, meta tags, sitemap, structured data and clean code. Promotion to the top needs content and time — I can advise on that.", "Кожен сайт отримує технічне SEO: швидкість, мета-теги, sitemap, структуровані дані й чистий код. Для виходу в топ потрібні контент і час — підкажу, з чого почати."))])
    main += p.reads(['cost', 'land', 'noleads'], 6)
    main += p.more(7) + p.endcta()
    return assemble(p, main), {'type': 'service', 'og': 'websites',
        'en': ('Website Development — Custom Websites for Business | Bilan Design', 'Custom website development: unique design, motion, PageSpeed 90+, SEO and a simple admin. Business websites from $950, landing pages from $400.'),
        'uk': ('Створення сайтів під ключ — розробка сайту для бізнесу | Bilan Design', 'Створення сайтів під ключ: унікальний дизайн, анімація, швидкість 90+, SEO й проста адмінка. Сайт для бізнесу від $950, лендінг від $400. Оцінка за 24 години.'),
        'name': ('Website development', 'Створення сайтів під ключ'), 'price': 450}


def store(P, assemble):
    p = P('online-store.html')
    main = p.hero(("Online stores", "Інтернет-магазини"),
                  [("WooCommerce", "WooCommerce"), ("Shopify", "Shopify"), ("Payments & delivery", "Оплата й доставка"), ("Order automation", "Автоматизація замовлень")],
                  ('<span class="l"><span class="mk">Online store</span> development</span> <span class="l"><span class="ser">that</span> sells 24/7<span class="acc">.</span></span>',
                   '<span class="l"><span class="mk">Розробка</span> інтернет-магазину,</span> <span class="l"><span class="ser">що</span> працює 24/7<span class="acc">.</span></span>'),
                  ("I build stores on <b>WooCommerce or Shopify</b> with payment, delivery and stock that updates itself. The buyer orders easily, and you don't copy orders by hand.",
                   "Швидкий і красивий магазин на <b>WooCommerce або Shopify</b> — з онлайн-оплатою, доставкою, сповіщеннями про замовлення й залишками, що оновлюються самі. Ви продаєте, магазин робить рутину."),
                  scene_shop(p), [("3–6", "weeks to launch", "тижнів до запуску"), ("24/7", "accepts orders without you", "приймає замовлення без вас"),
                                  ("0", "manual order copying", "ручного переписування замовлень"), ("90+", "PageSpeed on product pages", "PageSpeed на сторінках товарів")],
                  cta2=('#included', 'What you get', 'Що ви отримаєте'), stage=STAGE_SHOP)
    main += p.cards(("Who it's for", "Для кого"), ('For those who want <span class="ser">to sell more without chaos.</span>', 'Магазин для тих, <span class="ser">хто готовий рости.</span>'), [
        (("New brands", "Нові бренди"), ("A first store that looks like a brand, not a template.", "Запустіть перший магазин з виглядом, який запамʼятовують.")),
        (("Offline shops going online", "Офлайн-магазини, що виходять онлайн"), ("Your catalogue, prices and stock online — with delivery across Ukraine.", "Ваш каталог, ціни й залишки онлайн — з доставкою по всій Україні.")),
        (("Stores outgrowing a template", "Магазини, що переросли шаблон"), ("Faster pages, better design and automation instead of manual work.", "Швидші сторінки, кращий дизайн і автоматизація замість ручної роботи."))], 1)
    main += '<div id="included"></div>' + p.included(("What's included", "Що входить"), ('Ready to sell <span class="ser">from day one.</span>', 'Магазин, що працює <span class="ser">з першого дня.</span>'), [
        (("Catalogue & filters", "Каталог і фільтри"), ("Categories, search and filters that help find a product in seconds.", "Категорії, пошук і фільтри, щоб знайти товар за секунди.")),
        (("Product pages that sell", "Картки товарів, що продають"), ("Gallery, variants, reviews and a clear «buy» button on every screen.", "Галерея, варіанти, відгуки й помітна кнопка «купити» на кожному екрані.")),
        (("Cart & quick checkout", "Кошик і швидке оформлення"), ("Minimum fields, one page — fewer abandoned carts.", "Мінімум полів, одна сторінка — менше покинутих кошиків.")),
        (("Online payment", "Онлайн-оплата"), ("LiqPay, WayForPay, Monobank, Stripe — or payment on delivery.", "LiqPay, WayForPay, Monobank, Stripe — або оплата при отриманні.")),
        (("Delivery", "Доставка"), ("Nova Poshta, Ukrposhta or InPost: branches, tracking numbers, statuses.", "Нова пошта, Укрпошта чи InPost: відділення, ТТН, статуси.")),
        (("Order notifications", "Сповіщення про замовлення"), ("Every order instantly in your Telegram and email; status updates to the client.", "Кожне замовлення миттєво у вашому Telegram і на пошті; статуси — клієнту.")),
        (("Stock & admin", "Залишки й адмінка"), ("Products, prices and stock in a simple admin; import from Excel or 1C export.", "Товари, ціни й залишки у простій адмінці; імпорт з Excel чи вивантаження 1С.")),
        (("SEO & Google Shopping", "SEO та Google Shopping"), ("Optimized categories and products, feed for Google Merchant Center.", "Оптимізовані категорії й товари, фід для Google Merchant Center."))], 2)
    main += '<!-- shared:std --><!-- /shared:std -->'
    main += p.steps(('Launching a store <span class="ser">step by step.</span>', 'Запуск магазину <span class="ser">крок за кроком.</span>'), STEPS, 3)
    main += p.reviews(['r1', 'r3', 'r8'], 4)
    main += p.pricing(('Store prices <span class="ser">without surprises.</span>', 'Ціни на магазин <span class="ser">без сюрпризів.</span>'), [
        (("Store", "Магазин"), ("$1,100", True), ("A complete store ready to take orders.", "Повноцінний магазин на WooCommerce або Shopify."), [("Catalogue, cart, checkout", "Каталог, кошик, оформлення"), ("Payments & delivery", "Оплата й доставка"), ("Order alerts in Telegram", "Замовлення в Telegram")], False),
        (("Brand store", "Брендовий магазин"), ("$1,900", True), ("Custom design and motion, so people buy from you.", "Магазин з унікальним дизайном і моушеном, що продає бренд."), [("Unique design", "Унікальний дизайн"), ("Product storytelling & motion", "Сторітелінг і анімація товарів"), ("SEO + Google Shopping", "SEO + Google Shopping"), ("Order & stock automation", "Автоматизація замовлень і залишків")], True),
        (("Store care", "Супровід магазину"), ("$50", False), ("Updates, backups, small edits and monitoring every month.", "Оновлення, бекапи, дрібні правки й моніторинг щомісяця."), [("Updates & backups", "Оновлення й бекапи"), ("Small content edits", "Дрібні правки"), ("Monthly report", "Щомісячний звіт")], False)],
        4, ("Starting prices; care is per month. The exact quote depends on the number of products, integrations and design.", "Стартові ціни; супровід — за місяць. Точна вартість залежить від кількості товарів, інтеграцій і дизайну."))
    main = main.replace('<div class="pr">$50</div>', '<div class="pr">$50<small>/mo</small></div>')
    main += p.related(['akumori', 'nox', 'vectra'], 5)
    main += p.faq(('Questions <span class="ser">store owners ask.</span>', 'Що питають <span class="ser">власники магазинів.</span>'), [
        (("How much does an online store cost?", "Скільки коштує інтернет-магазин під ключ?"), ("A complete store starts at $1,100; a brand store with custom design and automation starts at $1,900. The price depends on the catalogue size, integrations and design.", "Повноцінний магазин — від $1 100, брендовий магазин з унікальним дизайном і автоматизацією — від $1 900. Ціна залежить від розміру каталогу, інтеграцій і дизайну.")),
        (("WooCommerce or Shopify?", "WooCommerce чи Shopify?"), ("WooCommerce has no monthly platform fee and works great with Ukrainian payment and delivery services. Shopify is faster to launch and easier to maintain, especially for selling abroad.", "WooCommerce не має щомісячної плати за платформу й добре працює з українськими сервісами оплати й доставки. Shopify швидше запускається і простіший у підтримці, особливо для продажів за кордон.")),
        (("Which payments can you connect?", "Які оплати можна підключити?"), ("LiqPay, WayForPay, Monobank acquiring, Stripe and PayPal for international sales, plus cash on delivery.", "LiqPay, WayForPay, еквайринг Monobank, Stripe і PayPal для продажів за кордон, а також оплату при отриманні.")),
        (("Do you connect Nova Poshta?", "Чи підключаєте Нову пошту?"), ("Yes: city and branch selection at checkout, tracking numbers and delivery statuses for the client.", "Так: вибір міста й відділення при оформленні, ТТН і статуси доставки для клієнта.")),
        (("Can you import my products?", "Чи можна перенести мої товари?"), ("Yes — from Excel/CSV, another platform or a 1C export. Photos and descriptions are moved too.", "Так — з Excel/CSV, іншої платформи чи вивантаження 1С. Фото й описи теж переносяться.")),
        (("How long does it take to launch?", "Скільки часу займає запуск?"), ("Usually 3–6 weeks depending on the catalogue, design and integrations.", "Зазвичай 3–6 тижнів залежно від каталогу, дизайну й інтеграцій."))])
    main += p.reads(['shopcost', 'plat', 'auto'], 6)
    main += p.more(7) + p.endcta()
    return assemble(p, main), {'type': 'service', 'og': 'store',
        'en': ('Online Store Development — WooCommerce & Shopify | Bilan Design', 'Turnkey online store on WooCommerce or Shopify: custom design, online payment, delivery, order notifications and stock automation. From $1,100.'),
        'uk': ('Інтернет-магазин під ключ — створення на WooCommerce і Shopify | Bilan Design', 'Створення інтернет-магазину під ключ на WooCommerce чи Shopify: дизайн, онлайн-оплата, Нова пошта, сповіщення в Telegram і автоматизація залишків. Від $1 100.'),
        'name': ('Online store development', 'Створення інтернет-магазину'), 'price': 1400}


def landing(P, assemble):
    p = P('landing-page.html')
    main = p.hero(("Landing pages", "Лендінги"),
                  [("One goal", "Одна ціль"), ("For ads", "Під рекламу"), ("1–2 weeks", "1–2 тижні"), ("Leads → Telegram", "Заявки → Telegram")],
                  ('<span class="l"><span class="mk">Landing page</span> design</span> <span class="l"><span class="ser">that turns ads</span> into leads<span class="acc">.</span></span>',
                   '<span class="l"><span class="mk">Дизайн</span> лендінгу,</span> <span class="l"><span class="ser">який перетворює рекламу</span> на заявки<span class="acc">.</span></span>'),
                  ("A one-page website with <b>one goal</b>: a person from the ad leaves a request. A strong offer, a clear structure, and the client's contact is in your Telegram at once.",
                   "Односторінковий сайт з <b>однією чіткою ціллю</b>: сильна пропозиція, історія, що веде до кнопки, і форма, яка надсилає заявки у ваш Telegram — готовий під рекламу в Google і Meta."),
                  scene_land(p), [("$400", "starting price", "стартова ціна"), ("1–2", "weeks to launch", "тижні до запуску"),
                                  ("1", "goal — every block leads to it", "ціль — кожен блок веде до неї"), ("90+", "PageSpeed, so you don't pay for those who didn't wait", "PageSpeed — дешевша реклама")],
                  cta2=('#included', 'What you get', 'Що ви отримаєте'), stage=STAGE_LAND)
    main += p.cards(("Who it's for", "Для кого"), ('When you need <span class="ser">leads now.</span>', 'Коли результат потрібен <span class="ser">швидко.</span>'), [
        (("Ad campaigns", "Рекламні кампанії"), ("A page built for one offer converts better than a home page.", "Сторінка під одну пропозицію конвертує краще, ніж головна сайту.")),
        (("Product launches", "Запуски продуктів"), ("Show the product, its benefits and collect pre-orders before launch.", "Покажіть продукт, переваги й зберіть передзамовлення ще до старту.")),
        (("Experts, courses & events", "Експерти, курси й події"), ("Registration, payment or booking a consultation in a few taps.", "Реєстрація, оплата чи запис на консультацію в кілька дотиків."))], 1)
    main += '<div id="included"></div>' + p.included(("What's included", "Що входить"), ('What’s in a landing page <span class="ser">that brings leads.</span>', 'Лендінг, що <span class="ser">робить свою роботу.</span>'), [
        (("Offer & structure", "Пропозиція й структура"), ("We define the main offer and the order of blocks that leads to action.", "Визначаємо головну пропозицію й порядок блоків, що веде до дії.")),
        (("Help with copy", "Допомога з текстами"), ("Short, clear texts about benefits — not about «quality and reliability».", "Короткі зрозумілі тексти про вигоди, а не про «якість і надійність».")),
        (("Unique design", "Унікальний дизайн"), ("A look that stands out among competitors' ads.", "Вигляд, що вирізняється серед реклами конкурентів.")),
        (("Scroll animation", "Анімація на скролі"), ("Motion that keeps attention down to the form.", "Моушен, що тримає увагу аж до форми.")),
        (("Lead form → Telegram/CRM", "Форма → Telegram/CRM"), ("Leads arrive instantly; nothing gets lost in the inbox.", "Заявки приходять миттєво, нічого не губиться в пошті.")),
        (("Analytics & pixels", "Аналітика й пікселі"), ("Google Analytics 4, Meta Pixel and conversion goals set up.", "Налаштовані Google Analytics 4, Meta Pixel і цілі конверсій.")),
        (("Speed 90+", "Швидкість 90+"), ("A fast page costs less per click and loses fewer visitors.", "Швидка сторінка дешевша за клік і втрачає менше відвідувачів.")),
        (("Easy to test", "Легко тестувати"), ("Blocks you can swap to test offers and headlines.", "Блоки, які легко міняти, щоб тестувати пропозиції й заголовки."))], 2)
    main += '<!-- shared:std --><!-- /shared:std -->'
    main += p.steps(('Launch in <span class="ser">two weeks.</span>', 'Запуск <span class="ser">за два тижні.</span>'), [
        (("Brief", "Бриф"), ("Offer, audience, ads and the action we want.", "Пропозиція, аудиторія, реклама й дія, яку чекаємо."), ("1 day", "1 день")),
        (("Structure & copy", "Структура й тексти"), ("Blocks, headlines and the path to the form.", "Блоки, заголовки й шлях до форми."), ("2–3 days", "2–3 дні")),
        (("Design & code", "Дизайн і код"), ("Design, animation, form and analytics.", "Дизайн, анімація, форма й аналітика."), ("5–8 days", "5–8 днів")),
        (("Launch", "Запуск"), ("Domain, tests, pixels — ready for ads.", "Домен, тести, пікселі — готово до реклами."), ("1 day", "1 день"))], 3)
    main += p.reviews(['r8', 'r5', 'r9'], 4)
    main += p.pricing(('A landing page <span class="ser">for any budget.</span>', 'Лендінг <span class="ser">під будь-який бюджет.</span>'), [
        (("Launch", "Launch"), ("$400", True), ("A clean, fast landing page for one offer.", "Чистий швидкий лендінг під одну пропозицію."), [("Custom design", "Унікальний дизайн"), ("Form → Telegram", "Форма → Telegram"), ("Basic SEO & analytics", "Базове SEO й аналітика")], False),
        (("Signature landing", "Преміум-лендінг"), ("$700", True), ("A bold landing page with advanced motion for launches.", "Сміливий лендінг зі складною анімацією для запусків."), [("Advanced GSAP motion", "Складна GSAP-анімація"), ("Copy help", "Допомога з текстами"), ("Pixels & conversion goals", "Пікселі й цілі конверсій"), ("2 language versions", "2 мовні версії")], True),
        (("+ AI assistant", "+ AI-асистент"), ("$280", True), ("A chat that answers questions and collects leads 24/7.", "Чат, що відповідає на питання й збирає заявки 24/7."), [("Trained on your FAQ", "Навчений на вашому FAQ"), ("Site + Telegram", "Сайт + Telegram"), ("Leads to CRM", "Заявки в CRM")], False)],
        4, ("Starting prices. The exact quote comes within 24 hours after a short brief.", "Стартові ціни. Точну оцінку отримаєте протягом 24 годин після брифу."))
    main += p.related(['nox', 'vectra', 'graffiton'], 5)
    main += p.faq(('Questions <span class="ser">about landing pages.</span>', 'Питання <span class="ser">про лендінги.</span>'), [
        (("How much does a landing page cost?", "Скільки коштує лендінг під ключ?"), ("From $400 for a clean, fast landing page; from $700 for a premium one with advanced animation and copy help.", "Від $400 за чистий швидкий лендінг; від $700 — преміум-лендінг зі складною анімацією й допомогою з текстами.")),
        (("Landing page or full website?", "Лендінг чи повноцінний сайт?"), ("A landing page is best for one offer and paid traffic. If you have many services, need a blog or SEO traffic, a multi-page website works better.", "Лендінг найкращий для однієї пропозиції й платного трафіку. Якщо у вас багато послуг або потрібен блог і SEO-трафік — краще багатосторінковий сайт.")),
        (("How fast can you launch?", "Як швидко можна запустити?"), ("Usually in 1–2 weeks; express launch is possible by agreement.", "Зазвичай за 1–2 тижні; експрес-запуск можливий за домовленістю.")),
        (("Will it work with Google and Meta ads?", "Чи підійде під рекламу в Google і Meta?"), ("Yes — I set up Google Analytics 4, Meta Pixel and conversion goals so your ads can optimize for leads.", "Так — налаштовую Google Analytics 4, Meta Pixel і цілі конверсій, щоб реклама оптимізувалась під заявки.")),
        (("Where do leads go?", "Куди приходять заявки?"), ("To your Telegram, email, Google Sheets or CRM — instantly and without manual copying.", "У ваш Telegram, на пошту, в Google Sheets чи CRM — миттєво й без ручного копіювання.")),
        (("Can I change texts later?", "Чи можна потім змінити тексти?"), ("Yes, through a simple admin or I'll update them for you within the support plan.", "Так, через просту адмінку — або я оновлю їх у межах супроводу."))])
    main += p.reads(['land', 'cost', 'noleads'], 6)
    main += p.more(7) + p.endcta()
    return assemble(p, main), {'type': 'service', 'og': 'landing',
        'en': ('Landing Page Design & Development — From $400 | Bilan Design', 'Landing page design and development for ads and launches: strong offer, scroll animation, lead form to Telegram, analytics and PageSpeed 90+. From $400, 1–2 weeks.'),
        'uk': ('Лендінг під ключ — створення landing page від $400 | Bilan Design', 'Створення лендінгу під ключ для реклами й запусків: сильна пропозиція, анімація, форма з заявками в Telegram, аналітика й швидкість 90+. Від $400, за 1–2 тижні.'),
        'name': ('Landing page development', 'Створення лендінгу'), 'price': 450}


def chatbots(P, assemble):
    p = P('chatbots.html')
    main = p.hero(("Chatbots for business", "Чат-боти для бізнесу"),
                  [("AI chatbots", "AI чат-боти"), ("Telegram", "Telegram"), ("Instagram", "Instagram"), ("WhatsApp · Viber · Website", "WhatsApp · Viber · Сайт")],
                  ('<span class="l"><span class="mk">AI chatbots</span> <span class="ser">for business</span></span> <span class="l"><span class="ser">that</span> reply in seconds<span class="acc">.</span></span>',
                   '<span class="l"><span class="mk">AI чат-боти</span> <span class="ser">для бізнесу,</span></span> <span class="l"><span class="ser">які відповідають</span> за лічені секунди<span class="acc">.</span></span>'),
                  ("The chatbot knows <b>your prices, catalogue and common questions</b> and answers in Telegram, Instagram, WhatsApp, Viber and on your site. The client doesn't wait, and those ready to buy go straight to a manager.",
                   "Чат-бот, навчений на <b>ваших цінах, каталозі й FAQ</b>, відповідає клієнтам у Telegram, Instagram, WhatsApp, Viber і на сайті — вдень і вночі, а гарячі заявки передає менеджеру."),
                  scene_bot(p), [("24/7", "replies with no days off", "відповіді без вихідних"), ("~2 s", "to answer a typical question", "на відповідь на типове питання"),
                                 ("4+", "channels in one bot", "канали в одному боті"), ("1–2", "weeks to launch", "тижні до запуску")],
                  cta2=('#included', 'What you get', 'Що ви отримаєте'), stage=STAGE_BOT)
    main += p.cards(("What bots do", "Що роблять боти"), ('What a bot can <span class="ser">do for you.</span>', 'Один бот — <span class="ser">багато задач.</span>'), [
        (("Sales bot", "Бот продажів"), ("Picks products, answers about price and stock, sends a payment link.", "Підбирає товари, відповідає про ціну й наявність, надсилає посилання на оплату.")),
        (("Support bot", "Бот підтримки"), ("Order status, delivery, returns and warranty — without waiting for a manager.", "Статус замовлення, доставка, повернення й гарантія — без очікування менеджера.")),
        (("Booking bot", "Бот запису"), ("Shows free slots and books clients straight into your calendar.", "Показує вільний час і записує клієнтів одразу у ваш календар.")),
        (("Lead qualification", "Кваліфікація заявок"), ("Asks the right questions and sends only ready-to-buy leads to sales.", "Ставить потрібні питання й передає у відділ продажів лише готових купувати.")),
        (("Comment & DM replies", "Відповіді в коментарях і директі"), ("Answers «price?» under posts and moves the conversation to DMs.", "Відповідає на «ціна?» під постами й переводить розмову в директ.")),
        (("Internal assistant", "Внутрішній асистент"), ("Answers your team from company docs, prices and instructions.", "Відповідає команді з документів, прайсів та інструкцій компанії."))], 1)
    main += '<div id="included"></div>' + p.included(("What's included", "Що входить"), ('A bot that sounds like <span class="ser">your best manager.</span>', 'Бот, що звучить як <span class="ser">ваш найкращий менеджер.</span>'), [
        (("Trained on your data", "Навчання на ваших даних"), ("Prices, catalogue, delivery terms, FAQ — the bot answers only from them.", "Ціни, каталог, умови доставки, FAQ — бот відповідає лише з них.")),
        (("All key channels", "Усі основні канали"), ("Telegram, Instagram, WhatsApp, Viber and a website widget.", "Telegram, Instagram, WhatsApp, Viber і віджет на сайт.")),
        (("Hand-off to a human", "Передача людині"), ("Complex or hot cases go to a manager with the full conversation.", "Складні чи гарячі запити йдуть менеджеру разом з усією розмовою.")),
        (("CRM & Google Sheets", "CRM і Google Sheets"), ("Every lead and order is saved automatically.", "Кожна заявка й замовлення зберігаються автоматично.")),
        (("Any language", "Будь-яка мова"), ("Ukrainian, English, Polish and more — the bot replies in the client's language.", "Українська, англійська, польська та інші — бот відповідає мовою клієнта.")),
        (("Your brand voice", "Голос вашого бренду"), ("Tone, phrases and rules tuned to sound like your team.", "Тон, фрази й правила налаштовані під вашу команду.")),
        (("Conversation analytics", "Аналітика розмов"), ("What clients ask most and where they drop — to improve sales.", "Що клієнти питають найчастіше й де відпадають — щоб покращувати продажі.")),
        (("Safe by design", "Безпека"), ("Clear limits: no promises outside your rules, sensitive actions approved by a person.", "Чіткі межі: жодних обіцянок поза вашими правилами, чутливі дії погоджує людина."))], 2)
    main += p.steps(('From idea to a working bot <span class="ser">in 1–2 weeks.</span>', 'Від ідеї до робочого бота <span class="ser">за 1–2 тижні.</span>'), [
        (("Audit of questions", "Аналіз питань"), ("We collect the questions clients ask most and what the bot must do.", "Збираємо питання, які клієнти ставлять найчастіше, і що має робити бот."), ("1–2 days", "1–2 дні")),
        (("Knowledge & scenarios", "База знань і сценарії"), ("Prices, catalogue and rules become the bot's knowledge base.", "Ціни, каталог і правила стають базою знань бота."), ("2–4 days", "2–4 дні")),
        (("Build & connect", "Розробка й підключення"), ("Channels, CRM, notifications and hand-off to managers.", "Канали, CRM, сповіщення й передача менеджерам."), ("3–7 days", "3–7 днів")),
        (("Test & improve", "Тест і покращення"), ("Real conversations, fixes and monthly tuning.", "Реальні розмови, виправлення й щомісячне налаштування."), ("ongoing", "постійно"))], 3)
    main += p.reviews(['r10', 'r3', 'r6'], 4)
    main += p.pricing(('Chatbot prices <span class="ser">that pay back.</span>', 'Ціни на чат-боти, <span class="ser">що окупаються.</span>'), [
        (("FAQ bot", "FAQ-бот"), ("$280", True), ("Answers typical questions in one channel.", "Відповідає на типові питання в одному каналі."), [("1 channel", "1 канал"), ("Trained on your FAQ", "Навчений на вашому FAQ"), ("Leads to Telegram", "Заявки в Telegram")], False),
        (("AI sales bot", "AI-бот продажів"), ("$550", True), ("Sells, consults and collects orders in several channels.", "Продає, консультує й приймає замовлення в кількох каналах."), [("2–4 channels", "2–4 канали"), ("Catalogue & prices", "Каталог і ціни"), ("CRM / Google Sheets", "CRM / Google Sheets"), ("Hand-off to a manager", "Передача менеджеру")], True),
        (("AI agent", "AI-агент"), ("$700", True), ("Acts in your systems: bookings, orders, invoices.", "Діє у ваших системах: записи, замовлення, рахунки."), [("Connected to your tools", "Підключений до ваших сервісів"), ("Custom scenarios", "Власні сценарії"), ("Monthly tuning", "Щомісячне налаштування")], False)],
        4, ("Starting prices. AI model and platform fees are paid directly — usually $10–40 a month for a small business.", "Стартові ціни. Оплата AI-моделі й платформи — напряму, для малого бізнесу зазвичай $10–40 на місяць."))
    main += p.faq(('Questions <span class="ser">about chatbots.</span>', 'Питання <span class="ser">про чат-боти.</span>'), [
        (("How much does a chatbot cost?", "Скільки коштує чат-бот для бізнесу?"), ("A FAQ bot starts at $280, an AI sales bot for several channels at $550, an AI agent connected to your systems at $700. AI model fees are usually $10–40 a month.", "FAQ-бот — від $280, AI-бот продажів для кількох каналів — від $550, AI-агент, підключений до ваших систем, — від $700. Оплата AI-моделі зазвичай $10–40 на місяць.")),
        (("Which messengers are supported?", "Які месенджери підтримуються?"), ("Telegram, Instagram, WhatsApp, Viber, Facebook Messenger and a chat widget on your website.", "Telegram, Instagram, WhatsApp, Viber, Facebook Messenger і чат-віджет на вашому сайті.")),
        (("Will it answer like a human?", "Чи відповідатиме бот як людина?"), ("It understands free text and replies naturally in your brand voice — but it never pretends to be a person if asked.", "Він розуміє вільний текст і відповідає природно, голосом вашого бренду, але не вдає людину, якщо його про це питають.")),
        (("What if the bot doesn't know the answer?", "А якщо бот не знає відповіді?"), ("It doesn't invent: it says it will clarify and passes the conversation to a manager with full context.", "Він не вигадує: каже, що уточнить, і передає розмову менеджеру з усім контекстом.")),
        (("Chatbot or AI agent — what's the difference?", "Чат-бот чи AI-агент — у чому різниця?"), ("A chatbot answers questions; an AI agent also acts — checks stock, creates orders, books calls, updates CRM.", "Чат-бот відповідає на питання; AI-агент ще й діє — перевіряє наявність, створює замовлення, записує на дзвінок, оновлює CRM.")),
        (("How long does it take?", "Скільки часу займає запуск?"), ("A FAQ bot takes a few days; an AI sales bot or agent takes 1–2 weeks including testing.", "FAQ-бот — кілька днів; AI-бот продажів чи агент — 1–2 тижні разом із тестуванням."))])
    main += p.reads(['bot', 'tgcost', 'leads', 'auto'], 5)
    main += p.more(6) + p.endcta()
    return assemble(p, main), {'type': 'service', 'og': 'chatbots',
        'en': ('AI Chatbots for Business — Telegram, Instagram, WhatsApp | Bilan Design', 'AI chatbots for business in Telegram, Instagram, WhatsApp, Viber and on your website: sales, support, booking and lead qualification 24/7. From $280.'),
        'uk': ('Чат-боти для бізнесу з AI — Telegram, Instagram, WhatsApp | Bilan Design', 'Створення чат-ботів для бізнесу з AI в Telegram, Instagram, WhatsApp, Viber і на сайті: продажі, підтримка, запис і кваліфікація заявок 24/7. Від $280.'),
        'name': ('AI chatbot development', 'Створення чат-ботів для бізнесу'), 'price': 350}


def telegram(P, assemble):
    p = P('telegram-bot.html')
    main = p.hero(("Telegram bots", "Telegram-боти"),
                  [("Turnkey Telegram bot", "Бот під ключ"), ("Bookings", "Запис клієнтів"), ("Payments in chat", "Оплата в чаті"), ("Requests on your phone", "Заявки на телефон")],
                  ('<span class="l"><span class="mk">Telegram bot</span> for business</span> <span class="l"><span class="ser">that takes</span> orders for you<span class="acc">.</span></span>',
                   '<span class="l"><span class="mk">Telegram-бот</span> для бізнесу,</span> <span class="l"><span class="ser">який приймає</span> замовлення за вас<span class="acc">.</span></span>'),
                  ("I build <b>custom Telegram bots</b>: they answer questions, book clients, take payments and send every request to you. The client doesn't install anything: Telegram is already on their phone.",
                   "Роблю <b>Telegram-ботів на замовлення</b>: бот відповідає на питання, записує клієнтів, приймає оплату й одразу передає вам кожну заявку. Клієнту нічого не треба встановлювати, адже Telegram у нього вже є."),
                  scene_bot(p), [("$280", "starting price of a bot", "ціна простого бота, від"), ("1–2", "weeks from talk to launch", "тижні від розмови до запуску"),
                                 ("24/7", "the bot is on duty, nights included", "бот на зв’язку, навіть уночі"), ("0", "requests lost in the chats", "заявок, загублених у чатах")],
                  cta2=('#included', "What's in the price", 'Що входить у ціну'), stage=(LIVE, ('From the first message to a paid order', 'Від першого повідомлення до оплати'), [
                      ('A client opens the bot from your site, ads or a QR code', 'Клієнт відкриває бота із сайту, реклами або за QR-кодом'),
                      ('Picks a service or product and pays in the chat', 'Обирає послугу чи товар і платить просто в чаті'),
                      ('You get the order with the contact and the details', 'Ви отримуєте замовлення з контактом і всіма деталями')]))
    main += p.cards(("What the bot takes over", "Що бот бере на себе"), ('Which <span class="nb">Telegram bot</span> <span class="ser">do you need?</span>', 'Який <span class="nb">Telegram-бот</span> <span class="ser">потрібен саме вам?</span>'), [
        (("Booking bot for clients", "Бот для запису клієнтів"), ("Salon, clinic, car service, tutor. The bot shows free time, books the visit and reminds about it, so fewer people forget to come.", "Для салону, клініки, СТО чи репетитора. Показує вільний час, записує й нагадує про візит, тож клієнти рідше забувають прийти.")),
        (("Shop bot", "Бот-магазин"), ("Catalogue, cart, payment and delivery inside Telegram. Handy if your buyers already write to you there.", "Каталог, кошик, оплата й доставка просто в Telegram. Зручно, якщо покупці й так пишуть вам туди.")),
        (("Bot for requests", "Бот для заявок"), ("Asks two or three questions, takes the phone number and sends a ready request to you or the manager.", "Ставить два-три запитання, бере номер телефону й передає готову заявку вам або менеджеру.")),
        (("AI consultant bot", "AI-консультант"), ("Understands questions in the client's own words and answers from your prices and terms.", "Розуміє запитання, написані звичайною мовою, і відповідає за вашими цінами й умовами.")),
        (("Bot for courses and paid access", "Бот для курсів і платного доступу"), ("Checks the payment and gives access or the lesson at once. You don't send anything by hand.", "Перевіряє оплату й одразу відкриває доступ або надсилає урок. Вручну нічого відправляти не треба.")),
        (("Alerts for you and the team", "Сповіщення для вас і команди"), ("New orders, payments, low stock and a daily summary come to one working chat.", "Нові замовлення, оплати, залишки на складі й підсумок дня приходять в один робочий чат."))], 1)
    main += p.cards(("Already working", "Уже працює"), ('Bots I have <span class="ser">already built.</span>', 'Боти, які я <span class="ser">вже зробив.</span>'), [
        (("Online school: lessons after payment", "Онлайн-школа: уроки після оплати"), ('The student pays, and the bot sends the first lesson at once, then a new one every day. <a class="link" href="automation.html#case-school">See the case</a>', 'Учень оплачує курс, і бот одразу надсилає перший урок, а далі щодня новий. <a class="link" href="automation.html#case-school">Подивитися кейс</a>')),
        (("Online store: carts in Telegram", "Інтернет-магазин: кошики в Telegram"), ('As soon as a buyer fills the cart, the whole list of goods comes to the owner in Telegram. <a class="link" href="automation.html#case-store">See how it works</a>', 'Щойно покупець збирає кошик, увесь список товарів приходить власнику в Telegram. <a class="link" href="automation.html#case-store">Подивитися, як це працює</a>')),
        (("AI assistant: answers at night", "AI-асистент: відповіді вночі"), ('ChatGPT inside a Telegram bot answers in seconds, even at 3 a.m. <a class="link" href="automation.html#case-assistant">Open the case</a>', 'ChatGPT усередині Telegram-бота відповідає за кілька секунд навіть о третій ночі. <a class="link" href="automation.html#case-assistant">Відкрити кейс</a>'))], 2)
    main += '<div id="included"></div>' + p.included(("What's included", "Що входить"), ('A bot you can use <span class="ser">from day one.</span>', 'Бот, готовий до роботи <span class="ser">з першого дня.</span>'), [
        (("Dialogue script", "Сценарій розмови"), ("I write the questions, buttons and answers so that the client gets to the order quickly.", "Продумую запитання, кнопки й відповіді так, щоб клієнт швидко дійшов до замовлення.")),
        (("Payment in the bot", "Оплата в боті"), ("I connect a payment service that suits your business.", "Підключаю платіжний сервіс, який підходить вашому бізнесу.")),
        (("Requests where you need them", "Заявки туди, де вам зручно"), ("Your personal chat, the team group, Google Sheets or CRM.", "В особистий чат, групу команди, Google Таблиці або CRM.")),
        (("Calendar and reminders", "Календар і нагадування"), ("Bookings go to your calendar, and the bot reminds the client about the visit.", "Записи потрапляють у ваш календар, а клієнт отримує нагадування про візит.")),
        (("A live person when needed", "Жива людина, коли треба"), ("The bot calls the manager if the question is not standard.", "Якщо запитання нетипове, бот кличе менеджера.")),
        (("Launch and instructions", "Запуск та інструкція"), ("I set up the bot, test it with you and show how to change texts and prices.", "Запускаю бота, перевіряємо його разом, показую, як змінювати тексти й ціни."))], 3)
    main += p.steps(('How the bot <span class="ser">gets made.</span>', 'Як створюємо <span class="ser">Telegram-бота.</span>'), [
        (("We talk about the task", "Обговорюємо задачу"), ("What clients ask, what takes your time and what the bot should do.", "Що питають клієнти, що забирає ваш час і що має робити бот."), ("1 day", "1 день")),
        (("I draw the script", "Складаю сценарій"), ("You see the whole conversation before development and make edits.", "Ви бачите всю розмову ще до розробки й вносите правки."), ("2–3 days", "2–3 дні")),
        (("I build and connect", "Розробляю й підключаю"), ("Buttons, payment, calendar, spreadsheet or CRM.", "Кнопки, оплата, календар, таблиця або CRM."), ("3–7 days", "3–7 днів")),
        (("We test and launch", "Перевіряємо й запускаємо"), ("We go through all the options together, then the bot meets real clients.", "Разом проходимо всі варіанти, і бот починає працювати з клієнтами."), ("1–2 days", "1–2 дні"))], 4)
    main += p.reviews(['r10', 'r3', 'r6'], 4)
    main += p.pricing(('How much a Telegram bot <span class="ser">costs.</span>', 'Скільки коштує <span class="ser">Telegram-бот.</span>'), [
        (("Simple bot", "Простий бот"), ("$280", True), ("Answers common questions and collects requests.", "Відповідає на часті питання й збирає заявки."), [("Menu and buttons", "Меню й кнопки"), ("Answers to common questions", "Відповіді на часті питання"), ("Requests to your Telegram", "Заявки у ваш Telegram")], False),
        (("Bot for sales and bookings", "Бот для продажів і запису"), ("$550", True), ("Leads the client to the payment or a booked visit.", "Доводить клієнта до оплати або запису."), [("Catalogue or service list", "Каталог або перелік послуг"), ("Payment or booking", "Оплата або запис"), ("Client reminders", "Нагадування клієнтам"), ("Google Sheets or CRM", "Google Таблиці або CRM")], True),
        (("Bot with an AI agent", "Бот з AI-агентом"), ("$700", True), ("Talks freely and does things in your services.", "Вільно спілкується й виконує дії у ваших сервісах."), [("Understands plain language", "Розуміє звичайну мову"), ("Knows your prices and terms", "Знає ваші ціни й умови"), ("Creates orders and bookings", "Створює замовлення й записи")], False)],
        5, ("Prices are starting ones. I name the exact amount within 24 hours after we talk. Services such as AI or hosting are paid separately, directly to them.", "Це стартові ціни. Точну суму назву за 24 години після розмови. Сторонні сервіси, як-от AI чи хостинг, ви оплачуєте окремо й напряму."))
    main += p.faq(('Questions about <span class="ser">Telegram bots.</span>', 'Що питають <span class="ser">про Telegram-ботів.</span>'), [
        (("How much does a custom Telegram bot cost?", "Скільки коштує Telegram-бот на замовлення?"), ("A simple bot with answers and requests costs from $280, a bot with payment or booking from $550, a bot with an AI agent from $700. The price depends on the script and the services we connect.", "Простий бот із відповідями й заявками коштує від $280, бот з оплатою або записом від $550, бот з AI-агентом від $700. Ціна залежить від сценарію та сервісів, які треба підключити.")),
        (("How long does it take to make a bot?", "За скільки часу можна зробити бота?"), ("A simple bot takes about a week, a bot with payment, booking or AI up to two weeks.", "Простий бот — приблизно за тиждень, бот з оплатою, записом або AI — до двох тижнів.")),
        (("Isn't it cheaper to make a bot in a free builder?", "Чи не простіше зробити бота в безкоштовному конструкторі?"), ("For a menu with a few buttons a builder is enough. If you need payment, booking, a link to a spreadsheet or CRM, or AI, a custom bot is more convenient and doesn't depend on the builder's limits.", "Для меню з кількома кнопками конструктора вистачить. Якщо ж потрібні оплата, запис, зв’язок із таблицею чи CRM або AI, зручніше зробити бота під себе: він не залежить від обмежень конструктора.")),
        (("Can the bot take payments?", "Чи може бот приймати оплату?"), ("Yes. The client pays by card right from the chat, and you see the paid order at once. We choose the payment service for your type of business.", "Так. Клієнт платить карткою просто з чату, а ви одразу бачите оплачене замовлення. Платіжний сервіс підбираємо під ваш бізнес.")),
        (("Will I be able to change texts and prices?", "Чи зможу я сам змінювати тексти й ціни?"), ("Yes. Texts and prices can be kept in a Google Sheet, so you change a line there and the bot answers in the new way.", "Так. Тексти й ціни можна тримати в Google Таблиці: змінюєте рядок, і бот відповідає вже по-новому.")),
        (("Do I need a website if I have a bot?", "Чи потрібен сайт, якщо є бот?"), ("A bot serves those who already know you. New clients search in Google, so a website and a bot work best together: the site brings people, the bot takes the order.", "Бот обслуговує тих, хто про вас уже знає. Нові клієнти шукають у Google, тому найкраще працюють разом: сайт приводить людей, а бот приймає замовлення."))])
    main += p.reads(['tgcost', 'bot', 'auto'], 6)
    main += p.more(7) + p.endcta()
    return assemble(p, main), {'type': 'service', 'og': 'chatbots',
        'en': ('Telegram Bot Development for Business — Price | Bilan Design', 'Custom Telegram bots for business: bookings, payments, orders and answers 24/7. Real cases, clear prices from $280, launch in 1–2 weeks.'),
        'uk': ('Telegram-бот для бізнесу на замовлення: розробка й ціна | Bilan Design', 'Розробка Telegram-ботів для бізнесу: запис клієнтів, оплата, заявки й відповіді 24/7. Приклади робіт, ціна від $280, запуск за 1–2 тижні.'),
        'name': ('Telegram bot development', 'Розробка Telegram-ботів'), 'price': 280}


def lutsk(P, assemble):
    p = P('websites-lutsk.html')
    main = p.hero(("Websites in Lutsk", "Створення сайтів у Луцьку"),
                  [("Lutsk and Volyn", "Луцьк і Волинь"), ("Business website", "Сайт для бізнесу"), ("Online store in Lutsk", "Інтернет-магазин"), ("Fixed price", "Ціна відома наперед")],
                  ('<span class="l"><span class="mk">Website</span> development</span> <span class="l"><span class="ser">in Lutsk</span> and Volyn<span class="acc">.</span></span>',
                   '<span class="l"><span class="mk">Створення</span> сайтів</span> <span class="l"><span class="ser">у Луцьку</span> та на Волині<span class="acc">.</span></span>'),
                  ("My name is Valentyn, I live in Volyn and make <b>turnkey websites for local business</b>. You talk directly to the person who designs and builds the site, without managers in between.",
                   "Мене звати Валентин, я живу на Волині й роблю <b>сайти під ключ для місцевого бізнесу</b>. Ви спілкуєтеся напряму з тим, хто малює й розробляє сайт, без менеджерів-посередників."),
                  scene_build(p), [("$400", "price of a landing page, from", "ціна лендінгу, від"), ("1–6", "weeks, depending on the site", "тижнів, залежно від сайту"),
                                   ("5.0", "rating from clients on Freelancehunt", "оцінка від клієнтів на Freelancehunt"), ("90+", "Google PageSpeed, guaranteed", "Google PageSpeed, гарантовано")],
                  cta2=('#included', "What's in the price", 'Що входить у ціну'), stage=STAGE_BUILD)
    main += p.cards(("For local business", "Для місцевого бізнесу"), ('Who needs a website <span class="ser">in Lutsk.</span>', 'Кому в Луцьку <span class="ser">потрібен сайт.</span>'), [
        (("Services", "Послуги"), ("Repairs, beauty, medicine, car service. People look for you in Google and choose the one whose prices and work they can see.", "Ремонт, краса, медицина, автосервіс. Вас шукають у Google й обирають того, у кого видно ціни та роботи.")),
        (("Shops", "Магазини"), ("Show your goods online and sell not only in Lutsk but all over Ukraine, with payment and Nova Poshta.", "Покажіть товар онлайн і продавайте не лише в Луцьку, а й по всій Україні: з оплатою та Новою поштою.")),
        (("Manufacturers and companies", "Виробники й компанії"), ("A website where partners quickly understand what you make, for whom and how to order.", "Сайт, де партнер швидко зрозуміє, що ви виробляєте, для кого і як замовити."))], 1)
    main += '<div id="included"></div>' + p.included(("What's included", "Що входить"), ('Everything a local <span class="ser">business needs.</span>', 'Усе, що потрібно <span class="ser">місцевому бізнесу.</span>'), [
        (("Your own design", "Власний дизайн"), ("Not a template that three competitors in the city already have.", "Не шаблон, який уже стоїть у конкурентів із сусідньої вулиці.")),
        (("Local search in Google", "Пошук у вашому місті"), ("Your city, services, address and map are on the pages, so Google understands where you work.", "Місто, послуги, адреса й мапа є на сторінках, тож Google розуміє, де ви працюєте.")),
        (("Calls and messages in one tap", "Дзвінок і повідомлення в один дотик"), ("Phone, Telegram and Viber buttons are always at hand on a phone.", "Кнопки телефону, Telegram і Viber на смартфоні завжди під рукою.")),
        (("Requests in your Telegram", "Заявки у ваш Telegram"), ("You see a new request right away and can call back while the client is still choosing.", "Ви одразу бачите нову заявку й можете передзвонити, поки клієнт ще обирає.")),
        (("You edit it yourself", "Редагуєте самі"), ("Prices, photos and texts change in a simple admin panel.", "Ціни, фото й тексти змінюєте у простій адмінці.")),
        (("Help after launch", "Допомога після запуску"), ("30 days of free fixes, and then I stay in touch.", "30 днів безкоштовних виправлень, а далі я залишаюся на зв’язку."))], 2)
    main += '<!-- shared:std --><!-- /shared:std -->'
    main += p.steps(('How we work <span class="ser">on your website.</span>', 'Як ми працюємо <span class="ser">над сайтом.</span>'), STEPS, 3)
    main += p.reviews(['r8', 'r3', 'r5'], 4)
    main += p.pricing(('Website prices <span class="ser">in Lutsk.</span>', 'Ціни на сайти <span class="ser">в Луцьку.</span>'), [
        (("Landing page", "Лендінг"), ("$400", True), ("One page for one service or advertising.", "Одна сторінка для однієї послуги або реклами."), [("Your own design", "Власний дизайн"), ("Requests in your Telegram", "Заявки у ваш Telegram"), ("1–2 weeks", "1–2 тижні")], False),
        (("Company website", "Сайт компанії"), ("$950", True), ("Services, prices, works and contacts, each on its own page.", "Послуги, ціни, роботи й контакти, кожне на своїй сторінці."), [("Up to 7 pages", "До 7 сторінок"), ("A page for each main service", "Окрема сторінка під головні послуги"), ("Simple admin panel", "Проста адмінка"), ("Blog", "Блог")], True),
        (("Online store", "Інтернет-магазин"), ("$1,100", True), ("Catalogue, payment and delivery.", "Каталог, оплата й доставка."), [("Catalogue and cart", "Каталог і кошик"), ("Online payment and Nova Poshta", "Онлайн-оплата й Нова пошта"), ("Orders in your Telegram", "Замовлення у ваш Telegram")], False)],
        4, ("Prices are starting ones. I name the exact amount within 24 hours after we talk, and it doesn't change along the way unless the task changes.", "Це стартові ціни. Точну суму назву за 24 години після розмови, і вона не зміниться, якщо не зміниться сама задача."))
    main += p.related(['raven', 'sitaz', 'monolit'], 5)
    main += p.faq(('Questions from <span class="ser">Lutsk businesses.</span>', 'Що питають <span class="ser">підприємці з Луцька.</span>'), [
        (("How much does a website cost in Lutsk?", "Скільки коштує створити сайт у Луцьку?"), ("A landing page costs from $400, a company website from $950, an online store from $1,100. The price depends on the number of pages and functions, not on the city.", "Лендінг коштує від $400, сайт компанії від $950, інтернет-магазин від $1 100. Ціна залежить від кількості сторінок і функцій, а не від міста.")),
        (("Do we have to meet in person?", "Чи потрібно зустрічатися особисто?"), ("No. We discuss everything online: by phone or in a messenger. You see the design and the site by link at every stage.", "Ні. Усе обговорюємо онлайн: телефоном або в месенджері. Дизайн і сам сайт ви бачите за посиланням на кожному етапі.")),
        (("Will clients from Lutsk find me in Google?", "Чи знайдуть мене в Google клієнти з Луцька?"), ("I prepare the site for local search: titles with your service and city, contacts, a map, fast loading. The place in the results also depends on competitors, reviews and time, so nobody can honestly promise first place.", "Я готую сайт до місцевого пошуку: заголовки з послугою й містом, контакти, мапа, швидке завантаження. Місце у видачі залежить ще й від конкурентів, відгуків і часу, тому перше місце чесно не пообіцяє ніхто.")),
        (("Do you work with other towns in Volyn?", "Чи працюєте ви з іншими містами Волині?"), ("Yes: Kovel, Volodymyr, Novovolynsk, Manevychi, Kamin-Kashyrskyi and any other town. We work online, so distance doesn't matter.", "Так: Ковель, Володимир, Нововолинськ, Маневичі, Камінь-Каширський та будь-яке інше місто. Працюємо онлайн, тож відстань не має значення.")),
        (("I already have an old website. Can you redo it?", "У мене вже є старий сайт. Можна його переробити?"), ("Yes. I look at what works, keep the useful pages and their addresses so that you don't lose positions in Google, and renew the design and speed.", "Так. Подивлюся, що працює, збережу корисні сторінки та їхні адреси, щоб не втратити позиції в Google, і оновлю дизайн та швидкість."))])
    main += p.reads(['cost', 'land'], 6)
    main += p.more(7) + p.endcta()
    return assemble(p, main), {'type': 'service', 'og': 'websites', 'area': 'Lutsk',
        'en': ('Website Development in Lutsk, Ukraine — From $400 | Bilan Design', 'Turnkey websites for business in Lutsk and Volyn: landing pages, company websites and online stores. You work directly with the designer. From $400.'),
        'uk': ('Створення сайтів Луцьк — розробка сайту під ключ від $400 | Bilan Design', 'Створення сайтів у Луцьку та на Волині: лендінги, сайти компаній, інтернет-магазини під ключ. Працюєте напряму з розробником. Ціна від $400.'),
        'name': ('Website development in Lutsk', 'Створення сайтів у Луцьку'), 'price': 400}


def build(P, assemble):
    out = {}
    for fn, f in [(websites, 'websites.html'), (store, 'online-store.html'), (landing, 'landing-page.html'), (chatbots, 'chatbots.html'), (telegram, 'telegram-bot.html'), (lutsk, 'websites-lutsk.html')]:
        out[f] = fn(P, assemble)
    return out
