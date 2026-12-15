{
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const store = {
  get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
  set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
};

/* ---------- content ---------- */
const ROT = {
  en: ['Business', 'Sales', 'Leads', 'Website'],
  uk: ['Бізнес', 'Продажі', 'Заявки', 'Сайт']
};

const TECH = [
  ['Wp', 'WordPress', 'CMS', { en: 'When you need a familiar admin and plugins.', uk: 'Коли потрібна звична адмінка й плагіни.' }, 5],
  ['Cm', 'Custom CMS', 'Admin', { en: 'A simple admin made for your site, nothing extra.', uk: 'Проста адмінка, зроблена під ваш сайт, без зайвого.' }, 5],
  ['Au', 'Automation', 'Workflows', { en: 'Leads, orders, CRM and reports that run on their own.', uk: 'Заявки, замовлення, CRM і звіти, що працюють самі.' }, 5],
  ['Wc', 'WooCommerce', 'E-commerce', { en: 'Stores with payments, delivery and order alerts.', uk: 'Магазини з оплатою, доставкою і сповіщеннями.' }, 5],
  ['Sh', 'Shopify', 'E-commerce', { en: 'Premium storefronts for fashion and lifestyle brands.', uk: 'Преміальні магазини для fashion і lifestyle брендів.' }, 4],
  ['Gs', 'GSAP', 'Motion', { en: 'Scroll storytelling and smooth interactions.', uk: 'Сторітелінг на скролі й плавні взаємодії.' }, 5],
  ['Fg', 'Figma', 'Design', { en: 'UI design, prototypes and design systems.', uk: 'UI-дизайн, прототипи й дизайн-системи.' }, 5],
  ['Js', 'HTML · CSS · JS', 'Code', { en: 'Custom-coded sites with no heavy builders.', uk: 'Сайти на чистому коді без важких білдерів.' }, 4],
  ['Ai', 'AI APIs', 'AI', { en: 'Assistants on OpenAI and Claude models.', uk: 'Асистенти на моделях OpenAI і Claude.' }, 4],
  ['Tg', 'Telegram Bots', 'Automation', { en: 'Lead alerts, order notifications, weekly reports.', uk: 'Сповіщення про заявки, замовлення, щотижневі звіти.' }, 4],
  ['Mc', 'MCP', 'AI workflow', { en: 'AI-driven site management for faster edits.', uk: 'Керування сайтами через AI для швидких правок.' }, 4],
  ['Sp', 'PageSpeed', 'Performance', { en: 'Optimised images, fonts and code — 90+ scores.', uk: 'Оптимізація зображень, шрифтів і коду — 90+ балів.' }, 4],
  ['Gh', 'GitHub', 'Deploy', { en: 'Version control and deploys for every project.', uk: 'Контроль версій і деплой кожного проєкту.' }, 4]
];

const UK = {
  'au.l': 'Автоматизація бізнесу', 'au.h': 'Менше рутини. <span class="ser">Більше прибутку.</span>',
  'au.t': 'Щодня ваша команда переписує заявки, відповідає на ті самі питання й вручну збирає звіти. <b>Я налаштую все так, щоб ця робота робилась сама</b> — швидше, без помилок і без нових працівників.',
  'au.live': 'Як це працює · приклад', 'au.247': '24/7 · без вихідних',
  'au.i1': 'Сайт', 'au.i4': 'Пошта й замовлення', 'au.core': 'Автопілот', 'au.core2': 'вашого бізнесу',
  'au.o1': 'Єдина база клієнтів', 'au.o2': 'Сповіщення менеджеру', 'au.o3': 'Відповідь клієнту', 'au.o4': 'Звіт власнику',
  'au.c1': 'заявок оброблено сьогодні', 'au.c2': 'ручних дій потрібно', 'au.c3': 'годин роботи зекономлено',
  'au.ph': 'Знайомо<span class="ser">?</span>',
  'au.p1': 'Заявки губляться між Instagram, Telegram і телефоном', 'au.s1': 'Кожна заявка потрапляє <b>в одне місце</b> й до менеджера за секунди',
  'au.p2': 'Менеджер цілий день відповідає на ті самі питання', 'au.s2': 'AI <b>миттєво</b> відповідає на типові питання, а решту передає людині',
  'au.p3': 'Клієнт пише ввечері, а зранку вже купує в конкурента', 'au.s3': 'Клієнти отримують відповідь <b>24/7</b> — вночі, у вихідні, у свята',
  'au.p4': 'Звіти збирають вручну в Excel', 'au.s4': 'Звіт про продажі й заявки <b>сам приходить</b> вам на телефон щопонеділка',
  'au.p5': 'Старі клієнти забувають про вас і не повертаються', 'au.s5': 'Автоматичні нагадування й пропозиції <b>повертають їх</b> за новою покупкою',
  'au.p6': 'Залишки, замовлення й сайт не збігаються', 'au.s6': 'Склад, замовлення й рахунки <b>синхронізуються самі</b>',
  'lc.l': 'Калькулятор рутини', 'lc.h': 'Скільки вам коштує <span class="ser">рутина?</span>',
  'lc.q1': 'Людей на ручній роботі', 'lc.q2': 'Годин рутини на людину за день', 'lc.q3': 'Вартість години роботи',
  'lc.r': 'Стільки ви платите за рутину щороку', 'lc.r1': 'Годин рутини на місяць', 'lc.r2': 'Вартість на місяць', 'lc.r3': 'Повернете, якщо автоматизувати половину',
  'lc.go': 'Безкоштовний аудит',
  'lc.n': 'Орієнтовний розрахунок на 22 робочі дні на місяць. На безкоштовному 30-хвилинному дзвінку покажу, які задачі у вашому бізнесі можуть виконуватись самі.',
  'q7': 'Що саме можна автоматизувати в моєму бізнесі?', 'a7': 'Усе, що ваша команда повторює щодня: збір заявок з усіх каналів в одне місце, відповіді на типові питання, сповіщення про замовлення й оплати, рахунки, оновлення залишків, нагадування клієнтам і щотижневі звіти. Починаємо з безкоштовного 30-хвилинного розбору — покажу, що може працювати само і скільки часу це звільнить. Міняти програми, якими ви вже користуєтесь, не потрібно.',
  'es.l': 'Калькулятор проєкту', 'es.h': 'Оцініть проєкт <span class="ser">за 20 секунд.</span>',
  'es.q1': 'Що створюємо?', 'es.q2': 'Який обсяг?', 'es.q3': 'Мови', 'es.q4': 'Додатково', 'es.q5': 'Термін',
  'es.r': 'Орієнтовна вартість', 'es.tm': 'Термін', 'es.mo': 'Щомісяця', 'es.send': 'Надіслати цю оцінку',
  'es.disc': 'Це орієнтовна оцінка, а не остаточна ціна. Точну вартість і терміни ми погоджуємо після короткого брифу та розмови про ваш проєкт.',
  'pk.calc': 'Порахувати свій проєкт →',
  'ck.l': 'Безкоштовна перевірка', 'ck.h': 'Наскільки швидкий <span class="ser">ваш сайт?</span>',
  'ck.p': 'Вставте адресу свого сайту — за кілька секунд побачите його <b>оцінку Google PageSpeed</b> і ключові показники завантаження. Повільні сайти втрачають клієнтів ще до першого екрана.',
  'ck.ph': 'вашсайт.com', 'ck.go': 'Перевірити', 'ck.mob': 'Мобільний', 'ck.desk': 'Десктоп', 'ck.score': 'бал',
  'ck.fcp': 'Перше відображення', 'ck.lcp': 'Основний контент', 'ck.tbt': 'Час блокування', 'ck.cls': 'Зсув макета',
  'ck.cta': '<b>Хочете повну картину?</b> Зроблю безкоштовний аудит вашого сайту — дизайн, швидкість, SEO й конверсія — протягом 24 годин.', 'ck.aud': 'Отримати аудит',
  'hero.loc': 'Волинь, Україна', 'hs.l': 'Вибрані кейси', 'pk.note': 'Стартові ціни. Точну оцінку ви отримаєте протягом 24 годин після короткого брифу. Потрібно швидше? Запитайте про експрес-запуск.', 'fm.urg': 'терміново',
  'hero.l2': '<span class="ser">на</span> автопілоті<span class="acc">.</span>',
  'cta.start': 'Почати проєкт', 'cta.work': 'Дивитись роботи',
  'ab.t1': 'Дизайнер', 'ab.t2': 'Розробник',
  'ab.h': 'Привіт, я <span class="face"><img src="assets/valentyn-sm.webp" alt="" width="456" height="540" loading="lazy"></span> Валентин. <span class="ser">Створюю стильні сайти</span> й автоматизацію бізнесу.',
  'ab.p1': 'Я вебдизайнер і розробник. Створюю <b>стильні сайти з виразною анімацією</b> — від першого ескізу у Figma до запуску — і <b>автоматизацію</b>, яка знімає рутину з вашої команди.',
  'ab.p2': 'Платформу обираю під задачу, а не навпаки: <b>кастомний код із простою адмінкою, WordPress чи Shopify</b>. У будь-якому разі ви отримуєте швидкий сайт, який редагуєте без мене. Клієнти з <b>України, Польщі та США.</b>',
  'f4': 'бал PageSpeed, на який орієнтуюсь',
  'pi1.t': 'Стильний дизайн і моушен', 'pi1.p': 'Жодних шаблонів. Кожен сайт має свій образ і анімацію.',
  'pi2.t': 'Код, що швидко вантажиться', 'pi2.p': 'Легкі сторінки, оптимізовані фото й шрифти.',
  'pi3.t': 'Бізнес на автопілоті', 'pi3.p': 'Заявки, відповіді й звіти, що працюють самі.',
  'fq.ab': 'Не знайшли свого питання?', 'fq.ap': 'Напишіть мені в Telegram — відповідаю протягом дня, зазвичай набагато швидше.', 'fq.btn': 'Запитати в Telegram',
  'q6': 'Що підготувати перед стартом?', 'a6': 'Лише вашу мету й кілька сайтів, які подобаються. Тексти, фото й структуру опрацюємо разом під час брифу.',
  'ct.l': 'Контакти · (10)', 'ct.24': '&lt; 24 год', 'ct.24s': 'Середній час відповіді. Перший крок — короткий дзвінок.',
  'fm.l': 'Заповніть пропуски — 30 секунд',
  'fm.s1': 'Привіт, Валентине, мене звати', 'fm.s2': 'Мені потрібен', 'fm.s3': 'з бюджетом', 'fm.s4': 'Мій контакт:',
  'fm.o1': 'лендінг', 'fm.o2': 'інтернет-магазин', 'fm.o3': 'флагманський сайт', 'fm.o4': 'AI-асистент', 'fm.o5': 'автоматизація бізнесу',
  'fm.pn': 'ваше ім\'я', 'fm.pc': '@telegram або email', 'fm.pm': 'Кілька слів про проєкт (необов\'язково)',
  'nav.work': 'Роботи', 'nav.services': 'Послуги', 'nav.ai': 'AI', 'nav.stack': 'Стек', 'nav.auto': 'Автоматизація', 'nav.process': 'Процес', 'nav.about': 'Про мене',
  'cta.talk': 'Обговорити',
  'hero.m2': 'Вебдизайн<br>Розробка<br>AI-асистенти',
  'hero.m3': 'Фриланс-студія<br>Україна → Світ',
  'hero.avail': 'Приймаю проєкти', 'hero.world': 'Worldwide',
  'hero.h2': 'що <span class="acc">продають.</span>',
  'hero.lead': 'Створюю <b>сайти, інтернет-магазини та автоматизацію</b> для бізнесу — щоб клієнти приходили самі, а рутина більше не з\'їдала день вашої команди.',
  'hc.tag': 'Останній кейс', 'hc.s': 'Лендінг продукту · концепт',
  'hero.local': 'Місцевий час', 'hero.reply': 'Відповідаю', 'hero.reply2': 'протягом 24 год', 'hero.what': 'Що я роблю',
  'brief.t': 'Перетворюю <b>бізнес, що росте,</b> на систему, яка <b>виглядає преміально, приводить клієнтів</b> і працює сама — сайт, що продає, і <em>автоматизація, що знімає рутину з вашої команди.</em>',
  'brief.s1': 'Підхід',
  'work.l': 'Вибрані роботи', 'work.h': 'Кейси, що <span class="ser">виглядають сміливо</span> і працюють.',
  't.concept': 'Концепт', 't.client': 'Клієнт',
  'c1.t': 'Сайт креативної агенції', 'c1.p': 'IMMORTALITY® — мармурова скульптура проти кислотно-лаймової фарби, гігантська типографіка й кінематографічний скрол.',
  'c6.t': 'Сайт креативної студії', 'c6.p': 'RONIN® — туш, кров і бусідо: незалежна студія з Токіо.',
  'c7.t': 'Креативна digital-студія', 'c7.p': 'GRAFFITON® — глибокий чорний, біла типографіка й один кислотно-жовтий акцент для студії з Токіо.',
  'c8.t': 'AI-камера нічного бачення', 'c8.p': 'NOX® — лендінг, що бачить у темряві як кіт: WebGL-hero, тепловізійний слайдер і бурштинові очі.',
  'c9.t': 'FPV-дрон', 'c9.p': 'VECTRA® — інженерія, що відчувається як кіно: точна типографіка, макрофото й пропелери, що обертаються.',
  'c10.t': 'Гучна креативна студія', 'c10.p': 'NERVE® — левітуючі істоти, гігантська типографіка й одна гарячо-рожева заливка: сайт, повз який не прогорнеш.',
  'c11.t': 'Студія design &amp; build', 'c11.p': 'MONOLIT — один безперервний WebGL-дубль: крізь сайт проходиш, а не прогортаєш його.',
  'c2.t': 'Цифровий мікроскоп', 'c2.p': 'Подорож у мікросвіт на скролі для сторінки запуску продукту.',
  'c3.t': 'Лімітований дроп одягу', 'c3.p': 'AKUMORI® — одне худі, 666 речей: необруталістський магазин, що працює як ритуал.',
  'c4.t': 'Бренд догляду за авто', 'c4.p': 'Інтернет-магазин засобів для детейлінгу в темному технічному стилі.',
  'c5.t': 'Доставка ялинок', 'c5.p': 'Магазин на WooCommerce з доставкою по Варшаві та Вроцлаву.',
  'svc.l': 'Послуги й пакети', 'svc.h': 'Оберіть пакет. <span class="ser">Старт за кілька днів.</span>',
  's1.k': 'лендінг', 's1.p': 'Лендінг для продукту, послуги чи рекламної кампанії. Індивідуальний дизайн, анімації, форма → Telegram, базове SEO.', 's1.pr': 'від $450', 's1.tm': '1–2 тижні',
  's2.k': 'магазин', 's2.p': 'WooCommerce або Shopify з оплатою, доставкою Новою поштою / InPost, сповіщеннями і зрозумілою адмінкою.', 's2.pr': 'від $1 400', 's2.tm': '3–5 тижнів',
  's3.tag': 'Флагман', 's3.p': 'Преміальний сайт з анімацією для брендів, студій і архітекторів: сторітелінг на скролі, нестандартні взаємодії, рівень Awwwards.', 's3.pr': 'від $2 200', 's3.tm': '4–6 тижнів',
  's4.k': 'асистент', 's4.p': 'Чат-бот 24/7 на сайті чи в Telegram, навчений на ваших цінах, каталозі й FAQ. Відповідає, збирає заявки, складне передає вам.', 's4.pr': 'від $350', 's4.tm': '+ щомісяця · 1 тиждень',
  's5.k': 'підтримка', 's5.p': 'Хостинг, оновлення, бекапи, дрібні правки — плюс щотижневий звіт у Telegram про заявки, продажі й трафік з коротким висновком AI.', 's5.pr': 'від $60', 's5.tm': 'на місяць',
  'ai.l': 'AI-асистенти', 'ai.h': 'Не читайте про це. <span class="ser">Спробуйте.</span>',
  'ai.t': 'Клієнти щодня ставлять ті самі питання. <b>Асистент відповідає миттєво</b> — о третій ночі, у вихідні, їхньою мовою.',
  'ai.f1': '<b>Навчений на ваших даних</b>Ціни, каталог, доставка, FAQ — і нічого вигаданого.',
  'ai.f2': '<b>Збирає заявки</b>Ім\'я, контакт і запит одразу у ваш Telegram.',
  'ai.f3': '<b>Передає вам</b>Складні питання потрапляють до людини з контекстом.',
  'ai.f4': '<b>Сайт + Telegram</b>Один «мозок» на сайті й у вашому боті.',
  'ai.tools': 'Працює на', 'ai.stat': 'Відповіді, поки ви спите чи працюєте',
  'chat.n': 'Асистент Bilan', 'chat.s': 'Питайте про послуги, ціни, терміни', 'chat.ph': 'Питання про ціну, терміни, магазин…',
  'chat.demo': 'Демо з підготовленими відповідями. Робоча версія підключається до AI-моделі, навченої на вашому бізнесі.',
  'st.l': 'Інструменти', 'st.s': 'На чому будуються проєкти',
  'pr.l': 'Процес', 'pr.h': 'Зрозумілі кроки. <span class="ser">Без сюрпризів.</span>',
  'p1.t': 'Бриф', 'p1.p': 'Дзвінок на 20 хвилин: цілі, аудиторія, бюджет, дедлайн.',
  'p2.t': 'Концепція', 'p2.p': 'Структура, референси й перший екран.',
  'p3.t': 'Дизайн', 'p3.p': 'Повний дизайн для десктопа й мобільних у Figma.',
  'p4.t': 'Розробка', 'p4.p': 'Чиста верстка, анімації, інтеграції, AI-асистент.',
  'p5.t': 'Запуск', 'p5.p': 'Тестування, швидкість, базове SEO — і в ефір.',
  'p6.t': 'Підтримка', 'p6.p': 'Оновлення, правки й щотижневі звіти.',
  'pd1': 'День 1', 'pd2': 'Дні 2–4', 'pd3': 'Тиждень 1–2', 'pd4': 'Тиждень 2–4', 'pd5': 'День запуску', 'pd6': 'Постійно',
  'ab.l': 'Про мене', 'ab.loc': 'Волинь, Україна',
  'f1': 'років проєктую й розробляю сайти', 'f2': 'запущених проєктів', 'f3': 'тижнів від брифу до запуску',
  'fq.h': 'Добрі <span class="ser">питання.</span>',
  'q1': 'Скільки коштує сайт?', 'a1': 'Залежить від обсягу. Пакети вище показують стартові ціни; точну оцінку ви отримаєте протягом 24 годин після короткого брифу.',
  'q2': 'Скільки часу займає розробка?', 'a2': 'Зазвичай лендінг — 1–2 тижні, інтернет-магазин — 3–5 тижнів, флагманський сайт з анімацією — 4–6 тижнів. Якщо терміново, є експрес-формат: лендінг від 2 днів і простий магазин від 5 днів, коли тексти й фото готові.',
  'q3': 'Чи зможу я сам редагувати сайт?', 'a3': 'Так. Ви отримуєте просту адмінку — WordPress, Shopify або власну, зроблену саме під ваш сайт, — плюс редагування текстів, фото й відео прямо на сторінці.',
  'q4': 'Як AI-асистент дізнається про мій бізнес?', 'a4': 'Я завантажую в нього ваші ціни, каталог, умови доставки й FAQ. Він відповідає лише з цих даних, а незрозуміле передає вам.',
  'q5': 'Чи працюєте з клієнтами з-за кордону?', 'a5': 'Так — клієнти з України, Польщі та США. Спілкуємося українською чи англійською, міжнародна оплата не проблема.',
  'ct.h': 'Створімо <span class="ser">щось сміливе.</span>',
  'fm.n': 'Ім\'я', 'fm.c': 'Telegram або email', 'fm.t': 'Проєкт', 'fm.t2': 'Інтернет-магазин', 'fm.t4': 'AI-асистент', 'fm.m': 'Про проєкт', 'fm.s': 'Надіслати запит',
  'ft.m': 'Вебдизайн · Розробка · Автоматизація бізнесу', 'ft.top': 'Нагору ↑',
  'ft.h': 'Є ідея? <span class="ser">Зробімо її гучною.</span>', 'ft.brief': 'або заповніть бриф за 30 секунд', 'ft.loc': 'Базуюсь на Волині, Україна. Працюю з клієнтами з України, Польщі, США — і звідусіль.', 'ft.nav': 'Меню', 'ft.ct': 'Контакти', 'ft.so': 'Соцмережі'
};

const MSG = {
  en: {
    hi: "Hi! I'm Valentyn's assistant. Ask me about services, prices or timing.",
    q: ['How much is a store?', 'How fast?', 'What can AI do?', 'How to start?'],
    a: [
      [/(price|cost|much|budget|\$)/i, 'Landing from $450, online store from $1,400, signature website from $2,200. You get an exact quote within 24h after a short brief.'],
      [/(fast|long|time|week|deadline|urgent)/i, 'Landing: 1–2 weeks. Store: 3–5 weeks. Signature motion site: 4–6 weeks. Urgent? Express launch: landing from 2 days, simple store from 5 days, when content is ready.'],
      [/(ai|bot|assistant|chat)/i, 'An assistant like me answers clients 24/7 from your prices, catalog and FAQ, collects leads to your Telegram and passes tricky questions to you.'],
      [/(store|shop|woo|shopify|commerce)/i, 'Stores are built on WooCommerce or Shopify: payments, Nova Poshta / InPost delivery, order alerts, an admin you can use alone.'],
      [/(start|contact|hire|talk|call|telegram)/i, 'Fill in the form below or write on Telegram @bilan_valentyn — a 20-minute call is the first step.']
    ],
    def: "Good question — Valentyn will answer that personally. Drop it in the form below or on Telegram @bilan_valentyn."
  },
  uk: {
    hi: 'Привіт! Я асистент Валентина. Питайте про послуги, ціни чи терміни.',
    q: ['Скільки коштує магазин?', 'Як швидко?', 'Що вміє AI?', 'З чого почати?'],
    a: [
      [/(ціна|цін|кошт|скільки|бюджет|\$)/i, 'Лендінг від $450, інтернет-магазин від $1 400, флагманський сайт від $2 200. Точну оцінку отримаєте протягом 24 год після брифу.'],
      [/(швидко|термін|час|тижн|дедлайн)/i, 'Лендінг: 1–2 тижні. Магазин: 3–5 тижнів. Флагманський сайт з анімацією: 4–6 тижнів. Терміново? Експрес: лендінг від 2 днів, простий магазин від 5 днів, коли контент готовий.'],
      [/(ai|аі|бот|асистент|чат|вміє)/i, 'Асистент, як я, відповідає клієнтам 24/7 з ваших цін, каталогу й FAQ, збирає заявки у ваш Telegram і передає складні питання вам.'],
      [/(магазин|woo|shopify|товар)/i, 'Магазини роблю на WooCommerce або Shopify: оплата, доставка Новою поштою / InPost, сповіщення про замовлення, проста адмінка.'],
      [/(почат|старт|зв.яз|telegram|телеграм|написати)/i, 'Заповніть форму нижче або напишіть у Telegram @bilan_valentyn — першим кроком буде дзвінок на 20 хвилин.']
    ],
    def: 'Гарне питання — Валентин відповість особисто. Залиште його у формі нижче або в Telegram @bilan_valentyn.'
  }
};

/* ---------- i18n ---------- */
const nodes = $$('[data-i]');
const EN = {};
nodes.forEach(n => { if (!(n.dataset.i in EN)) EN[n.dataset.i] = n.innerHTML; });
const ph = $$('[data-ph]');
const PH_EN = ph.map(n => n.placeholder);
let lang = store.get('lang') === 'uk' ? 'uk' : 'en';

function applyLang(l) {
  lang = l;
  document.documentElement.lang = l === 'uk' ? 'uk' : 'en';
  const d = l === 'uk' ? UK : EN;
  nodes.forEach(n => { const v = d[n.dataset.i]; if (v != null) n.innerHTML = v; });
  dispatchEvent(new Event('langchange'));
  ph.forEach((n, i) => { n.placeholder = l === 'uk' ? (UK[n.dataset.ph] || PH_EN[i]) : PH_EN[i]; });
  $$('.lang button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.lang === l)));
  $('.hl').setAttribute('aria-label', l === 'uk'
    ? 'Ваш бізнес, продажі, заявки й сайт — на автопілоті.'
    : 'Your business, sales, leads and website on autopilot.');
  renderTech();
  resetRot();
  resetChat();
  if (typeof renderCalc === 'function' && document.getElementById('c-type')) renderCalc();
  if (typeof fitHero === 'function') requestAnimationFrame(fitHero);
  store.set('lang', l);
}
$$('.lang button').forEach(b => b.addEventListener('click', () => { if (b.dataset.lang !== lang) applyLang(b.dataset.lang); }));

/* ---------- packages ---------- */
const CHECK = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m3 8.5 3 3 7-7"/></svg>';
const PKG = [
  { id: 'launch', form: 't1', name: 'Launch',
    en: { k: 'landing page', pr: 'from $450', tm: '1–2 weeks', xp: 'Express launch available', ds: 'A focused landing page for a product, service or ad campaign. One goal: turn visitors into leads.',
      inc: ['Custom design for desktop & mobile', 'Scroll animation', 'Lead form → Telegram', 'Basic SEO & analytics', 'PageSpeed 90+'], fr: 'Product launches, ad campaigns, new services.' },
    uk: { k: 'лендінг', pr: 'від $450', tm: '1–2 тижні', xp: 'Можливий експрес-запуск', ds: 'Лендінг для продукту, послуги чи рекламної кампанії. Одна мета — перетворити відвідувачів на заявки.',
      inc: ['Індивідуальний дизайн для десктопа й мобільних', 'Анімація на скролі', 'Форма заявки → Telegram', 'Базове SEO й аналітика', 'PageSpeed 90+'], fr: 'Запуск продукту, рекламні кампанії, нові послуги.' } },
  { id: 'store', form: 't2', name: 'Store',
    en: { k: 'online shop', pr: 'from $1,400', tm: '3–5 weeks', xp: 'Express launch available', ds: 'A WooCommerce or Shopify store you can run on your own — from catalog to delivery.',
      inc: ['Catalog, filters, cart & checkout', 'Online payments', 'Nova Poshta / InPost delivery', 'Order alerts in Telegram', 'Simple admin + training'], fr: 'Brands, shops and Instagram stores moving to their own site.' },
    uk: { k: 'інтернет-магазин', pr: 'від $1 400', tm: '3–5 тижнів', xp: 'Можливий експрес-запуск', ds: 'Магазин на WooCommerce чи Shopify, яким ви керуєте самі — від каталогу до доставки.',
      inc: ['Каталог, фільтри, кошик і оформлення', 'Онлайн-оплата', 'Доставка Новою поштою / InPost', 'Сповіщення про замовлення в Telegram', 'Проста адмінка + навчання'], fr: 'Бренди, магазини та Instagram-магазини, що переходять на власний сайт.' } },
  { id: 'signature', form: 't3', name: 'Signature', badge: { en: 'Flagship', uk: 'Флагман' },
    en: { k: 'creative website', pr: 'from $2,200', tm: '4–6 weeks', ds: 'A premium multi-page website with motion — the one people remember and share.',
      inc: ['Unique art direction', 'Scroll storytelling', 'Custom interactions & cursor', 'Page transitions', 'Multi-page with CMS'], fr: 'Studios, architects and premium brands.' },
    uk: { k: 'креативний сайт', pr: 'від $2 200', tm: '4–6 тижнів', ds: 'Преміальний багатосторінковий сайт з анімацією — той, який запам\'ятовують і яким діляться.',
      inc: ['Унікальний арт-дирекшн', 'Сторітелінг на скролі', 'Нестандартні взаємодії й курсор', 'Переходи між сторінками', 'Багатосторінковий з CMS'], fr: 'Студії, архітектори та преміальні бренди.' } },
  { id: 'assist', form: 't4', name: 'Assist',
    en: { k: 'AI assistant', pr: 'from $350', tm: '1 week + monthly', ds: 'A 24/7 assistant on your site or in Telegram that answers clients and collects leads.',
      inc: ['Trained on your prices & FAQ', 'Site widget + Telegram bot', 'Lead capture to Telegram', 'Handoff to a human', 'Monthly tuning'], fr: 'Stores and services that get the same questions every day.' },
    uk: { k: 'AI-асистент', pr: 'від $350', tm: '1 тиждень + щомісяця', ds: 'Асистент 24/7 на сайті чи в Telegram, який відповідає клієнтам і збирає заявки.',
      inc: ['Навчений на ваших цінах і FAQ', 'Віджет на сайті + Telegram-бот', 'Заявки у ваш Telegram', 'Передача складних питань людині', 'Щомісячне налаштування'], fr: 'Магазини й сервіси, яким щодня ставлять ті самі питання.' } },
  { id: 'care', form: null, name: 'Care',
    en: { k: 'monthly support', pr: 'from $60/mo', tm: 'ongoing', ds: 'Your site stays fast, safe and up to date — and every week you get a short report.',
      inc: ['Hosting & domain checks', 'Updates & backups', 'Small content edits', 'Uptime monitoring', 'Weekly Telegram report'], fr: 'Any site after launch.' },
    uk: { k: 'підтримка', pr: 'від $60/міс', tm: 'постійно', ds: 'Сайт залишається швидким, безпечним і оновленим — а щотижня ви отримуєте короткий звіт.',
      inc: ['Хостинг і домен під контролем', 'Оновлення й бекапи', 'Дрібні правки контенту', 'Моніторинг доступності', 'Щотижневий звіт у Telegram'], fr: 'Будь-який сайт після запуску.' } }
];
const T = { en: { inc: "What's included", fr: 'Best for', tm: 'Timeline', ch: 'Choose', start: 'Starting price', prev: 'Previous package', next: 'Next package' },
            uk: { inc: 'Що входить', fr: 'Для кого', tm: 'Термін', ch: 'Обрати', start: 'Стартова ціна', prev: 'Попередній пакет', next: 'Наступний пакет' } };
const pl = $('#pl'), pp = $('#pp');
let pi = 2;
function renderPkgList() {
  pl.innerHTML = PKG.map((p, i) => `<button type="button" class="pb" role="tab" id="tab-${p.id}" aria-controls="pp" aria-selected="${i === pi}" tabindex="${i === pi ? 0 : -1}" data-i="${i}"><span class="n">0${i + 1}</span><span class="nm">${p.name}<span class="ser">${p[lang].k}</span></span><span class="pr">${p[lang].pr}</span></button>`).join('');
}
function panelHTML() {
  const p = PKG[pi], d = p[lang], t = T[lang], ar = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>';
  return `<div class="pp-top anim"><span class="cnt">0${pi + 1} / 0${PKG.length}</span>${p.badge ? `<span class="bdg">${p.badge[lang]}</span>` : ''}</div>
  <h3 class="anim">${p.name}<span class="ser">${d.k}</span></h3>
  <p class="ds anim">${d.ds}</p>
  <div class="pp-cols anim"><div><h4>${t.inc}</h4><ul>${d.inc.map(x => `<li>${CHECK}<span>${x}</span></li>`).join('')}</ul></div>
  <div><h4>${t.fr}</h4><p class="for">${d.fr}</p><div class="tm"><h4 style="margin:0">${t.tm}</h4><b>${d.tm}</b>${d.xp ? `<span class="xp">${d.xp}</span>` : ''}</div></div></div>
  <div class="pp-bot anim"><div class="price"><span>${t.start}</span><b>${d.pr}</b></div>
  <div class="nav2"><button type="button" class="arw" data-step="-1" aria-label="${t.prev}"><svg width="18" height="18" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M15 9H3M8 4 3 9l5 5"/></svg></button><button type="button" class="arw" data-step="1" aria-label="${t.next}"><svg width="18" height="18" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M3 9h12M10 4l5 5-5 5"/></svg></button>
  <a class="btn" href="#contact" data-choose="${pi}"><span class="t"><span>${t.ch} ${p.name}</span><span>${t.ch} ${p.name}</span></span><span class="ic">${ar}${ar}</span></a></div></div>`;
}
function selectPkg(i, focus) {
  pi = (i + PKG.length) % PKG.length;
  $$('.pb', pl).forEach((b, n) => { b.setAttribute('aria-selected', String(n === pi)); b.tabIndex = n === pi ? 0 : -1; });
  pp.setAttribute('aria-labelledby', 'tab-' + PKG[pi].id);
  const cur = $$('.pb', pl)[pi];
  if (focus) cur.focus();
  if (matchMedia('(max-width:1100px)').matches) cur.scrollIntoView({ block: 'nearest', inline: 'center', behavior: reduce ? 'auto' : 'smooth' });
  if (reduce || !pp.innerHTML) { pp.innerHTML = panelHTML(); return; }
  pp.classList.add('swap');
  setTimeout(() => { pp.innerHTML = panelHTML(); pp.offsetHeight; pp.classList.remove('swap'); }, 220);
}
function renderPkgs() { renderPkgList(); pp.innerHTML = panelHTML(); pp.setAttribute('aria-labelledby', 'tab-' + PKG[pi].id); }
pl.addEventListener('click', e => { const b = e.target.closest('.pb'); if (b) selectPkg(+b.dataset.i); });
pl.addEventListener('keydown', e => {
  const k = e.key;
  if (k === 'ArrowDown' || k === 'ArrowRight') { e.preventDefault(); selectPkg(pi + 1, true); }
  else if (k === 'ArrowUp' || k === 'ArrowLeft') { e.preventDefault(); selectPkg(pi - 1, true); }
});
pp.addEventListener('click', e => {
  const s = e.target.closest('[data-step]');
  if (s) { selectPkg(pi + +s.dataset.step); return; }
  const c = e.target.closest('[data-choose]');
  if (c) { const f = PKG[+c.dataset.choose].form; if (f) { const r = document.getElementById(f); if (r) r.checked = true; } }
});

/* ---------- hero: typed word + services index ---------- */
const sel = $('#sel'), hl = $('#hl');
let wi = 0, tTimer = null, tGen = 0;
const HOLD = 2600;

/* ---------- hero cases slider ---------- */
const CASES = [
  ['IMMORTALITY', 'img:assets/cases/immortality/cover-sm.webp?v=2', { en: 'Creative agency website · concept', uk: 'Сайт креативної агенції · концепт' }, 'case-immortality.html', '#eafd06'],
  ['RONIN', 'img:assets/cases/ronin/cover-sm.webp', { en: 'Creative studio website · concept', uk: 'Сайт креативної студії · концепт' }, 'case-ronin.html', '#e30100'],
  ['GRAFFITON', 'img:assets/cases/graffiton/cover-sm.webp', { en: 'Creative studio website · concept', uk: 'Сайт креативної студії · концепт' }, 'case-graffiton.html', '#f7ff37'],
  ['NOX', 'img:assets/cases/nox/cover-sm.webp', { en: 'AI camera landing · concept', uk: 'Лендінг AI-камери · концепт' }, 'case-nox.html', '#f59e33'],
  ['VECTRA', 'img:assets/cases/vectra/title-sm.webp', { en: 'FPV drone landing · concept', uk: 'Лендінг FPV-дрона · концепт' }, 'case-vectra.html', '#e5322d'],
  ['AKUMORI', 'img:assets/cases/akumori/cover-sm.webp', { en: 'Streetwear drop · concept', uk: 'Дроп стрітвіру · концепт' }, 'case-akumori.html', '#d62329'],
  ['NERVE', 'img:assets/cases/nerve/hero-sm.webp', { en: 'Creative studio website · concept', uk: 'Сайт креативної студії · концепт' }, 'case-nerve.html', '#ff2e63'],
  ['MONOLIT', 'img:assets/cases/monolit/cover-sm.webp', { en: 'Design & build studio · concept', uk: 'Студія design & build · концепт' }, 'case-monolit.html', '#ecebe6'],
  ['NEXUM M1', 'a2', { en: 'Product landing · concept', uk: 'Лендінг продукту · концепт' }, '', '#7cb4ff'],
  ['RAVEN Lab', 'a4', { en: 'Car care store · concept', uk: 'Магазин догляду за авто · концепт' }, '', '#ff8a1f'],
  ['pochoinke.pl', 'a5', { en: 'WooCommerce store · client', uk: 'Магазин на WooCommerce · клієнт' }, '', '#34e08a']
];
$$('#work .case').forEach((c, i) => { c.id = 'case-' + (i + 1); });
const hs = $('#hs'), hst = $('#hst'), hsb = $('#hsb'), hsc = $('#hsc');
const SLIDE = 5000;
let hi = 0, hsTimer = null, hsPaused = false;
const GO = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>';
function renderHS() {
  const lbl = lang === 'uk' ? 'Кейс' : 'Case';
  hst.innerHTML = CASES.map(([n, art, sub, url, col], i) => `<a class="hs-c${i === hi ? ' cur' : ''}" data-c="${col}" href="${url || '#case-' + (i + 1)}" role="group" aria-roledescription="slide" aria-label="${i + 1} / ${CASES.length}"><div class="cv">${art.startsWith('img:') ? `<img class="art" src="${art.slice(4)}" alt="" loading="lazy" style="width:100%;height:100%;object-fit:cover">` : `<div class="art ${art}"></div><div class="nm"${art === 'a3' ? ' style="color:#0b0b0b"' : ''}>${n}</div>`}<div class="tg"><span>${lbl} 0${i + 1}</span></div></div><div class="row3"><div class="r2"><b>${n}</b><small>${sub[lang]}</small></div><span class="go2" aria-hidden="true">${GO}</span></div></a>`).join('');
  hsb.innerHTML = CASES.map((c, i) => `<button type="button" aria-label="${lbl} ${i + 1}"></button>`).join('');
  markHS(false);
}
function renderFT() {
  const tr = $('#fttr'); if (!tr) return;
  const lbl = lang === 'uk' ? 'Кейс' : 'Case';
  const card = ([n, art, sub, url, col], i, dup) => `<a class="ft-k" data-c="${col}" href="${url || '#case-' + (i + 1)}"${dup ? ' tabindex="-1" aria-hidden="true"' : ''}><div class="cv">${art.startsWith('img:') ? `<img class="art" src="${art.slice(4)}" alt="" loading="lazy" style="width:100%;height:100%;object-fit:cover">` : `<div class="art ${art}"></div><div class="nm"${art === 'a3' ? ' style="color:#0b0b0b"' : ''}>${n}</div>`}<div class="tg"><span>${lbl} 0${i + 1}</span></div></div><div class="rw"><span><b>${n}</b><br>${sub[lang]}</span><span class="go2" aria-hidden="true">${GO}</span></div></a>`;
  tr.innerHTML = CASES.map((c, i) => card(c, i, false)).join('') + CASES.map((c, i) => card(c, i, true)).join('');
}
function markHS(scroll) {
  $$('.hs-c', hst).forEach((c, i) => c.classList.toggle('cur', i === hi));
  $$('button', hsb).forEach((b, i) => { b.classList.remove('on'); b.classList.toggle('done', i < hi); });
  const cur = $$('button', hsb)[hi];
  if (cur && !reduce) { void cur.offsetWidth; cur.style.setProperty('--dur', SLIDE + 'ms'); cur.classList.add('on'); }
  else if (cur) cur.classList.add('done');
  hsc.innerHTML = `<b>0${hi + 1}</b> / 0${CASES.length}`;
  if (scroll) { const c = $$('.hs-c', hst)[hi]; hst.scrollTo({ left: c.offsetLeft - hst.offsetLeft, behavior: reduce ? 'auto' : 'smooth' }); }
}
function goHS(i) { hi = (i + CASES.length) % CASES.length; markHS(true); armHS(); }
function armHS() { clearTimeout(hsTimer); if (!reduce && !hsPaused) hsTimer = setTimeout(() => goHS(hi + 1), SLIDE); }
$('#hsp').addEventListener('click', () => goHS(hi - 1));
$('#hsn').addEventListener('click', () => goHS(hi + 1));
hsb.addEventListener('click', e => { const b = e.target.closest('button'); if (b) goHS($$('button', hsb).indexOf(b)); });
hst.addEventListener('keydown', e => { if (e.key === 'ArrowRight') { e.preventDefault(); goHS(hi + 1); } if (e.key === 'ArrowLeft') { e.preventDefault(); goHS(hi - 1); } });
const pause = v => { hsPaused = v; hs.classList.toggle('paused', v); if (v) clearTimeout(hsTimer); else armHS(); };
hs.addEventListener('pointerenter', () => pause(true));
hs.addEventListener('pointerleave', () => pause(false));
hs.addEventListener('focusin', () => pause(true));
hs.addEventListener('focusout', () => pause(false));
let scT;
hst.addEventListener('scroll', () => {
  clearTimeout(scT);
  scT = setTimeout(() => {
    const cards = $$('.hs-c', hst), x = hst.scrollLeft;
    let best = 0; cards.forEach((c, i) => { if (Math.abs(c.offsetLeft - hst.offsetLeft - x) < Math.abs(cards[best].offsetLeft - hst.offsetLeft - x)) best = i; });
    if (best !== hi) { hi = best; markHS(false); armHS(); }
  }, 120);
}, { passive: true });
// mouse drag (touch already swipes natively)
let dr = null, drMoved = false;
hst.addEventListener('dragstart', e => e.preventDefault());
hst.addEventListener('pointerdown', e => {
  if (e.pointerType !== 'mouse' || e.button !== 0) return;
  dr = { x: e.clientX, sl: hst.scrollLeft, i: hi, id: e.pointerId };
  drMoved = false;
});
hst.addEventListener('pointermove', e => {
  if (!dr || e.pointerId !== dr.id) return;
  const dx = e.clientX - dr.x;
  if (!drMoved && Math.abs(dx) < 6) return;
  if (!drMoved) { drMoved = true; hst.classList.add('drag'); hst.setPointerCapture(dr.id); }
  hst.scrollLeft = dr.sl - dx;
});
const endDrag = e => {
  if (!dr || e.pointerId !== dr.id) return;
  const dx = e.clientX - dr.x, start = dr.i; dr = null;
  if (!drMoved) return;
  hst.classList.remove('drag');
  const n = CASES.length, step = Math.abs(dx) > 50 ? (dx < 0 ? 1 : -1) : 0;
  goHS(Math.max(0, Math.min(n - 1, start + step)));
};
hst.addEventListener('pointerup', endDrag);
hst.addEventListener('pointercancel', endDrag);
hst.addEventListener('click', e => { if (drMoved) { e.preventDefault(); e.stopPropagation(); drMoved = false; } }, true);
// hover: cover zooms in and drifts with the cursor
if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
  const drift = (sel) => {
    document.addEventListener('pointermove', e => {
      const c = e.target.closest && e.target.closest(sel); if (!c) return;
      const a = c.querySelector('.cv .art'); if (!a) return;
      const r = c.querySelector('.cv').getBoundingClientRect();
      a.style.setProperty('--mx', (((e.clientX - r.left) / r.width - .5) * -3).toFixed(2) + '%');
      a.style.setProperty('--my', (((e.clientY - r.top) / r.height - .5) * -3).toFixed(2) + '%');
    }, { passive: true });
    document.addEventListener('pointerout', e => {
      const c = e.target.closest && e.target.closest(sel);
      if (c && !c.contains(e.relatedTarget)) { const a = c.querySelector('.cv .art'); if (a) { a.style.removeProperty('--mx'); a.style.removeProperty('--my'); } }
    });
  };
  drift('.hs-c'); drift('.ft-k');
}
const hsIO = new IntersectionObserver(es => { es.forEach(e => pause(!e.isIntersecting)); });
hsIO.observe(hs);

const wait = ms => new Promise(r => { tTimer = setTimeout(r, ms); });
async function loop(gen, intro) {
  if (intro) { // after the preloader: type the first word in from empty
    hl.classList.add('typing'); sel.textContent = ' ';
    await wait(450); if (gen !== tGen) return;
    const w0 = ROT[lang][0];
    for (let i = 1; i <= w0.length && gen === tGen; i++) { sel.textContent = w0.slice(0, i); await wait(68); }
    hl.classList.remove('typing');
  }
  while (gen === tGen) {
    await wait(HOLD); if (gen !== tGen) return;
    hl.classList.add('typing');
    let w = sel.textContent;
    while (w.length && gen === tGen) { w = w.slice(0, -1); sel.textContent = w || ' '; await wait(36); }
    if (gen !== tGen) return;
    wi = (wi + 1) % ROT[lang].length;
    const nx = ROT[lang][wi];
    for (let i = 1; i <= nx.length && gen === tGen; i++) { sel.textContent = nx.slice(0, i); await wait(68); }
    hl.classList.remove('typing');
  }
}
function resetRot() {
  tGen++; clearTimeout(tTimer); clearInterval(tTimer); wi = 0;
  sel.textContent = ROT[lang][0];
  hl.classList.remove('typing');
  renderHS(); armHS(); renderFT();
  renderPkgs();
  if (reduce) return;
  if (document.documentElement.classList.contains('ldr-wait')) {
    const g = tGen; sel.textContent = ' '; hl.classList.add('typing');
    addEventListener('ldr:done', () => { if (g === tGen) loop(g, true); }, { once: true });
  } else loop(tGen);
}

/* ---------- clock ---------- */
const tEl = $('#time');
const fmt = new Intl.DateTimeFormat('en-GB', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Kyiv' });
const ftT = $('#ft-time');
function tick() { try { tEl.textContent = 'Kyiv · ' + fmt.format(new Date()); if (ftT) ftT.textContent = tEl.textContent; } catch (e) { tEl.textContent = ''; } }
tick(); setInterval(tick, 20000);

/* ---------- tech cards ---------- */
const tcs = $('#tcs');
function renderTech() {
  const one = TECH.map(([m, n, k]) => `<span class="tk-i">${n}<small>${k}</small></span>`).join('');
  tcs.innerHTML = one + one.replace(/class="tk-i"/g, 'class="tk-i" aria-hidden="true"');
}

/* ---------- pointer-driven hovers ---------- */
document.addEventListener('pointermove', e => {
  const t = e.target.closest('.btn, .tc');
  if (!t) return;
  const r = t.getBoundingClientRect();
  t.style.setProperty('--x', ((e.clientX - r.left) / r.width * 100) + '%');
  t.style.setProperty('--y', ((e.clientY - r.top) / r.height * 100) + '%');
}, { passive: true });

/* ---------- process: the browser mock follows the step in view ---------- */
(function () {
  const pw = $('#pw'), list = $('#prl'); if (!pw || !list) return;
  const items = $$('.ps', list), URL = ['brief — call notes', 'wireframe.fig', 'figma.com/design/homepage', 'localhost:3000', 'yourbrand.com', 'yourbrand.com/report'];
  let cur = 0;
  function set(n) {
    if (n === cur) return; cur = n;
    pw.dataset.s = n;
    items.forEach((li, i) => li.classList.toggle('on', i === n - 1));
    $('#pwu').textContent = URL[n - 1];
    $('#prn').textContent = '0' + n;
    $('#prt').style.setProperty('--pg', (n / items.length).toFixed(4));
    const d = items[n - 1].querySelector('.ps-d'); $('#prd').textContent = d ? d.textContent : '';
  }
  set(1);
  const io = new IntersectionObserver(es => { es.forEach(e => { if (e.isIntersecting) set(+e.target.dataset.s); }); }, { rootMargin: '-45% 0px -45% 0px' });
  items.forEach(li => io.observe(li));
  items.forEach(li => $('.ps-b', li).addEventListener('click', () => set(+li.dataset.s)));
  addEventListener('langchange', () => { const n = cur; cur = 0; set(n); });
})();

/* ---------- nav indicator + active section ---------- */
const nav = $('.nav'), ind = nav && $('i', nav), links = nav ? $$('a', nav) : [];
function moveInd(a) {
  if (!a) { ind.style.opacity = 0; return; }
  ind.style.opacity = 1;
  ind.style.width = a.offsetWidth + 'px';
  ind.style.transform = `translateX(${a.offsetLeft}px)`;
}
let active = null;
links.forEach(a => a.addEventListener('mouseenter', () => moveInd(a)));
nav && nav.addEventListener('mouseleave', () => moveInd(active));
const secIO = new IntersectionObserver(es => {
  es.forEach(e => {
    if (!e.isIntersecting) return;
    const a = links.find(l => l.getAttribute('href') === '#' + e.target.id);
    links.forEach(l => l.classList.toggle('on', l === a));
    active = a || null;
    moveInd(active);
  });
}, { rootMargin: '-45% 0px -50% 0px' });
['work', 'services', 'ai', 'stack', 'process', 'about', 'faq', 'contact'].forEach(id => { const s = document.getElementById(id); if (s) secIO.observe(s); });

/* ---------- reveal ---------- */
const revIO = new IntersectionObserver(es => {
  es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); revIO.unobserve(e.target); } });
}, { rootMargin: '0px 0px -8% 0px', threshold: .08 });
$$('[data-r]').forEach(el => revIO.observe(el));

