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
  en: ['Websites', 'Online stores', 'Landing pages', 'AI assistants'],
  uk: ['Сайти', 'Магазини', 'Лендінги', 'AI-асистенти']
};

const TECH = [
  ['Wp', 'WordPress', 'CMS', { en: 'Business sites your team edits without a developer.', uk: 'Сайти, які ваша команда редагує без розробника.' }, 5],
  ['El', 'Elementor Pro', 'Builder', { en: 'Fast, flexible page builds and templates.', uk: 'Швидке й гнучке збирання сторінок і шаблонів.' }, 5],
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
  'hero.intro': 'Вебдизайнер і розробник · Волинь, Україна',
  'hero.l2': '<span class="ser">що</span> продають<span class="acc">.</span>',
  'hero.saved': 'збережено',
  'cta.start': 'Почати проєкт', 'cta.work': 'Дивитись роботи',
  'ab.t1': 'Дизайнер', 'ab.t2': 'Розробник',
  'ab.h': 'Привіт, я <span class="face"><img src="assets/valentyn-sm.webp" alt="" width="456" height="540" loading="lazy"></span> Валентин. <span class="ser">Дизайню, кодую й запускаю</span> сайти, що продають.',
  'ab.p1': 'Я фриланс вебдизайнер і розробник. Працюю <b>від початку до кінця</b> — від першого ескізу у Figma до швидкого сайту з анімацією, який ваша команда редагує без мене.',
  'ab.p2': 'Більшість проєктів — на <b>WordPress, WooCommerce і Shopify</b>, з анімацією та AI-асистентами. Клієнти з <b>України, Польщі та США.</b>',
  'f4': 'бал PageSpeed, на який орієнтуюсь',
  'pi1.t': 'Дизайн, що вирізняється', 'pi1.p': 'Жодних шаблонів. Кожен сайт має свій образ.',
  'pi2.t': 'Код, що швидко вантажиться', 'pi2.p': 'Легкі сторінки, оптимізовані фото й шрифти.',
  'pi3.t': 'Сайти, що продають', 'pi3.p': 'Зрозумілі оффери й короткий шлях до заявки.',
  'fq.ab': 'Не знайшли свого питання?', 'fq.ap': 'Напишіть мені в Telegram — відповідаю протягом дня, зазвичай набагато швидше.', 'fq.btn': 'Запитати в Telegram',
  'q6': 'Що підготувати перед стартом?', 'a6': 'Лише вашу мету й кілька сайтів, які подобаються. Тексти, фото й структуру опрацюємо разом під час брифу.',
  'ct.l': 'Контакти · (08)', 'ct.24': '&lt; 24 год', 'ct.24s': 'Середній час відповіді. Перший крок — короткий дзвінок.',
  'fm.l': 'Заповніть пропуски — 30 секунд',
  'fm.s1': 'Привіт, Валентине, мене звати', 'fm.s2': 'Мені потрібен', 'fm.s3': 'з бюджетом', 'fm.s4': 'Мій контакт:',
  'fm.o1': 'лендінг', 'fm.o2': 'інтернет-магазин', 'fm.o3': 'флагманський сайт', 'fm.o4': 'AI-асистент',
  'fm.pn': 'ваше ім\'я', 'fm.pc': '@telegram або email', 'fm.pm': 'Кілька слів про проєкт (необов\'язково)',
  'nav.work': 'Роботи', 'nav.services': 'Послуги', 'nav.ai': 'AI', 'nav.stack': 'Стек', 'nav.process': 'Процес', 'nav.about': 'Про мене',
  'cta.talk': 'Обговорити',
  'hero.m2': 'Вебдизайн<br>Розробка<br>AI-асистенти',
  'hero.m3': 'Фриланс-студія<br>Україна → Світ',
  'hero.avail': 'Приймаю проєкти', 'hero.world': 'Worldwide',
  'hero.h2': 'що <span class="acc">продають.</span>',
  'hero.lead': 'Фриланс вебдизайнер і розробник з України. Створюю <b>сміливі сайти, інтернет-магазини та AI-асистентів</b> для брендів в Україні, Європі та США — швидкі, чисті й зроблені, щоб приводити клієнтів.',
  'hc.tag': 'Останній кейс', 'hc.s': 'Лендінг продукту · концепт',
  'hero.local': 'Місцевий час', 'hero.reply': 'Відповідаю', 'hero.reply2': 'протягом 24 год', 'hero.what': 'Що я роблю',
  'brief.t': 'Перетворюю <b>ідею, продукт чи бізнес, що росте,</b> на сайт, який <b>виглядає преміально, швидко завантажується</b> і приводить клієнтів — з <em>AI-асистентом, що відповідає їм 24/7.</em>',
  'brief.s1': 'Підхід',
  'work.l': 'Вибрані роботи', 'work.h': 'Кейси, що <span class="ser">виглядають сміливо</span> і працюють.',
  't.concept': 'Концепт', 't.client': 'Клієнт',
  'c1.t': 'Студія design &amp; build', 'c1.p': 'Сайт рівня Awwwards зі сторітелінгом на скролі для архітектурно-будівельної студії.',
  'c2.t': 'Цифровий мікроскоп', 'c2.p': 'Подорож у мікросвіт на скролі для сторінки запуску продукту.',
  'c3.t': 'Лімітована колекція одягу', 'c3.p': 'Необруталістичний дизайн магазину на поєднанні культур.',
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
  'st.l': 'Стек', 'st.h': 'Інструменти, з якими <span class="ser">працюю щодня.</span>',
  'pr.l': 'Процес', 'pr.h': 'Зрозумілі кроки. <span class="ser">Без сюрпризів.</span>',
  'p1.t': 'Бриф', 'p1.p': 'Дзвінок на 20 хвилин: цілі, аудиторія, бюджет, дедлайн.',
  'p2.t': 'Концепція', 'p2.p': 'Структура, референси й перший екран.',
  'p3.t': 'Дизайн', 'p3.p': 'Повний дизайн для десктопа й мобільних у Figma.',
  'p4.t': 'Розробка', 'p4.p': 'Чиста верстка, анімації, інтеграції, AI-асистент.',
  'p5.t': 'Запуск', 'p5.p': 'Тестування, швидкість, базове SEO — і в ефір.',
  'p6.t': 'Підтримка', 'p6.p': 'Оновлення, правки й щотижневі звіти.',
  'ab.l': 'Про мене', 'ab.loc': 'Волинь, Україна',
  'f1': 'країни, з якими працюю', 'f2': 'AI-асистент на кожному сайті', 'f3': 'тижнів від брифу до запуску',
  'fq.h': 'Добрі <span class="ser">питання.</span>',
  'q1': 'Скільки коштує сайт?', 'a1': 'Залежить від обсягу. Пакети вище показують стартові ціни; точну оцінку ви отримаєте протягом 24 годин після короткого брифу.',
  'q2': 'Скільки часу займає розробка?', 'a2': 'Лендінг — 1–2 тижні, інтернет-магазин — 3–5 тижнів, флагманський сайт з анімацією — 4–6 тижнів.',
  'q3': 'Чи зможу я сам редагувати сайт?', 'a3': 'Так. Ви отримуєте просту адмінку WordPress чи Shopify, а на сайтах з кастомним кодом — редагування текстів, фото й відео прямо на сторінці.',
  'q4': 'Як AI-асистент дізнається про мій бізнес?', 'a4': 'Я завантажую в нього ваші ціни, каталог, умови доставки й FAQ. Він відповідає лише з цих даних, а незрозуміле передає вам.',
  'q5': 'Чи працюєте з клієнтами з-за кордону?', 'a5': 'Так — клієнти з України, Польщі та США. Спілкуємося українською чи англійською, міжнародна оплата не проблема.',
  'ct.h': 'Створімо <span class="ser">щось сміливе.</span>',
  'fm.n': 'Ім\'я', 'fm.c': 'Telegram або email', 'fm.t': 'Проєкт', 'fm.t2': 'Інтернет-магазин', 'fm.t4': 'AI-асистент', 'fm.m': 'Про проєкт', 'fm.s': 'Надіслати запит',
  'ft.m': 'Вебдизайн · Розробка · AI-асистенти', 'ft.top': 'Нагору ↑'
};

