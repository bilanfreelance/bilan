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
  'nav.price': 'Ціни', 'nav.faq': 'Питання', 'nav.web': 'Створення сайтів', 'nav.shop': 'Інтернет-магазини', 'nav.land': 'Лендінги', 'nav.bots': 'AI чат-боти',
  'nav.speed': 'Тест швидкості сайту', 'nav.demo': 'AI-демо', 'work.swipe': 'Гортайте', 'fm.o6': 'безкоштовний розбір автоматизації',
  'hero.audit': 'Безкоштовний розбір: що у вашому бізнесі можна автоматизувати', 'hero.proof': '· 10 відгуків клієнтів, 0 спорів',
  'w.home': 'Головна', 'pr.crumb': 'Ціни', 'x.audit': 'Безкоштовна консультація', 'pr.calc': 'Калькулятор ціни', 'pr.h1': '<span class="l"><span class="mk">Ціни</span></span> <span class="l"><span class="ser">та</span> кошторис<span class="acc">.</span></span>',
  'pr.p': 'Стартові ціни на кожен пакет, калькулятор вашого проєкту за 20 секунд і чіткі кроки від брифу до запуску. Без прихованих платежів — точну ціну назву протягом 24 годин.',
  'sp.crumb': 'Тест швидкості сайту', 'sp.h': '<span class="l"><span class="mk">Тест</span> <span class="ser">швидкості</span></span> <span class="l">веб-сайту<span class="acc">.</span></span>',
  'sp.p': 'Безкоштовна перевірка через Google PageSpeed Insights: оцінка, перша відмальовка, основний контент і стабільність верстки будь-якого сайту — на мобільних і ПК. Повільні сторінки втрачають клієнтів ще до першого екрана.',
  'dm2.crumb': 'AI-демо', 'dm2.h': '<span class="l"><span class="mk">Спробуйте</span> AI-асистента</span> <span class="l"><span class="ser">прямо</span> зараз<span class="acc">.</span></span>',
  'dm2.p': 'Два живі демо: поставте асистенту сайту типове питання клієнта й подивіться, як одна нічна заявка проходить через бізнес без жодної ручної дії.',
  'rv.r1.n': "Роман Панасюк", 'rv.r1.p': "Редизайн pochoinke.pl", 'rv.r1.d': "вер 2026", 'rv.r1.t': "<p>Все відповідно до домовленостей. Рекомендую!</p>", 'rv.r1.pl': "PL → UA", 'rv.r2.n': "Роман Панасюк", 'rv.r2.p': "Виправлення посилань", 'rv.r2.d': "чер 2026", 'rv.r2.t': "<p>Все супер. Відповідає вимогам. Швидко і ефективно. Рекомендую.</p>", 'rv.r2.pl': "PL → UA", 'rv.r3.n': "Бахтіяр Ширін", 'rv.r3.p': "Корпоративний сайт AI-компанії (SIT.AZ)", 'rv.r3.d': "кві 2026", 'rv.r3.t': "<p>Було дуже приємно працювати з Валентином. <b>Він знає свою справу</b>, завжди допоможе, розуміючий і швидкий. Звернемося до нього ще раз, коли буде потрібно.</p>", 'rv.r4.n': "Роман Панасюк", 'rv.r4.p': "Лендінг на WordPress", 'rv.r4.d': "бер 2026", 'rv.r4.t': "<p>Все відповідно до домовленостей. Професійна робота в термін. Рекомендую.</p>", 'rv.r4.pl': "PL → UA", 'rv.r5.n': "Наталія М.", 'rv.r5.p': "Дизайн односторінкового сайту", 'rv.r5.d': "лют 2026", 'rv.r5.t': "<p>Усе добре, рекомендую до співпраці. Усе виконав гарно, <b>дизайн подобається.</b></p>", 'rv.r6.n': "Мілла Бойко", 'rv.r6.p': "Переклад сайту", 'rv.r6.d': "лют 2026", 'rv.r6.t': "<p><b>Чудовий виконавець!</b> Ще попрацюємо!</p>", 'rv.r7.n': "Роман Панасюк", 'rv.r7.p': "Лендінг на WordPress", 'rv.r7.d': "січ 2026", 'rv.r7.t': "<p>Все відповідно до домовленостей. Рекомендую!</p>", 'rv.r7.pl': "PL → UA", 'rv.r8.n': "Євген Шаповалов", 'rv.r8.p': "Лендінг для слюсарних послуг (mobile-first)", 'rv.r8.d': "січ 2026", 'rv.r8.t': "<p>Валентин — чудовий веб-розробник і справжній професіонал. Комунікація була на найвищому рівні: завжди на зв’язку, відповідав швидко та по суті.</p><p>Сподобалося, що роботу почали з дизайну у Figma — всі правки вносилися оперативно, без зайвих затримок. Після затвердження макетів Валентин швидко реалізував верстку: <b>сайт працює дуже швидко, сторінка «літає».</b></p><p>Окремо відзначу проактивність: допоміг з SSL і знайшов альтернативне рішення через Cloudflare, коли хостинг не надавав безкоштовний сертифікат. Видно глибоку експертизу і в розробці, і в організації процесу. З радістю попрацюю з Валентином знову :)</p>", 'rv.r9.n': "Роман Панасюк", 'rv.r9.p': "Лендінг на WordPress", 'rv.r9.d': "гру 2025", 'rv.r9.t': "<p>Все відповідно до домовленостей. Професійне виконання і в термін. Рекомендую.</p>", 'rv.r9.pl': "PL → UA", 'rv.r10.n': "Марина Швець", 'rv.r10.p': "Eywa — налаштування AI-автоматизації", 'rv.r10.d': "тра 2025", 'rv.r10.t': "<p>Дуже задоволена співпрацею, вся потрібна мені допомога була надана. Також <b>чудові та чіткі пояснення про роботу автоматизації.</b></p>", 'rv.l': "Відгуки клієнтів", 'rv.h': "Клієнти <span class=\"ser\">скажуть краще.</span>", 'rv.p': "<b>10 відгуків, 10 із 10 проєктів закрито успішно</b> — на Freelancehunt, де відгук може залишити лише замовник, який оплатив роботу.", 'rv.k1': "успішних проєктів", 'rv.k2': "арбітражів", 'rv.k3': "країни клієнтів", 'rv.cta': "Перевірити на Freelancehunt", 'rv.note': "Відгуки польських клієнтів перекладено з польської.",
  'nav.blog': 'Блог', 'ft.svc': 'Послуги', 'sv.web': 'Створення сайтів', 'sv.shop': 'Інтернет-магазини', 'sv.land': 'Лендінги', 'sv.bot': 'Чат-боти', 'sv.auto': 'AI-автоматизація', 'sv.blog': 'Блог',
  'au.more': 'Усе про AI-автоматизацію',
  'work.all': 'Усі 14 кейсів',
  'bx.l': 'Знайомо?', 'bx.h': 'Що змінюється <span class="ser">на автопілоті.</span>',
  'dm.l': 'Живий приклад', 'dm.h': 'Одна заявка. <span class="ser">Нуль ручної роботи.</span>', 'dm.p': 'Клієнт пише пізно ввечері. Подивіться, що відбувається, поки ваша команда спить.',
  'dm.shop': 'ТехноДім', 'dm.ch': 'Instagram · директ', 'dm.re': 'Ще раз',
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
  'lc.l': 'Безкоштовний розбір · 30 хв', 'lc.h': 'Скільки вам коштує <span class="ser">рутина?</span>',
  'lc.q1': 'Людей на ручній роботі', 'lc.q2': 'Годин рутини на людину за день', 'lc.q3': 'Вартість години роботи',
  'lc.r': 'Стільки ви платите за рутину щороку', 'lc.r1': 'Годин рутини на місяць', 'lc.r2': 'Вартість на місяць', 'lc.r3': 'Повернете, якщо автоматизувати половину',
  'lc.go': 'Отримати безкоштовний розбір',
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
  'ab.h': 'Привіт, я <span class="face"><img src="assets/valentyn-sm.webp" alt="Валентин Білан" width="456" height="540" loading="lazy"></span> Валентин. <span class="ser">Створюю стильні сайти</span> й автоматизацію бізнесу.',
  'ab.p1': 'Я вебдизайнер і розробник. Створюю <b>стильні сайти з виразною анімацією</b> — від першого ескізу у Figma до запуску — і <b>автоматизацію</b>, яка знімає рутину з вашої команди.',
  'ab.p2': 'Платформу обираю під задачу, а не навпаки: <b>кастомний код із простою адмінкою, WordPress чи Shopify</b>. У будь-якому разі ви отримуєте швидкий сайт, який редагуєте без мене. Клієнти з <b>України, Польщі та США.</b>',
  'f4': 'бал PageSpeed, на який орієнтуюсь',
  'pi1.t': 'Стильний дизайн і моушен', 'pi1.p': 'Жодних шаблонів. Кожен сайт має свій образ і анімацію.',
  'pi2.t': 'Код, що швидко вантажиться', 'pi2.p': 'Легкі сторінки, оптимізовані фото й шрифти.',
  'pi3.t': 'Бізнес на автопілоті', 'pi3.p': 'Заявки, відповіді й звіти, що працюють самі.',
  'fq.ab': 'Не знайшли свого питання?', 'fq.ap': 'Напишіть мені в Telegram — відповідаю протягом дня, зазвичай набагато швидше.', 'fq.btn': 'Запитати в Telegram',
  'q6': 'Що підготувати перед стартом?', 'a6': 'Лише вашу мету й кілька сайтів, які подобаються. Тексти, фото й структуру опрацюємо разом під час брифу.',
  'ct.l': 'Контакти · (07)', 'ct.24': '&lt; 24 год', 'ct.24s': 'Середній час відповіді. Перший крок — короткий дзвінок.',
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
  'c13.t': 'Брендингова агенція', 'c13.p': 'MEDUZA — глибоководний дім для сміливої агенції: світні медузи, фіолетовий скляний інтерфейс і плавний моушн.',
  'c12.t': 'Компанія AI-автоматизації', 'c12.p': 'SIT.AZ — шість AI-продуктів, одна історія на скролі: корпоративний сайт для AI-компанії з Баку трьома мовами.',
  'c2.t': 'Цифровий мікроскоп', 'c2.p': 'NEXUM M1 — десять порядків величини за один скрол: від пристрою до атома.',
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
  'ft.m': 'Вебдизайн · Розробка · Автоматизація бізнесу', 'ft.top': 'Нагору ↑', 'ft.priv': 'Конфіденційність', 'ft.ck': 'Налаштування cookie',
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
const SITE_LANG = document.documentElement.lang === 'uk' ? 'uk' : 'en';
const AB = document.documentElement.dataset.base || '';
let lang = SITE_LANG;