/* ---------- chat demo ---------- */
const msgs = $('#msgs'), qs = $('#qs'), cf = $('#cf'), ci = $('#ci');
let busy = false;
function add(text, who) {
  const m = document.createElement('div');
  m.className = 'm ' + who;
  m.textContent = text;
  msgs.appendChild(m);
  msgs.scrollTop = msgs.scrollHeight;
  return m;
}
function answer(q) {
  const d = MSG[lang];
  const hit = d.a.find(([re]) => re.test(q));
  return hit ? hit[1] : d.def;
}
function ask(q) {
  q = q.trim();
  if (!q || busy) return;
  busy = true;
  add(q, 'me');
  const t = document.createElement('div');
  t.className = 'm bot typing';
  t.innerHTML = '<i></i><i></i><i></i>';
  msgs.appendChild(t);
  msgs.scrollTop = msgs.scrollHeight;
  setTimeout(() => { t.remove(); add(answer(q), 'bot'); busy = false; }, reduce ? 200 : 900);
}
function resetChat() {
  msgs.innerHTML = '';
  add(MSG[lang].hi, 'bot');
  qs.innerHTML = '';
  MSG[lang].q.forEach(q => {
    const b = document.createElement('button');
    b.type = 'button';
    b.textContent = q;
    b.addEventListener('click', () => ask(q));
    qs.appendChild(b);
  });
}
cf.addEventListener('submit', e => { e.preventDefault(); ask(ci.value); ci.value = ''; });