const MSG = {
  en: {
    hi: "Hi! I'm Valentyn's assistant. Ask me about services, prices or timing.",
    q: ['How much is a store?', 'How fast?', 'What can AI do?', 'How to start?'],
    a: [
      [/(price|cost|much|budget|\$)/i, 'Landing from $450, online store from $1,400, signature website from $2,200. You get an exact quote within 24h after a short brief.'],
      [/(fast|long|time|week|deadline)/i, 'Landing: 1–2 weeks. Store: 3–5 weeks. Signature motion site: 4–6 weeks.'],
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
      [/(швидко|термін|час|тижн|дедлайн)/i, 'Лендінг: 1–2 тижні. Магазин: 3–5 тижнів. Флагманський сайт з анімацією: 4–6 тижнів.'],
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
  ph.forEach((n, i) => { n.placeholder = l === 'uk' ? (UK[n.dataset.ph] || PH_EN[i]) : PH_EN[i]; });
  $$('.lang button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.lang === l)));
  $('.hl').setAttribute('aria-label', l === 'uk'
    ? 'Сайти, інтернет-магазини, лендінги та AI-асистенти, що продають.'
    : 'Websites, online stores, landing pages and AI assistants — built to sell.');
  renderTech();
  resetRot();
  resetChat();
  store.set('lang', l);
}
$$('.lang button').forEach(b => b.addEventListener('click', () => { if (b.dataset.lang !== lang) applyLang(b.dataset.lang); }));

/* ---------- hero: typed word + live config card ---------- */
const CFG = [
  ['website.config.js', [['type','"website"'],['design','"custom"'],['motion','"gsap"'],['cms','"wordpress"'],['speed','"90+"'],['goal','"more clients"']]],
  ['store.config.js', [['type','"online store"'],['platform','"woocommerce"'],['payments','true'],['delivery','["nova poshta", "inpost"]'],['alerts','"telegram"'],['admin','"easy"']]],
  ['landing.config.js', [['type','"landing page"'],['goal','"leads"'],['timeline','"1–2 weeks"'],['form','"→ telegram"'],['seo','true'],['motion','"subtle"']]],
  ['assistant.config.js', [['type','"ai assistant"'],['model','"openai | claude"'],['trainedOn','["prices", "faq"]'],['uptime','"24/7"'],['leads','"→ telegram"'],['handoff','"human"']]]
];
const sel = $('#sel'), hl = $('#hl'), cpre = $('#cpre'), cfile = $('#cfile');
let wi = 0, tTimer = null, tGen = 0;
function esc(t) { return t.replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
function val(v) { return v === 'true' || v === 'false' ? `<span class="tb">${v}</span>` : `<span class="ts">${esc(v)}</span>`; }
function renderCfg(i, instant) {
  const [file, rows] = CFG[i];
  const body = [`<span class="ln"><span class="tk">export default</span> <span class="tp">{</span></span>`]
    .concat(rows.map(([k, v], n) => `<span class="ln">  <span class="tk">${k}</span><span class="tp">:</span> ${val(v)}${n < rows.length - 1 ? '<span class="tp">,</span>' : ''}</span>`))
    .concat([`<span class="ln"><span class="tp">};</span></span>`]).join('');
  if (instant) { cpre.innerHTML = body; cfile.textContent = file; return; }
  cpre.classList.add('fade');
  setTimeout(() => { cpre.innerHTML = body; cfile.textContent = file; cpre.classList.remove('fade'); }, 300);
}
const wait = ms => new Promise(r => { tTimer = setTimeout(r, ms); });
async function loop(gen) {
  while (gen === tGen) {
    await wait(2600); if (gen !== tGen) return;
    hl.classList.add('typing');
    let w = sel.textContent;
    while (w.length && gen === tGen) { w = w.slice(0, -1); sel.textContent = w || ' '; await wait(38); }
    if (gen !== tGen) return;
    wi = (wi + 1) % ROT[lang].length;
    renderCfg(wi);
    const nx = ROT[lang][wi];
    for (let i = 1; i <= nx.length && gen === tGen; i++) { sel.textContent = nx.slice(0, i); await wait(70); }
    hl.classList.remove('typing');
  }
}
function resetRot() {
  tGen++; clearTimeout(tTimer); wi = 0;
  sel.textContent = ROT[lang][0];
  hl.classList.remove('typing');
  renderCfg(0, true);
  if (!reduce) loop(tGen);
  else { tTimer = setInterval(() => { wi = (wi + 1) % ROT[lang].length; sel.textContent = ROT[lang][wi]; renderCfg(wi, true); }, 4000); }
}

/* ---------- clock ---------- */
const tEl = $('#time');
const fmt = new Intl.DateTimeFormat('en-GB', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Kyiv' });
function tick() { try { tEl.textContent = 'Kyiv · ' + fmt.format(new Date()); } catch (e) { tEl.textContent = ''; } }
tick(); setInterval(tick, 20000);

/* ---------- tech cards ---------- */
const tcs = $('#tcs');
function renderTech() {
  tcs.innerHTML = TECH.map(([m, n, k, d, lv]) =>
    `<article class="tc in"><div class="top"><span class="mono">${m}</span><span class="kind">${k}</span></div>` +
    `<div><h3>${n}</h3><p>${d[lang]}</p></div>` +
    `<div class="lv" aria-label="${lv} of 5">${[1, 2, 3, 4, 5].map(i => `<i class="${i <= lv ? 'f' : ''}"></i>`).join('')}</div></article>`
  ).join('');
}

/* ---------- pointer-driven hovers ---------- */
document.addEventListener('pointermove', e => {
  const t = e.target.closest('.btn, .tc');
  if (!t) return;
  const r = t.getBoundingClientRect();
  t.style.setProperty('--x', ((e.clientX - r.left) / r.width * 100) + '%');
  t.style.setProperty('--y', ((e.clientY - r.top) / r.height * 100) + '%');
}, { passive: true });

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

/* ---------- header scrim ---------- */
const hdr = $('.hdr');
const onScroll = () => hdr.classList.toggle('sc', scrollY > 40);
addEventListener('scroll', onScroll, { passive: true }); onScroll();

/* ---------- init ---------- */
applyLang(lang);
requestAnimationFrame(() => document.body.classList.add('loaded'));
}