function applyLang(l, init) {
  lang = l;
  document.documentElement.lang = l === 'uk' ? 'uk' : 'en';
  const d = l === 'uk' ? UK : EN;
  if (!init) nodes.forEach(n => { const v = d[n.dataset.i]; if (v != null) n.innerHTML = v; });
  dispatchEvent(new Event('langchange'));
  if (!init) ph.forEach((n, i) => { n.placeholder = l === 'uk' ? (UK[n.dataset.ph] || PH_EN[i]) : PH_EN[i]; });
  $$('.lang button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.lang === l)));
  if ($('.hl')) $('.hl').setAttribute('aria-label', l === 'uk'
    ? 'Ваш бізнес, продажі, заявки й сайт — на автопілоті.'
    : 'Your business, sales, leads and website on autopilot.');
  if (tcs) renderTech();
  if (sel) resetRot(); else { renderFT(); if (pl && pp) renderPkgs(); }
  if (msgs) resetChat();
  if (typeof renderCalc === 'function' && document.getElementById('c-type')) renderCalc();
  if (typeof fitHero === 'function') requestAnimationFrame(fitHero);
  store.set('lang', l);
}
$$('.lang button').forEach(b => b.addEventListener('click', () => { if (b.dataset.lang === lang) return; if (window.bdGoLang) bdGoLang(b.dataset.lang, l => applyLang(l)); else applyLang(b.dataset.lang); }));

/* ---------- packages ---------- */
const CHECK = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m3 8.5 3 3 7-7"/></svg>';
const PKG = [
  { id: 'launch', form: 't1', name: 'Launch',
    en: { k: 'landing page', pr: 'from $450', tm: '1–2 weeks', xp: 'Express launch available', ds: 'A focused landing page for a product, service or ad campaign. One goal: turn visitors into leads.',
      inc: ['Custom design for desktop & mobile', 'Scroll animation', 'Leads → Telegram & client base automatically', 'Basic SEO & analytics', 'PageSpeed 90+'], fr: 'Product launches, ad campaigns, new services.' },
    uk: { k: 'лендінг', pr: 'від $450', tm: '1–2 тижні', xp: 'Можливий експрес-запуск', ds: 'Лендінг для продукту, послуги чи рекламної кампанії. Одна мета — перетворити відвідувачів на заявки.',
      inc: ['Індивідуальний дизайн для десктопа й мобільних', 'Анімація на скролі', 'Заявки автоматично → Telegram і база клієнтів', 'Базове SEO й аналітика', 'PageSpeed 90+'], fr: 'Запуск продукту, рекламні кампанії, нові послуги.' } },
  { id: 'store', form: 't2', name: 'Store',
    en: { k: 'online shop', pr: 'from $1,400', tm: '3–5 weeks', xp: 'Express launch available', ds: 'A WooCommerce or Shopify store you can run on your own — from catalog to delivery.',
      inc: ['Catalog, filters, cart & checkout', 'Online payments', 'Nova Poshta / InPost delivery', 'Order & stock automation', 'Simple admin + training'], fr: 'Brands, shops and Instagram stores moving to their own site.' },
    uk: { k: 'інтернет-магазин', pr: 'від $1 400', tm: '3–5 тижнів', xp: 'Можливий експрес-запуск', ds: 'Магазин на WooCommerce чи Shopify, яким ви керуєте самі — від каталогу до доставки.',
      inc: ['Каталог, фільтри, кошик і оформлення', 'Онлайн-оплата', 'Доставка Новою поштою / InPost', 'Автоматизація замовлень і залишків', 'Проста адмінка + навчання'], fr: 'Бренди, магазини та Instagram-магазини, що переходять на власний сайт.' } },
  { id: 'signature', form: 't3', name: 'Signature', badge: { en: 'Flagship', uk: 'Флагман' },
    en: { k: 'creative website', pr: 'from $2,200', tm: '4–6 weeks', ds: 'A premium multi-page website with motion — the one people remember and share.',
      inc: ['Unique art direction', 'Scroll storytelling', 'Custom interactions & cursor', 'Page transitions', 'Multi-page with CMS'], fr: 'Studios, architects and premium brands.' },
    uk: { k: 'креативний сайт', pr: 'від $2 200', tm: '4–6 тижнів', ds: 'Преміальний багатосторінковий сайт з анімацією — той, який запам\'ятовують і яким діляться.',
      inc: ['Унікальний арт-дирекшн', 'Сторітелінг на скролі', 'Нестандартні взаємодії й курсор', 'Переходи між сторінками', 'Багатосторінковий з CMS'], fr: 'Студії, архітектори та преміальні бренди.' } },
  { id: 'autopilot', form: 't5', name: 'Autopilot', badge: { en: 'New', uk: 'Новинка' },
    en: { k: 'business automation', pr: 'from $500', tm: '1–3 weeks', ds: 'Routine that runs itself: leads from every channel in one place, instant replies, reminders and reports — without extra staff.',
      inc: ['Free 30-min process review', 'Leads from all channels in one base', 'AI assistant for typical questions', 'Order, payment & stock notifications', 'Weekly report on your phone'], fr: 'Shops, services and teams buried in repetitive work.' },
    uk: { k: 'автоматизація бізнесу', pr: 'від $500', tm: '1–3 тижні', ds: 'Рутина, що працює сама: заявки з усіх каналів в одному місці, миттєві відповіді, нагадування й звіти — без нових працівників.',
      inc: ['Безкоштовний розбір процесів (30 хв)', 'Заявки з усіх каналів в одній базі', 'AI-асистент для типових питань', 'Сповіщення про замовлення, оплати й залишки', 'Щотижневий звіт вам на телефон'], fr: 'Магазини, сервіси й команди, які тонуть у повторюваній роботі.' } },
  { id: 'care', form: null, name: 'Care',
    en: { k: 'site & automation care', pr: 'from $60/mo', tm: 'ongoing', ds: 'Your site and automations keep working, stay fast and get better — and every week you get a short report.',
      inc: ['Hosting, updates & backups', 'Automations monitored & tuned', 'Small edits and new scenarios', 'Uptime monitoring', 'Weekly Telegram report'], fr: 'Any site or automation after launch.' },
    uk: { k: 'супровід сайту й автоматизацій', pr: 'від $60/міс', tm: 'постійно', ds: 'Сайт і автоматизації працюють без збоїв, залишаються швидкими й стають кращими — а щотижня ви отримуєте короткий звіт.',
      inc: ['Хостинг, оновлення й бекапи', 'Моніторинг і налаштування автоматизацій', 'Дрібні правки й нові сценарії', 'Моніторинг доступності', 'Щотижневий звіт у Telegram'], fr: 'Будь-який сайт чи автоматизація після запуску.' } }
];
const PKL = { launch: 'landing-page.html', store: 'online-store.html', signature: 'websites.html', autopilot: 'automation.html' };
const T = { en: { inc: "What's included", fr: 'Best for', tm: 'Timeline', ch: 'Choose', start: 'Starting price', more: 'Learn more', prev: 'Previous package', next: 'Next package' },
            uk: { inc: 'Що входить', fr: 'Для кого', tm: 'Термін', ch: 'Обрати', start: 'Стартова ціна', more: 'Детальніше', prev: 'Попередній пакет', next: 'Наступний пакет' } };
const pl = $('#pl'), pp = $('#pp');
let pi = 3;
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
  <div class="pp-bot anim"><div class="price"><span>${t.start}</span><b>${d.pr}</b>${PKL[p.id] ? `<a class="link pk-more" href="${PKL[p.id]}">${t.more} →</a>` : ''}</div>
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
if (pl && pp) {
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
}

/* ---------- hero: typed word + services index ---------- */
const sel = $('#sel'), hl = $('#hl');
let wi = 0, tTimer = null, tGen = 0;
const HOLD = 2600;

/* ---------- hero cases slider ---------- */
const CASES = [
  ['SIT.AZ', 'img:assets/cases/sitaz/cover-sm.webp', { en: 'AI company website · client', uk: 'Сайт AI-компанії · клієнт' }, 'case-sitaz.html', '#4b9fff'],
  ['IMMORTALITY', 'img:assets/cases/immortality/cover-sm.webp?v=2', { en: 'Creative agency website · concept', uk: 'Сайт креативної агенції · концепт' }, 'case-immortality.html', '#eafd06'],
  ['RONIN', 'img:assets/cases/ronin/cover-sm.webp', { en: 'Creative studio website · concept', uk: 'Сайт креативної студії · концепт' }, 'case-ronin.html', '#e30100'],
  ['GRAFFITON', 'img:assets/cases/graffiton/cover-sm.webp', { en: 'Creative studio website · concept', uk: 'Сайт креативної студії · концепт' }, 'case-graffiton.html', '#f7ff37'],
  ['NOX', 'img:assets/cases/nox/cover-sm.webp', { en: 'AI camera landing · concept', uk: 'Лендінг AI-камери · концепт' }, 'case-nox.html', '#f59e33'],
  ['VECTRA', 'img:assets/cases/vectra/cover-sm.webp', { en: 'FPV drone landing · concept', uk: 'Лендінг FPV-дрона · концепт' }, 'case-vectra.html', '#e5322d'],
  ['AKUMORI', 'img:assets/cases/akumori/cover-sm.webp', { en: 'Streetwear drop · concept', uk: 'Дроп стрітвіру · концепт' }, 'case-akumori.html', '#d62329'],
  ['NERVE', 'img:assets/cases/nerve/hero-sm.webp', { en: 'Creative studio website · concept', uk: 'Сайт креативної студії · концепт' }, 'case-nerve.html', '#ff2e63'],
  ['MONOLIT', 'img:assets/cases/monolit/cover-sm.webp', { en: 'Design & build studio · concept', uk: 'Студія design & build · концепт' }, 'case-monolit.html', '#ecebe6'],
  ['NEXUM M1', 'img:assets/cases/nexum/cover-sm.webp', { en: 'Digital microscope landing · concept', uk: 'Лендінг цифрового мікроскопа · концепт' }, 'case-nexum.html', '#ff6b35'],
  ['MEDUZA', 'img:assets/cases/meduza/cover-sm.webp', { en: 'Branding agency website · concept', uk: 'Сайт брендингової агенції · концепт' }, 'case-meduza.html', '#a597ff'],
  ['SYNTHMIND', 'img:assets/cases/synthmind/cover-sm.webp', { en: 'NFT collection landing · concept', uk: 'Лендінг NFT-колекції · концепт' }, 'case-synthmind.html', '#ff5cb4'],
  ['BILAN DESIGN', 'img:assets/cases/bilan/cover-sm.webp', { en: 'Designer portfolio website · own project', uk: 'Сайт-портфоліо дизайнера · власний проєкт' }, 'case-bilan.html', '#b47bc6'],
  ['Wooooo', 'img:assets/cases/wooooo/cover-sm.webp', { en: 'Branding & motion agency · concept', uk: 'Агенція брендингу й моушну · концепт' }, 'case-wooooo.html', '#9b5cff']
];
$$('#work .case').forEach((c, i) => { c.id = 'case-' + (i + 1); });
const hs = $('#hs'), hst = $('#hst'), hsb = $('#hsb'), hsc = $('#hsc');
const SLIDE = 5000;
let hi = 0, hsTimer = null, hsPaused = false;
const GO = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>';
function renderHS() {
  const lbl = lang === 'uk' ? 'Кейс' : 'Case';
  hst.innerHTML = CASES.map(([n, art, sub, url, col], i) => `<a class="hs-c${i === hi ? ' cur' : ''}" data-c="${col}" href="${url || '#case-' + (i + 1)}"><div class="cv">${art.startsWith('img:') ? `<img class="art" src="${AB}${art.slice(4).replace('-sm.webp', '-th.webp')}" srcset="${AB}${art.slice(4).replace('-sm.webp', '-th.webp')} 800w, ${AB}${art.slice(4)} 1200w" sizes="(max-width:900px) 66vw, 23vw" alt="${n} — ${sub[lang]}" loading="lazy" decoding="async" style="width:100%;height:100%;object-fit:cover">` : `<div class="art ${art}"></div><div class="nm"${art === 'a3' ? ' style="color:#0b0b0b"' : ''}>${n}</div>`}<div class="tg"><span>${lbl} ${String(i + 1).padStart(2, "0")}</span></div></div><div class="row3"><div class="r2"><b>${n}</b><small>${sub[lang]}</small></div><span class="go2" aria-hidden="true">${GO}</span></div></a>`).join('');
  hsb.innerHTML = CASES.map((c, i) => `<button type="button" aria-label="${lbl} ${i + 1}"></button>`).join('');
  markHS(false);
}
function renderFT() {
  const tr = $('#fttr'); if (!tr) return;
  const lbl = lang === 'uk' ? 'Кейс' : 'Case';
  const card = ([n, art, sub, url, col], i, dup) => `<a class="ft-k" data-c="${col}" href="${url || '#case-' + (i + 1)}"${dup ? ' tabindex="-1" aria-hidden="true"' : ''}><div class="cv">${art.startsWith('img:') ? `<img class="art" src="${AB}${art.slice(4).replace('-sm.webp', '-th.webp')}" srcset="${AB}${art.slice(4).replace('-sm.webp', '-th.webp')} 800w, ${AB}${art.slice(4)} 1200w" sizes="(max-width:900px) 66vw, 23vw" alt="${n} — ${sub[lang]}" loading="lazy" decoding="async" style="width:100%;height:100%;object-fit:cover">` : `<div class="art ${art}"></div><div class="nm"${art === 'a3' ? ' style="color:#0b0b0b"' : ''}>${n}</div>`}<div class="tg"><span>${lbl} ${String(i + 1).padStart(2, "0")}</span></div></div><div class="rw"><span><b>${n}</b><br>${sub[lang]}</span><span class="go2" aria-hidden="true">${GO}</span></div></a>`;
  tr.innerHTML = CASES.map((c, i) => card(c, i, false)).join('') + CASES.map((c, i) => card(c, i, true)).join('');
}
function markHS(scroll) {
  $$('.hs-c', hst).forEach((c, i) => c.classList.toggle('cur', i === hi));
  $$('button', hsb).forEach((b, i) => { b.classList.remove('on'); b.classList.toggle('done', i < hi); });
  const cur = $$('button', hsb)[hi];
  if (cur && !reduce) { void cur.offsetWidth; cur.style.setProperty('--dur', SLIDE + 'ms'); cur.classList.add('on'); }
  else if (cur) cur.classList.add('done');
  hsc.innerHTML = `<b>${String(hi + 1).padStart(2, '0')}</b> / ${String(CASES.length).padStart(2, '0')}`;
  if (scroll) { const c = $$('.hs-c', hst)[hi]; hst.scrollTo({ left: c.offsetLeft - hst.offsetLeft, behavior: reduce ? 'auto' : 'smooth' }); }
}
function goHS(i) { hi = (i + CASES.length) % CASES.length; markHS(true); armHS(); }
function armHS() { clearTimeout(hsTimer); if (!reduce && !hsPaused) hsTimer = setTimeout(() => goHS(hi + 1), SLIDE); }
if (hs) {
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
const hsIO = new IntersectionObserver(es => { es.forEach(e => pause(!e.isIntersecting)); });
hsIO.observe(hs);
}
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
if (tEl) { tick(); setInterval(tick, 20000); }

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
const nav = $('.nav'), ind = nav && $('i', nav), links = nav ? $$(':scope > a, :scope > .dd > .dd-t', nav) : [];
function moveInd(a) {
  if (!a) { ind.style.opacity = 0; return; }
  ind.style.opacity = 1;
  const r = a.getBoundingClientRect(), n = nav.getBoundingClientRect();
  ind.style.width = r.width + 'px';
  ind.style.transform = `translateX(${r.left - n.left - nav.clientLeft}px)`;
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
['work', 'services', 'automation', 'ai', 'stack', 'process', 'about', 'reviews', 'faq', 'contact'].forEach(id => { const s = document.getElementById(id); if (s) secIO.observe(s); });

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
if (cf) cf.addEventListener('submit', e => { e.preventDefault(); ask(ci.value); ci.value = ''; });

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
    sz: [{ en: 'Up to 5 pages', uk: 'До 5 сторінок' }, { en: '6–10 pages', uk: '6–10 сторінок' }, { en: '10+ pages', uk: '10+ сторінок' }] },
  { id: 'autopilot', form: 't5', p: 500, d: [7, 21], n: { en: 'Business automation', uk: 'Автоматизація бізнесу' }, s: { en: 'from $500', uk: 'від $500' },
    sz: [{ en: '1–2 processes', uk: '1–2 процеси' }, { en: '3–5 processes', uk: '3–5 процесів' }, { en: 'Full system, 6+', uk: 'Уся система, 6+' }] }
];
const CSZ = [[1, 1], [1.35, 1.25], [1.8, 1.5]];
const CLG = [{ v: 1, t: 0, n: { en: '1 language', uk: '1 мова' } }, { v: 1.2, t: .1, n: { en: '2 languages', uk: '2 мови' } }, { v: 1.35, t: .2, n: { en: '3+ languages', uk: '3+ мови' } }];
const CEX = [
  { id: 'ai', add: 350, mo: true, n: { en: 'AI assistant', uk: 'AI-асистент' }, s: { en: '+$350 + monthly', uk: '+$350 + щомісяця' } },
  { id: 'auto', add: 250, n: { en: 'Lead & order automation', uk: 'Автоматизація заявок і замовлень' }, s: { en: '+$250', uk: '+$250' } },
  { id: 'motion', pct: .2, n: { en: 'Advanced motion', uk: 'Розширена анімація' }, s: { en: '+20%', uk: '+20%' } },
  { id: 'copy', add: 150, n: { en: 'Copywriting', uk: 'Тексти' }, s: { en: '+$150', uk: '+$150' } },
  { id: 'seo', add: 200, n: { en: 'Extended SEO', uk: 'Розширене SEO' }, s: { en: '+$200', uk: '+$200' } },
  { id: 'care', care: 60, n: { en: 'Monthly care', uk: 'Супровід' }, s: { en: '$60/mo', uk: '$60/міс' } }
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
if ($('#calc')) $('#calc').addEventListener('change', e => {
  const el = e.target, v = +el.value;
  if (el.name === 'c-type') { cs.type = v; cs.size = 0; renderCalc(); return; }
  if (el.name === 'c-size') cs.size = v;
  if (el.name === 'c-lang') cs.lang = v;
  if (el.name === 'c-extra') el.checked ? cs.ex.add(v) : cs.ex.delete(v);
  if (el.name === 'c-time') cs.time = v;
  calcUpdate();
});
if ($('#c-send')) $('#c-send').addEventListener('click', () => {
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
if (ckf) ckf.addEventListener('submit', async e => {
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
if ($('#ck-audit')) $('#ck-audit').addEventListener('click', () => {
  const m = document.getElementById('fm');
  if (m) m.value = `${CKT[lang].aud} ${lastUrl || $('#ck-url').value.trim() || '…'}`;
});

/* ---------- keep hero slider clear of the headline ---------- */
function fitHS() {
  if (!hs) return;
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
  if (!heroEl) return;
  heroEl.style.setProperty('--k', 1); heroEl.style.setProperty('--ks', 1);
  fitHS();
  if (innerWidth <= 1100) return;
  // the H1 keeps the size every page shares; on short screens only the case slider shrinks, then the hero may grow
  heroEl.style.height = '';
  const need = () => { heroEl.style.height = 'auto'; const h = heroEl.offsetHeight; heroEl.style.height = ''; return h; };
  let k = 1, guard = 0;
  while (need() > innerHeight + 1 && k > 0.72 && guard++ < 8) {
    k = +(k - 0.04).toFixed(2);
    heroEl.style.setProperty('--ks', k);
    fitHS();
  }
  if (need() > innerHeight + 1) heroEl.style.height = 'auto';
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
  $('#lc-go').addEventListener('click', () => {
    const t = $('#t6') || $('#t5'); if (t) t.checked = true;
    const m = $('#fm'); if (m && !m.value.trim()) m.value = (lang === 'uk'
      ? `Хочу безкоштовний розбір. ${a.value} людей × ${b.value} год рутини на день, година ≈ $${c.value} → ${$('#lcy').textContent} на рік.`
      : `I'd like a free review. ${a.value} people × ${b.value} h of routine a day, hour ≈ $${c.value} → ${$('#lcy').textContent} a year.`);
  });
})();

/* ---------- automation bento: live mini-scenes ---------- */
(() => {
  const root = $('#bx');
  if (!root) return;
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const C = {
    en: [
      { was: 'Leads get lost between Instagram, Telegram and calls', t: 'Every request lands <b>in one place</b>', v: 'inbox' },
      { was: 'Managers answer the same questions all day', t: 'AI replies <b>in a second</b>, people handle the rest', v: 'chat' },
      { was: 'A client writes at night and buys elsewhere by morning', t: 'Replies <b>24/7</b> — nights and weekends too', v: 'day' },
      { was: 'Reports are built by hand in Excel', t: 'The weekly report <b>arrives by itself</b>', v: 'rep' },
      { was: 'Past clients forget about you', t: 'Smart reminders <b>bring them back</b>', v: 'ret' },
      { was: 'Stock on the site and in the warehouse don’t match', t: 'Stock and orders <b>sync on their own</b>', v: 'stk' }
    ],
    uk: [
      { was: 'Заявки губляться між Instagram, Telegram і дзвінками', t: 'Кожна заявка — <b>в одному місці</b>', v: 'inbox' },
      { was: 'Менеджер цілий день відповідає на ті самі питання', t: 'AI відповідає <b>за секунду</b>, люди — на складне', v: 'chat' },
      { was: 'Клієнт пише вночі, а зранку купує в конкурента', t: 'Відповіді <b>24/7</b> — і вночі, і у вихідні', v: 'day' },
      { was: 'Звіти збирають вручну в Excel', t: 'Тижневий звіт <b>приходить сам</b>', v: 'rep' },
      { was: 'Старі клієнти про вас забувають', t: 'Розумні нагадування <b>повертають клієнтів</b>', v: 'ret' },
      { was: 'Залишки на сайті й на складі не збігаються', t: 'Склад і замовлення <b>синхронізуються самі</b>', v: 'stk' }
    ]
  };
  const D = {
    en: {
      inbox: [['IG', 'Olena · washing machine'], ['TG', 'Max · fridge delivery?'], ['☎', 'Callback · 2 min ago'], ['WEB', 'Order #1048 · kettle'], ['IG', 'Iryna · price for TV 55"']],
      inboxT: 'All leads', now: 'now',
      chat: [['Do you deliver to Lutsk?', 'Yes, tomorrow. Free from $250 🚚'], ['Is the 7 kg washer in stock?', '3 models in stock, from $329'], ['Can I pay on delivery?', 'Sure — cash or card on delivery']],
      sec: 's', day: ['replied today', 'at night'], ax: ['00:00', '08:00', '12:00', '20:00', '24:00'], night: 'night',
      rep: ['Weekly report', 'Mon 09:00', 'Revenue', 'Leads', 'Top: washing machines'],
      ret: [['Oksana', '94 days since last order'], ['Petro', '61 days since last order'], ['Natalia', '120 days since last order']], st: ['waiting', 'reminder sent', 'came back'],
      stk: ['Warehouse', 'Website', 'pcs', 'Order', 'synced in', 'Delivery'],
    },
    uk: {
      inbox: [['IG', 'Олена · пральна машина'], ['TG', 'Максим · доставка холодильника?'], ['☎', 'Передзвонити · 2 хв тому'], ['WEB', 'Замовлення #1048 · чайник'], ['IG', 'Ірина · ціна на ТВ 55"']],
      inboxT: 'Усі заявки', now: 'щойно',
      chat: [['Доставляєте в Луцьк?', 'Так, завтра. Безкоштовно від 10 000 ₴ 🚚'], ['Є пральна машина на 7 кг?', 'Є 3 моделі, від 13 499 ₴'], ['Можна оплатити при отриманні?', 'Так — готівкою чи карткою кур’єру']],
      sec: 'с', day: ['відповідей сьогодні', 'вночі'], ax: ['00:00', '08:00', '12:00', '20:00', '24:00'], night: 'ніч',
      rep: ['Тижневий звіт', 'Пн 09:00', 'Виручка', 'Заявки', 'Топ: пральні машини'],
      ret: [['Оксана', '94 дні від останньої покупки'], ['Петро', '61 день від останньої покупки'], ['Наталія', '120 днів від останньої покупки']], st: ['очікує', 'нагадування надіслано', 'повернулась'],
      stk: ['Склад', 'Сайт', 'шт', 'Замовлення', 'синхронізовано за', 'Поставка'],
    }
  };
  let gen = 0;
  const live = new Map(); // card -> running?
  const alive = (g, el) => g === gen && live.get(el);

  const scenes = {
    async inbox(v, g, card) {
      const d = D[lang], S = ['IG', 'TG', '☎', 'WEB'];
      v.innerHTML = `<div class="v-inbox"><div class="src">${S.map(s => `<span class="bv-chip" data-s="${s}"><i>${s}</i>${s === 'IG' ? 'Instagram' : s === 'TG' ? 'Telegram' : s === '☎' ? (lang === 'uk' ? 'Дзвінок' : 'Call') : (lang === 'uk' ? 'Сайт' : 'Website')}</span>`).join('')}</div><div class="box2"><div class="bv-tag"><span>${d.inboxT}</span><b id="n">0</b></div><div class="ls"></div></div></div>`;
      const ls = $('.ls', v), n = $('#n', v); let k = 0, c = 0;
      while (alive(g, card)) {
        const [s, txt] = d.inbox[k++ % d.inbox.length], chip = $(`[data-s="${s}"]`, v);
        chip.classList.add('hit');
        const vr = v.getBoundingClientRect(), a = chip.getBoundingClientRect(), b = ls.getBoundingClientRect();
        const dot = document.createElement('span'); dot.className = 'fly'; dot.style.left = dot.style.top = '0'; v.appendChild(dot);
        const x0 = a.right - vr.left, y0 = a.top + a.height / 2 - vr.top, x1 = b.left - vr.left + 20, y1 = b.top - vr.top + 18;
        dot.animate([{ transform: `translate(${x0}px,${y0}px)` }, { transform: `translate(${(x0 + x1) / 2}px,${Math.min(y0, y1) - 20}px)`, offset: .5 }, { transform: `translate(${x1}px,${y1}px)` }], { duration: 700, easing: 'cubic-bezier(.5,0,.2,1)', fill: 'forwards' });
        await sleep(700); dot.remove(); chip.classList.remove('hit');
        const r = document.createElement('div'); r.className = 'row'; r.innerHTML = `<i>${s}</i><span></span><small>${d.now}</small>`; r.children[1].textContent = txt;
        ls.prepend(r); while (ls.children.length > 3) ls.lastChild.remove();
        n.textContent = ++c;
        await sleep(1100);
      }
    },
    async chat(v, g, card) {
      const d = D[lang]; v.innerHTML = '<div class="v-chat"></div>'; const w = v.firstChild; let k = 0;
      const add = (cls, html) => { const b = document.createElement('div'); b.className = 'b ' + cls; b.innerHTML = html; w.appendChild(b); while (w.children.length > 4) w.firstChild.remove(); return b; };
      while (alive(g, card)) {
        const [q, a] = d.chat[k++ % d.chat.length];
        add('c', '').textContent = q; await sleep(700);
        const ty = add('a ty', '<i></i><i></i><i></i>'); await sleep(800); ty.remove();
        const t = (0.6 + Math.random() * .6).toFixed(1);
        const b = add('a', ''); b.textContent = a; b.insertAdjacentHTML('beforeend', `<small>AI · ${t} ${d.sec}</small>`);
        await sleep(1900);
      }
    },
    async day(v, g, card) {
      const d = D[lang];
      const dots = Array.from({ length: 16 }, () => Math.random() * 98 + 1).sort((a, b) => a - b);
      v.innerHTML = `<div class="v-day"><div class="hd"><span class="bv-tag">${d.day[0]}</span><b><span class="c1">0</span> · <em class="c2">0</em> <small class="bv-tag">${d.day[1]}</small></b></div><div class="tl"><span class="mn" style="left:10px">☾ ${d.night}</span><span class="mn" style="right:10px">☾ ${d.night}</span>${dots.map(p => `<i class="d" style="left:${p}%;top:${30 + Math.random() * 45}%"></i>`).join('')}<span class="ph"></span></div><div class="ax">${d.ax.map(x => `<span>${x}</span>`).join('')}</div></div>`;
      const ph = $('.ph', v), ds = $$('.d', v), c1 = $('.c1', v), c2 = $('.c2', v);
      while (alive(g, card)) {
        ds.forEach(x => x.classList.remove('ok')); c1.textContent = c2.textContent = 0;
        let n1 = 0, n2 = 0; const t0 = performance.now(), dur = 6000, W = ph.parentNode.clientWidth;
        await new Promise(res => { (function f(now) {
          if (!alive(g, card)) return res();
          const p = Math.min(1, (now - t0) / dur) * 100; ph.style.transform = `translateX(${p / 100 * W}px)`;
          ds.forEach((x, i) => { if (!x.classList.contains('ok') && dots[i] <= p) { x.classList.add('ok'); n1++; if (dots[i] < 33.3 || dots[i] > 83.3) n2++; c1.textContent = n1; c2.textContent = n2; } });
          p < 100 ? requestAnimationFrame(f) : res();
        })(t0); });
        await sleep(1500);
      }
    },
    async rep(v, g, card) {
      const d = D[lang];
      v.innerHTML = `<div class="v-rep"><div class="nt"><span class="ic">%</span><b>${d.rep[0]}<small>${d.rep[1]}</small></b><span class="tx"></span></div><div class="ch">${'<i></i>'.repeat(9)}</div></div>`;
      const bars = $$('.ch i', v), nt = $('.nt', v), tx = $('.tx', v);
      while (alive(g, card)) {
        nt.classList.remove('in'); bars.forEach(b => { b.style.setProperty('--h', '.04'); b.classList.remove('hi'); });
        await sleep(600);
        let h = 25 + Math.random() * 15;
        bars.forEach((b, i) => setTimeout(() => { h = Math.min(96, h + Math.random() * 14 - 3); b.style.setProperty('--h', (h / 100).toFixed(3)); if (i === bars.length - 1) b.classList.add('hi'); }, i * 110));
        await sleep(1500);
        const rv = 12 + Math.round(Math.random() * 14), ld = 110 + Math.round(Math.random() * 60);
        tx.innerHTML = `${d.rep[2]} <em>+${rv}%</em> · ${d.rep[3]} <em>${ld}</em> · ${d.rep[4]}`;
        nt.classList.add('in');
        await sleep(3200);
      }
    },
    async ret(v, g, card) {
      const d = D[lang];
      v.innerHTML = `<div class="v-ret">${d.ret.map(([n, s]) => `<div class="r"><span class="av">${n[0]}</span><div><span>${n}</span><small>${s}</small></div><span class="st">${d.st[0]}</span></div>`).join('')}</div>`;
      const st = $$('.st', v);
      while (alive(g, card)) {
        st.forEach(s => { s.className = 'st'; s.textContent = d.st[0]; });
        await sleep(700);
        for (const s of st) {
          if (!alive(g, card)) return;
          s.className = 'st snd'; s.textContent = d.st[1]; await sleep(900);
          s.className = 'st ok'; s.textContent = d.st[2] + ' · ' + (lang === 'uk' ? (2 + Math.round(Math.random() * 9)) * 1000 + ' ₴' : '$' + (60 + Math.round(Math.random() * 240))); await sleep(500);
        }
        await sleep(2200);
      }
    },
    async stk(v, g, card) {
      const d = D[lang]; let q = 12, ord = 1048;
      v.innerHTML = `<div class="v-stk"><svg></svg><div class="pn a"><small>${d.stk[0]}</small><b>${q}</b><small>${d.stk[2]}</small></div><div class="pn b"><small>${d.stk[1]}</small><b>${q}</b><small>${d.stk[2]}</small></div><span class="ev"></span><span class="sy">—</span></div>`;
      const svg = $('svg', v), A = $('.pn.a', v), B = $('.pn.b', v), ev = $('.ev', v), sy = $('.sy', v);
      const path = () => { const r = v.getBoundingClientRect(), a = A.getBoundingClientRect(), b = B.getBoundingClientRect();
        const x0 = a.right - r.left, x1 = b.left - r.left, y = a.top + a.height / 2 - r.top, m = (x0 + x1) / 2;
        return `M${x0},${y} C${m},${y - 40} ${m},${y + 40} ${x1},${y}`; };
      while (alive(g, card)) {
        const restock = q <= 3;
        ev.textContent = restock ? `${d.stk[5]} +10` : `${d.stk[3]} #${ord++} · −1`;
        ev.classList.add('in'); A.classList.add('hit'); await sleep(500);
        q = restock ? q + 10 : q - 1; $('b', A).textContent = q; A.classList.remove('hit');
        svg.innerHTML = `<path d="${path()}"/><path class="pk" d="${path()}"/>`;
        const pk = svg.lastChild, L = pk.getTotalLength(); pk.style.strokeDasharray = `40 ${L + 40}`;
        await pk.animate([{ strokeDashoffset: 40 }, { strokeDashoffset: -L }], { duration: 600, easing: 'cubic-bezier(.5,0,.2,1)', fill: 'forwards' }).finished.catch(() => {});
        $('b', B).textContent = q; B.classList.add('hit');
        sy.innerHTML = `${d.stk[4]} <em>0.${2 + Math.round(Math.random() * 5)} ${d.sec || 's'}</em>`;
        await sleep(500); B.classList.remove('hit'); ev.classList.remove('in');
        await sleep(1400);
      }
    }
  };
  D.en.sec = 's'; D.uk.sec = 'с';

  function render() {
    gen++; live.clear();
    root.innerHTML = C[lang].map((c, i) => `<article class="bx" data-r data-v="${c.v}"><div class="bx-v"><span class="bx-k">0${i + 1}</span></div><div class="bx-t"><span class="bx-was"></span><h4>${c.t}</h4></div></article>`).join('');
    $$('.bx', root).forEach((card, i) => { $('.bx-was', card).textContent = C[lang][i].was; card.classList.add('in'); io.observe(card); });
  }
  const start = card => {
    if (live.get(card)) return; live.set(card, true);
    const v = $('.bx-v', card), k = $('.bx-k', v);
    $$(':scope > :not(.bx-k)', v).forEach(n => n.remove());
    const holder = document.createElement('div'); holder.style.cssText = 'position:absolute;inset:0'; v.appendChild(holder);
    scenes[card.dataset.v](holder, gen, card).catch(() => {});
  };
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) start(e.target); else live.set(e.target, false);
  }), { threshold: .2 });
  addEventListener('langchange', render);
  render();
  if (reduce) $$('.bx', root).forEach(start);
})();