/* ---------- lead form ---------- */
const lead = $('#lead'), note = $('#note');
lead.addEventListener('submit', e => {
  e.preventDefault();
  const n = $('#fn').value.trim(), c = $('#fc').value.trim();
  if (!n || !c) {
    note.textContent = lang === 'uk' ? 'Заповніть ім\'я та контакт.' : 'Please fill in your name and a contact.';
    (!n ? $('#fn') : $('#fc')).focus();
    return;
  }
  // Hook this up to your Telegram bot or backend. Until then the visitor is pointed to Telegram.
  note.textContent = lang === 'uk'
    ? 'Форма ще не підключена до сервера — напишіть мені в Telegram @bilan_valentyn.'
    : 'This form is not connected yet — please message me on Telegram @bilan_valentyn.';
});

/* ---------- 12-column grid overlay ---------- */
const gov = $('#gov'), gbtn = $('#gbtn');
function toggleGrid() {
  const on = !gov.classList.contains('on');
  gov.classList.toggle('on', on);
  gbtn.setAttribute('aria-pressed', String(on));
}
gbtn.addEventListener('click', toggleGrid);
addEventListener('keydown', e => {
  if ((e.key === 'g' || e.key === 'G') && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName) && !e.metaKey && !e.ctrlKey) toggleGrid();
});

/* ---------- mobile menu ---------- */
(function () {
  const b = $('#bgr'), m = $('#mnav'), de = document.documentElement; if (!b || !m) return;
  const set = v => { de.classList.toggle('mopen', v); b.setAttribute('aria-expanded', String(v)); m.setAttribute('aria-hidden', String(!v)); if (window.lenis) v ? lenis.stop() : lenis.start(); };
  b.addEventListener('click', () => set(!de.classList.contains('mopen')));
  m.addEventListener('click', e => { if (e.target.closest('a')) set(false); });
  addEventListener('keydown', e => { if (e.key === 'Escape') set(false); });
  addEventListener('resize', () => { if (innerWidth > 1100) set(false); });
})();

/* ---------- header scrim ---------- */
const hdr = $('.hdr');
const onScroll = () => hdr.classList.toggle('sc', scrollY > 40);
addEventListener('scroll', onScroll, { passive: true }); onScroll();

/* ---------- project calculator ---------- */
const CT = [
  { id: 'launch', form: 't1', p: 450, d: [7, 14], n: { en: 'Landing page', uk: 'Лендінг' }, s: { en: 'from $450', uk: 'від $450' },
    sz: [{ en: 'Up to 5 sections', uk: 'До 5 блоків' }, { en: '6–10 sections', uk: '6–10 блоків' }, { en: '10+ sections', uk: '10+ блоків' }] },
  { id: 'store', form: 't2', p: 1400, d: [21, 35], n: { en: 'Online store', uk: 'Інтернет-магазин' }, s: { en: 'from $1,400', uk: 'від $1 400' },
    sz: [{ en: 'Up to 50 products', uk: 'До 50 товарів' }, { en: '50–300 products', uk: '50–300 товарів' }, { en: '300+ products', uk: '300+ товарів' }] },
  { id: 'signature', form: 't3', p: 2200, d: [28, 42], n: { en: 'Creative website', uk: 'Креативний сайт' }, s: { en: 'from $2,200', uk: 'від $2 200' },
    sz: [{ en: 'Up to 5 pages', uk: 'До 5 сторінок' }, { en: '6–10 pages', uk: '6–10 сторінок' }, { en: '10+ pages', uk: '10+ сторінок' }] }
];
const CSZ = [[1, 1], [1.35, 1.25], [1.8, 1.5]];
const CLG = [{ v: 1, t: 0, n: { en: '1 language', uk: '1 мова' } }, { v: 1.2, t: .1, n: { en: '2 languages', uk: '2 мови' } }, { v: 1.35, t: .2, n: { en: '3+ languages', uk: '3+ мови' } }];
const CEX = [
  { id: 'ai', add: 350, mo: true, n: { en: 'AI assistant', uk: 'AI-асистент' }, s: { en: '+$350 + monthly', uk: '+$350 + щомісяця' } },
  { id: 'motion', pct: .2, n: { en: 'Advanced motion', uk: 'Розширена анімація' }, s: { en: '+20%', uk: '+20%' } },
  { id: 'copy', add: 150, n: { en: 'Copywriting', uk: 'Тексти' }, s: { en: '+$150', uk: '+$150' } },
  { id: 'seo', add: 200, n: { en: 'Extended SEO', uk: 'Розширене SEO' }, s: { en: '+$200', uk: '+$200' } },
  { id: 'care', care: 60, n: { en: 'Monthly care', uk: 'Підтримка' }, s: { en: '$60/mo', uk: '$60/міс' } }
];
const CTM = [{ id: 'std', n: { en: 'Standard', uk: 'Стандартно' }, s: { en: 'regular timeline', uk: 'звичайний термін' } }, { id: 'exp', n: { en: 'Express', uk: 'Експрес' }, s: { en: 'priority, about 2× faster', uk: 'пріоритет, приблизно вдвічі швидше' } }];
const CTX = { en: { once: 'one-time', days: 'days', weeks: 'weeks', none: '—', ai: 'AI plan', msg: 'Estimate from the calculator' },
              uk: { once: 'разово', days: 'днів', weeks: 'тижні', none: '—', ai: 'AI-план', msg: 'Оцінка з калькулятора' } };