/* ---------- live demo: one lead, zero manual work ---------- */
(() => {
  const box = $('#dm'); if (!box) return;
  const msgs = $('#dmm'), steps = $('#dms'), out = $('#dmo'), sum = $('#dmsum'), tm = $('#dmt');
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const S = {
    en: {
      steps: ['Client writes at 23:47', 'AI replies in 2 seconds', 'Lead saved to the base', 'Manager gets a task'],
      c1: 'Good evening! Do you have a 7 kg washing machine? Do you deliver to Lutsk?',
      a1: 'Good evening! Yes — 3 models in stock, from $329. Delivery to Lutsk tomorrow, free over $250. Shall I pick one for your budget?',
      c2: 'Yes please, up to $380. My number is 067 123 45 67',
      a2: 'Thank you! A manager will call you at 9:00 with the best options. Have a nice evening!',
      ai: 'AI assistant', mgr: 'Telegram · Manager', newl: 'New lead · Instagram',
      dl: [['Client', '067 123 45 67'], ['Request', '7 kg washing machine, up to $380'], ['City', 'Lutsk, delivery tomorrow'], ['Task', 'Call back at 09:00']],
      tbl: 'Client base', th: ['Time', 'Source', 'Request', 'Budget', 'Status'], tr: ['23:48', 'Instagram', '7 kg washing machine', '$380', 'New'],
      sum: '<b>8 seconds</b> from message to task · manual actions: <em>0</em>'
    },
    uk: {
      steps: ['Клієнт пише о 23:47', 'AI відповідає за 2 секунди', 'Заявка — в базі', 'Менеджер отримує задачу'],
      c1: 'Добрий вечір! Є пральна машина на 7 кг? Доставляєте в Луцьк?',
      a1: 'Добрий вечір! Так — 3 моделі в наявності, від 13 499 ₴. Доставка в Луцьк завтра, безкоштовно від 10 000 ₴. Підібрати під ваш бюджет?',
      c2: 'Так, до 15 тисяч. Мій номер 067 123 45 67',
      a2: 'Дякую! Менеджер зателефонує о 9:00 з найкращими варіантами. Гарного вечора!',
      ai: 'AI-асистент', mgr: 'Telegram · Менеджер', newl: 'Нова заявка · Instagram',
      dl: [['Клієнт', '067 123 45 67'], ['Запит', 'Пральна машина 7 кг, до 15 000 ₴'], ['Місто', 'Луцьк, доставка завтра'], ['Задача', 'Передзвонити о 09:00']],
      tbl: 'База клієнтів', th: ['Час', 'Джерело', 'Запит', 'Бюджет', 'Статус'], tr: ['23:48', 'Instagram', 'Пральна 7 кг', '15 000 ₴', 'Нова'],
      sum: '<b>8 секунд</b> від повідомлення до задачі · ручних дій: <em>0</em>'
    }
  };
  let gen = 0, running = false, inView = false;
  const ok = g => g === gen;
  function step(i, f) { $$('li', steps).forEach((li, n) => { li.classList.toggle('done', n < i); li.classList.toggle('on', n === i); li.style.setProperty('--f', n < i ? '100%' : n === i ? f + '%' : '0%'); }); }
  async function fill(i, ms, g) { const t0 = performance.now(); while (ok(g)) { const k = Math.min(1, (performance.now() - t0) / ms); step(i, k * 100); if (k >= 1) break; await sleep(30); } }
  function bubble(cls, text, lbl) { const b = document.createElement('div'); b.className = 'b ' + cls; if (lbl) b.innerHTML = `<small>${lbl}</small>`; b.appendChild(document.createTextNode(text)); msgs.appendChild(b); while (msgs.children.length > 5) msgs.firstChild.remove(); return b; }
  function reset() {
    const s = S[lang]; msgs.innerHTML = ''; out.innerHTML = ''; sum.innerHTML = '&nbsp;'; tm.textContent = '23:47';
    steps.innerHTML = s.steps.map((t, i) => `<li><b>0${i + 1}</b>${t}</li>`).join(''); step(-1, 0);
  }
  async function play() {
    const g = ++gen, s = S[lang]; running = true; reset();
    await sleep(500); if (!ok(g)) return;
    bubble('c', s.c1); fill(0, 900, g); await sleep(1000); if (!ok(g)) return;
    const ty = bubble('a ty', ''); ty.innerHTML = '<i></i><i></i><i></i>';
    await fill(1, 1400, g); ty.remove(); if (!ok(g)) return;
    bubble('a', s.a1, `${s.ai} · <time>2 ${lang === 'uk' ? 'с' : 's'}</time>`); await sleep(1600); if (!ok(g)) return;
    bubble('c', s.c2); tm.textContent = '23:48'; await sleep(900); if (!ok(g)) return;
    const ty2 = bubble('a ty', ''); ty2.innerHTML = '<i></i><i></i><i></i>'; await sleep(900); ty2.remove(); if (!ok(g)) return;
    bubble('a', s.a2, `${s.ai} · <time>1 ${lang === 'uk' ? 'с' : 's'}</time>`);
    await fill(2, 900, g); if (!ok(g)) return;
    out.insertAdjacentHTML('beforeend', `<div class="dm-card"><div class="hd"><i>DB</i>${s.tbl}<time>23:48</time></div><div class="dm-tb">${s.th.map(x => `<span class="h">${x}</span>`).join('')}<span>23:31</span><span>Telegram</span><span>${lang === 'uk' ? 'Холодильник' : 'Fridge'}</span><span>${lang === 'uk' ? '22 000 ₴' : '$560'}</span><span>${lang === 'uk' ? 'В роботі' : 'In progress'}</span>${s.tr.map(x => `<span class="n">${x}</span>`).join('')}</div></div>`);
    await fill(3, 1000, g); if (!ok(g)) return;
    out.insertAdjacentHTML('afterbegin', `<div class="dm-card"><div class="hd"><i>TG</i>${s.mgr} · ${s.newl}<time>23:48</time></div><dl>${s.dl.map(([a, b], i) => `<dt>${a}</dt><dd${i === 3 ? ' class="tsk"' : ''}>${b}</dd>`).join('')}</dl></div>`);
    step(4, 100); sum.innerHTML = s.sum; running = false;
    await sleep(9000); if (ok(g) && inView) play();
  }
  $('#dmr').addEventListener('click', () => play());
  addEventListener('langchange', () => { gen++; running = false; reset(); if (inView) play(); });
  reset();
  if (reduce) return;
  new IntersectionObserver(es => es.forEach(e => {
    inView = e.isIntersecting;
    if (inView && !running) play(); else if (!inView) { gen++; running = false; }
  }), { threshold: .35 }).observe(box);
})();