const cs = { type: 0, size: 0, lang: 0, ex: new Set(), time: 0 };
function opt(name, i, type, checked, b, s2) { const id = `c-${name}-${i}`; return `<input type="${type}" name="c-${name}" id="${id}" value="${i}"${checked ? ' checked' : ''}><label for="${id}"><b>${b}</b>${s2 ? `<small>${s2}</small>` : ''}</label>`; }
function renderCalc() {
  $('#c-type').innerHTML = CT.map((t, i) => opt('type', i, 'radio', i === cs.type, t.n[lang], t.s[lang])).join('');
  $('#c-size').innerHTML = CT[cs.type].sz.map((z, i) => opt('size', i, 'radio', i === cs.size, z[lang])).join('');
  $('#c-lang').innerHTML = CLG.map((l, i) => opt('lang', i, 'radio', i === cs.lang, l.n[lang])).join('');
  $('#c-extra').innerHTML = CEX.map((e, i) => opt('extra', i, 'checkbox', cs.ex.has(i), e.n[lang], e.s[lang])).join('');
  $('#c-time').innerHTML = CTM.map((t, i) => opt('time', i, 'radio', i === cs.time, t.n[lang], t.s[lang])).join('');
  calcUpdate();
}
const r50 = v => Math.round(v / 50) * 50;
const money = v => '$' + (lang === 'uk' ? v.toLocaleString('uk-UA').replace(/ /g, ' ') : v.toLocaleString('en-US'));
let calcState = null;
function calcUpdate() {
  const t = CT[cs.type], [pm, tm] = CSZ[cs.size], L = CLG[cs.lang], x = CTX[lang];
  let base = t.p * pm * L.v, pct = 0, add = 0, care = 0, ai = false;
  cs.ex.forEach(i => { const e = CEX[i]; if (e.pct && !(e.id === 'motion' && t.id === 'signature')) pct += e.pct; if (e.add) add += e.add; if (e.care) care += e.care; if (e.mo) ai = true; });
  let total = base * (1 + pct) + add;
  let d0 = t.d[0] * tm * (1 + L.t), d1 = t.d[1] * tm * (1 + L.t);
  if (cs.time === 1) { total *= 1.3; d0 = Math.max(2, d0 * .3); d1 = Math.max(4, d1 * .5); }
  const lo = r50(total * .92), hi = r50(total * 1.15);
  const tl = d1 <= 12 ? `${Math.round(d0)}–${Math.round(d1)} ${x.days}` : `${Math.max(1, Math.round(d0 / 7))}–${Math.round(d1 / 7)} ${x.weeks}`;
  const mo = [care ? money(care) : '', ai ? x.ai : ''].filter(Boolean).join(' + ') || x.none;
  $('#c-sum').innerHTML = `${money(lo)} – ${money(hi)}<small>${x.once}</small>`;
  $('#c-tm').textContent = tl;
  $('#c-mo').textContent = mo;
  const tags = [t.n[lang], CT[cs.type].sz[cs.size][lang], L.n[lang]].concat([...cs.ex].map(i => CEX[i].n[lang])).concat(cs.time ? [CTM[1].n[lang]] : []);
  $('#c-inc').innerHTML = tags.map(v => `<span>${v}</span>`).join('');
  calcState = { lo, hi, tl, tags };
}
$('#calc').addEventListener('change', e => {
  const el = e.target, v = +el.value;
  if (el.name === 'c-type') { cs.type = v; cs.size = 0; renderCalc(); return; }
  if (el.name === 'c-size') cs.size = v;
  if (el.name === 'c-lang') cs.lang = v;
  if (el.name === 'c-extra') el.checked ? cs.ex.add(v) : cs.ex.delete(v);
  if (el.name === 'c-time') cs.time = v;
  calcUpdate();
});
$('#c-send').addEventListener('click', () => {
  if (!calcState) return;
  const r = document.getElementById(CT[cs.type].form); if (r) r.checked = true;
  const avg = (calcState.lo + calcState.hi) / 2;
  const b = document.getElementById(avg < 1000 ? 'b1' : avg <= 3000 ? 'b2' : 'b3'); if (b) b.checked = true;
  const u = document.getElementById('u1'); if (u) u.checked = cs.time === 1;
  const m = document.getElementById('fm');
  if (m) m.value = `${CTX[lang].msg}: ${calcState.tags.join(', ')} — ${money(calcState.lo)}–${money(calcState.hi)}, ${calcState.tl}.`;
});

/* ---------- site speed check (Google PageSpeed Insights) ---------- */
const ckf = $('#ckf'), ckMsg = $('#ck-msg'), ring = $('#ck-ring'), fg = $('#ck-fg');
const CKT = {
  en: { bad: 'Please enter a valid address, e.g. yourwebsite.com', run: 'Checking… it usually takes 10–30 seconds.', done: 'Done. Score from Google PageSpeed Insights', fail: 'Could not check this site right now. Google may be busy — try again in a minute.', aud: 'Free audit request for' },
  uk: { bad: 'Введіть коректну адресу, наприклад yourwebsite.com', run: 'Перевіряю… зазвичай це 10–30 секунд.', done: 'Готово. Оцінка Google PageSpeed Insights', fail: 'Зараз не вдалося перевірити сайт. Можливо, Google перевантажений — спробуйте за хвилину.', aud: 'Запит на безкоштовний аудит для' }
};
let lastUrl = '';
function setMet(id, a) {
  const el = document.getElementById(id);
  el.textContent = a && a.displayValue ? a.displayValue.replace(/ /g, ' ') : '—';
  el.className = !a || a.score == null ? '' : a.score >= .9 ? 'ok' : a.score >= .5 ? 'mid' : 'bad';
}
ckf.addEventListener('submit', async e => {
  e.preventDefault();
  let v = $('#ck-url').value.trim();
  if (!/^https?:\/\//i.test(v)) v = 'https://' + v;
  let u; try { u = new URL(v); } catch (er) { u = null; }
  if (!u || !/\./.test(u.hostname)) { ckMsg.className = 'chk-msg err'; ckMsg.textContent = CKT[lang].bad; return; }
  lastUrl = u.href;
  const strategy = ckf.querySelector('input[name=stg]:checked').value;
  ckMsg.className = 'chk-msg'; ckMsg.textContent = CKT[lang].run;
  ring.classList.add('loading'); $('#ck-score').textContent = '…';
  ['m-fcp', 'm-lcp', 'm-tbt', 'm-cls'].forEach(id => setMet(id, null));
  const ctl = new AbortController(); const to = setTimeout(() => ctl.abort(), 70000);
  try {
    const api = `https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=${encodeURIComponent(u.href)}&strategy=${strategy}&category=performance`;
    const res = await fetch(api, { signal: ctl.signal });
    if (!res.ok) throw new Error(res.status);
    const data = await res.json();
    const lr = data.lighthouseResult, sc = Math.round((lr.categories.performance.score || 0) * 100), A = lr.audits;
    ring.classList.remove('loading');
    fg.style.stroke = sc >= 90 ? '#43d39e' : sc >= 50 ? '#f5c451' : '#ff8a8a';
    fg.style.strokeDashoffset = 289 - 289 * sc / 100;
    $('#ck-score').textContent = sc;
    setMet('m-fcp', A['first-contentful-paint']); setMet('m-lcp', A['largest-contentful-paint']);
    setMet('m-tbt', A['total-blocking-time']); setMet('m-cls', A['cumulative-layout-shift']);
    ckMsg.textContent = `${CKT[lang].done} · ${u.hostname} · ${strategy}`;
  } catch (er) {
    ring.classList.remove('loading'); $('#ck-score').textContent = '—'; fg.style.strokeDashoffset = 289;
    ckMsg.className = 'chk-msg err'; ckMsg.textContent = CKT[lang].fail;
  } finally { clearTimeout(to); }
});
$('#ck-audit').addEventListener('click', () => {
  const m = document.getElementById('fm');
  if (m) m.value = `${CKT[lang].aud} ${lastUrl || $('#ck-url').value.trim() || '…'}`;
});

/* ---------- keep hero slider clear of the headline ---------- */
function fitHS() {
  hs.style.marginTop = ''; hs.classList.remove('narrow');
  if (innerWidth <= 1100) return;
  const l2 = $$('.hl .l')[1]; if (!l2) return;
  const hit = () => { const r = document.createRange(); r.selectNodeContents(l2); const a = r.getBoundingClientRect(), b = hs.getBoundingClientRect(); return a.right > b.left - 16 && a.bottom > b.top - 16; };
  if (!hit()) return;
  hs.classList.add('narrow');
  if (hit()) { hs.classList.remove('narrow'); hs.style.marginTop = '0px'; }
}
const heroEl = $('.hero');
function fitHero() {
  heroEl.style.setProperty('--k', 1); heroEl.style.setProperty('--ks', 1);
  fitHS();
  if (innerWidth <= 1100) return;
  const need = () => { heroEl.style.height = 'auto'; const h = heroEl.offsetHeight; heroEl.style.height = ''; return h; };
  let k = 1, guard = 0;
  while (need() > innerHeight && k > 0.62 && guard++ < 12) {
    k = +(k - 0.04).toFixed(2);
    heroEl.style.setProperty('--k', k);
    heroEl.style.setProperty('--ks', Math.max(.72, k));
    fitHS();
  }
}
let fitT;
addEventListener('resize', () => { clearTimeout(fitT); fitT = setTimeout(fitHero, 120); }, { passive: true });
if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitHero);