/* ---------- pause off-screen blocks (CSS loops stop costing frames) ---------- */
(() => {
  const io = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle('off', !e.isIntersecting)), { rootMargin: '200px 0px' });
  $$('body > section, body > footer, main > section').forEach(el => io.observe(el));
})();

/* ---------- init ---------- */
applyLang(lang, true);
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
  let raf = 0, cur = -1, first0 = true;
  function paint() {
    raf = 0;
    const max = root.scrollHeight - innerHeight;
    const t = max > 0 ? Math.min(1, Math.max(0, scrollY / max)) : 0;
    let i = 0; while (i < ZONES.length - 1 && t >= ZONES[i + 1][0]) i++;
    if (i !== cur) {
      cur = i;
      // first paint: instant; zone changes while scrolling: smooth .9s ease via @property --sacc
      const first = first0; first0 = false;
      if (first) root.classList.add('notr');
      root.style.setProperty('--sacc', ZONES[i][1]); if (window.bdText) bdText('--sacc-t', ZONES[i][1]);
      if (first) requestAnimationFrame(() => requestAnimationFrame(() => root.classList.remove('notr')));
    }
  }
  // the colour flows right after the scroll settles, never in the middle of the movement (a page-wide restyle there drops frames)
  addEventListener('scroll', () => { clearTimeout(raf); raf = setTimeout(paint, 120); }, { passive: true });
  addEventListener('resize', paint);
  addEventListener('themechange', () => { cur = -1; paint(); });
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
    if (el) { root.style.setProperty('--hov', el.dataset.c); if (window.bdText) bdText('--hov-t', el.dataset.c); root.classList.add('hov'); }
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