/* ---------- automation flow ---------- */
(() => {
  const box = $('#auf'), map = $('#aum'), svg = $('#aus'), core = $('#auc'), log = $('#aul');
  if (!box) return;
  const N = {}; $$('.au-n', map).forEach(n => { N[n.dataset.n] = n; });
  const INS = ['site', 'ig', 'tg', 'mail'], OUTS = ['crm', 'mgr', 'cli', 'own'];
  const EV = {
    en: [
      ['ig', ['crm', 'mgr'], 'New lead from Instagram → saved and sent to a manager'],
      ['tg', ['cli'], 'Price question at 23:40 → answered in 2 seconds'],
      ['site', ['cli', 'crm'], 'Delivery question on the website → AI replied instantly'],
      ['mail', ['crm', 'own'], 'New order → invoice created, stock updated'],
      ['site', ['mgr', 'crm'], 'Callback request → manager has it in 3 seconds'],
      ['tg', ['cli', 'crm'], 'Client asked about an order → status sent automatically'],
      ['mail', ['own'], 'Monday 09:00 → weekly sales report sent to the owner'],
      ['ig', ['cli'], 'Comment “price?” → reply sent in direct messages']
    ],
    uk: [
      ['ig', ['crm', 'mgr'], 'Нова заявка з Instagram → збережено й передано менеджеру'],
      ['tg', ['cli'], 'Питання про ціну о 23:40 → відповідь за 2 секунди'],
      ['site', ['cli', 'crm'], 'Питання про доставку на сайті → AI відповів миттєво'],
      ['mail', ['crm', 'own'], 'Нове замовлення → рахунок створено, залишки оновлено'],
      ['site', ['mgr', 'crm'], 'Запит на дзвінок → менеджер отримав за 3 секунди'],
      ['tg', ['cli', 'crm'], 'Клієнт спитав про замовлення → статус надіслано автоматично'],
      ['mail', ['own'], 'Понеділок 09:00 → звіт про продажі надіслано власнику'],
      ['ig', ['cli'], 'Коментар «ціна?» → відповідь надіслано в директ']
    ]
  };
  const NS = 'http://www.w3.org/2000/svg';
  let P = {}, ei = 0, run = false, timer = 0, cnt = 128, hrs = 6.4;
  const c1 = $('#auc1'), c3 = $('#auc3');

  function pt(el, side) {
    const m = map.getBoundingClientRect(), r = el.getBoundingClientRect();
    const x = side === 'l' ? r.left : side === 'r' ? r.right : r.left + r.width / 2;
    const y = side === 't' ? r.top : side === 'b' ? r.bottom : r.top + r.height / 2;
    return [x - m.left, y - m.top];
  }
  function curve(a, b, vert) {
    if (vert) { const my = (a[1] + b[1]) / 2; return `M${a[0]},${a[1]} C${a[0]},${my} ${b[0]},${my} ${b[0]},${b[1]}`; }
    const mx = (a[0] + b[0]) / 2; return `M${a[0]},${a[1]} C${mx},${a[1]} ${mx},${b[1]} ${b[0]},${b[1]}`;
  }
  function draw() {
    const m = map.getBoundingClientRect();
    svg.setAttribute('viewBox', `0 0 ${m.width} ${m.height}`);
    svg.innerHTML = ''; P = {};
    const vert = core.getBoundingClientRect().top > N.site.getBoundingClientRect().bottom;
    INS.forEach(k => { P[k] = mk(curve(pt(N[k], vert ? 'b' : 'r'), pt(core, vert ? 't' : 'l'), vert)); });
    OUTS.forEach(k => { P[k] = mk(curve(pt(core, vert ? 'b' : 'r'), pt(N[k], vert ? 't' : 'l'), vert)); });
  }
  function mk(d) { const p = document.createElementNS(NS, 'path'); p.setAttribute('d', d); svg.appendChild(p); return p; }

  function packet(base, dur) {
    return new Promise(res => {
      const L = base.getTotalLength(), seg = Math.min(70, L * .35);
      const p = document.createElementNS(NS, 'path');
      p.setAttribute('d', base.getAttribute('d')); p.setAttribute('class', 'pk');
      p.style.strokeDasharray = `${seg} ${L + seg}`;
      svg.appendChild(p);
      const t0 = performance.now();
      (function f(now) {
        const k = Math.min(1, (now - t0) / dur), e = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
        p.style.strokeDashoffset = String(seg - e * (L + seg));
        if (k < 1) requestAnimationFrame(f); else { p.remove(); res(); }
      })(t0);
    });
  }
  const flash = el => { el.classList.add('hit'); setTimeout(() => el.classList.remove('hit'), 1100); };
  function addLog(txt) {
    const d = new Date(), t = d.toLocaleTimeString('uk-UA', { hour: '2-digit', minute: '2-digit', second: '2-digit' });
    const li = document.createElement('li'); li.innerHTML = `<time>${t}</time><span></span>`; li.lastChild.textContent = txt;
    log.prepend(li); while (log.children.length > 3) log.lastChild.remove();
  }
  async function step() {
    if (!run) return;
    const [src, outs, txt] = EV[lang][ei++ % EV[lang].length];
    flash(N[src]);
    await packet(P[src], 900);
    core.classList.remove('beat'); void core.offsetWidth; core.classList.add('beat');
    await Promise.all(outs.map((o, i) => new Promise(r => setTimeout(r, i * 140)).then(() => packet(P[o], 850)).then(() => flash(N[o]))));
    addLog(txt);
    cnt += 1; hrs += .1; c1.textContent = cnt; c3.textContent = hrs.toFixed(1);
    if (run) timer = setTimeout(step, 700);
  }
  function seed() { log.innerHTML = ''; for (let i = 2; i >= 0; i--) addLog(EV[lang][(ei + 5 + i) % EV[lang].length][2]); }
  draw(); seed();
  addEventListener('resize', () => requestAnimationFrame(draw), { passive: true });
  addEventListener('langchange', () => requestAnimationFrame(() => { draw(); seed(); }));
  if (document.fonts) document.fonts.ready.then(draw);
  if (reduce) return;
  new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting && !run) { run = true; draw(); step(); }
    else if (!e.isIntersecting) { run = false; clearTimeout(timer); }
  }), { threshold: .25 }).observe(box);
})();

/* ---------- routine calculator ---------- */
(() => {
  const a = $('#lc1'), b = $('#lc2'), c = $('#lc3');
  if (!a) return;
  const money = v => '$' + Math.round(v).toLocaleString(lang === 'uk' ? 'uk-UA' : 'en-US').replace(/ /g, ' ');
  function calc() {
    [a, b, c].forEach(r => r.style.setProperty('--p', ((r.value - r.min) / (r.max - r.min) * 100) + '%'));
    const h = a.value * b.value * 22, m = h * c.value, y = m * 12, u = lang === 'uk' ? ' год' : ' h', yr = lang === 'uk' ? ' / рік' : ' / yr';
    $('#lco1').textContent = a.value; $('#lco2').textContent = b.value; $('#lco3').textContent = '$' + c.value;
    $('#lch').textContent = Math.round(h).toLocaleString('en-US').replace(/,/g, ' ') + u;
    $('#lcm').textContent = money(m); $('#lcy').textContent = money(y); $('#lcs').textContent = money(y / 2) + yr;
  }
  [a, b, c].forEach(r => r.addEventListener('input', calc));
  addEventListener('langchange', calc); calc();
  $('#lc-go').addEventListener('click', () => { const t = $('#t5'); if (t) t.checked = true; });
})();

/* ---------- init ---------- */
applyLang(lang);
requestAnimationFrame(() => document.body.classList.add('loaded'));
}


/* ---- Scroll accent: blue → violet (long) → acid yellow.
   Colour switches by zone and eases via a CSS transition (@property --sacc),
   so scrolling never forces a full-page restyle every frame. ---- */
(function () {
  const root = document.documentElement;
  // [zone starts at this page position 0..1, colour]
  const ZONES = [[0, '#6aa6ff'], [0.24, '#9d8cff'], [0.74, '#eafd06']];
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  let raf = 0, cur = -1;
  function paint() {
    raf = 0;
    const max = root.scrollHeight - innerHeight;
    const t = max > 0 ? Math.min(1, Math.max(0, scrollY / max)) : 0;
    let i = 0; while (i < ZONES.length - 1 && t >= ZONES[i + 1][0]) i++;
    if (i !== cur) { cur = i; root.style.setProperty('--sacc', ZONES[i][1]); }
  }
  addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(paint); }, { passive: true });
  addEventListener('resize', paint);
  paint();
})();

/* ---- Hover a case → the whole site takes that case's colour ---- */
(function () {
  if (!matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  const root = document.documentElement;
  let cur = null, scrolling = false, sT = 0, px = -1, py = -1;
  const set = t => {
    const el = t && t.closest ? t.closest('[data-c]') : null;
    if (el === cur) return;
    cur = el;
    if (el) { root.style.setProperty('--hov', el.dataset.c); root.classList.add('hov'); }
    else root.classList.remove('hov');
  };
  // While scrolling, cards slide under a still cursor; recolouring the whole site then causes jank.
  addEventListener('scroll', () => {
    scrolling = true; clearTimeout(sT);
    sT = setTimeout(() => { scrolling = false; if (px >= 0) set(document.elementFromPoint(px, py)); }, 160);
  }, { passive: true });
  document.addEventListener('pointermove', e => { px = e.clientX; py = e.clientY; }, { passive: true });
  document.addEventListener('pointerover', e => { if (!scrolling) set(e.target); });
  document.addEventListener('pointerleave', () => { cur = null; root.classList.remove('hov'); });
})();
