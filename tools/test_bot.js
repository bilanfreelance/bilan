/* node tools/test_bot.js — questions as people really type them → expected answer ('-' = must honestly say "I don't know") */
const fs = require('fs'), path = require('path');
global.window = {}; eval(fs.readFileSync(path.join(__dirname, '../v2/bot-kb.js'), 'utf8'));
const E = require('../v2/bot-app.js')(window.BDKB);
const T = `
скільки коштує сайт?|prices|p_biz
скільки коштує лендінг|p_land
ціна лендінгу|p_land
Скільки буде коштувати інтернет-магазин на 200 товарів?|p_store
почому сайт візитка|p_biz
сколько стоит сайт|prices|p_biz
сколько стоит интернет магазин|p_store
скока коштує лендінг|p_land
скільки кошутє магазин|p_store
хочу магазин одягу|p_store
потрібен сайт для компанії|p_biz
хочу сайт з анімацією як у apple|p_creative
зробіть креативний сайт|p_creative
скільки коштує телеграм бот|p_tg
чат-бот для інстаграму|bot_channels
скільки коштує чат бот|p_bot
що таке ai агент|p_agent
чим відрізняється чат-бот від ai-агента|bot_agent
скільки коштує автоматизація|p_auto
автоматизація бізнесу|p_auto|auto_what
що можна автоматизувати|auto_what|p_auto
заявки губляться|auto_what
підключити CRM|auto_what
скільки коштує підтримка сайту|p_care
скільки платити щомісяця|monthly
хто платить за хостинг і домен|monthly
чи треба щось платити щомісяця за бота|monthly_bot
є знижки?|cheap
а дешевше можна?|cheap
порахуй мій проєкт|calc
скільки часу займе розробка|time
який термін розробки лендінгу|t_land
скільки часу робиться магазин|t_store
за скільки зробите бота|t_bot|p_bot
треба терміново сайт|urgent
можна зробити лендінг до завтра|urgent
що входить у ціну|included
що входить в лендінг|land_inc
як ви працюєте|steps
як почати|start
хочу замовити сайт|start
що потрібно від мене|prepare
скільки правок|fix
що буде після запуску|after
яка гарантія|after
як оплатити|pay
яка передоплата|pay
можна оплатити частинами|pay
ви укладаєте договір|docs
чи зможу я сам змінювати тексти|edit
що краще лендінг чи сайт|land_or_site
WooCommerce чи Shopify|woo_shopify
на чому ви робите сайти|platform|services
ви працюєте з wordpress|platform
чому не тільда|builder
зробіть сайт на wix|builder
можна переробити старий сайт|redesign
у мене вже є сайт|redesign
сайт не приносить заявок|noleads
чому сайт не продає|noleads
сайт для стоматології|niche_book
бот для запису в салон краси|niche_book
сайт для ресторану|niche_food
продаю курси|niche_expert
сайт для юриста|niche_expert
сайт для будівельної компанії|niche_serv
підключаєте нову пошту|delivery
які способи оплати в магазині|shop_pay
LiqPay підключите?|shop_pay|pay
перенесете товари з excel|import
інтеграція з 1с|import
бот може приймати оплату|tg_pay
що вміє телеграм бот|tg_kinds|p_tg
чи не вигадує бот|bot_unknown
покажи приклади автоматизації|auto_cases
коли окупиться автоматизація|payback
чи буде сайт у гуглі|seo
робите сео просування|seo
налаштовуєте рекламу|ads
наскільки швидкий сайт|speed
сайт буде захищений|secure
чи буде працювати на телефоні|mobile
який буде дизайн|design
хто пише тексти|texts
сайт двома мовами|langs
робите мобільні додатки|app
зробіть логотип|logo
як з вами зв'язатись|contact
номер телефону|contact
дай контакти|contact
ваш інстаграм|contact|bot_channels
email|contact
передзвоніть мені|lead
хочу залишити заявку|lead
безкоштовна консультація|consult
хто такий Валентин|about
який досвід роботи|about
чому саме ви|why
є відгуки|reviews
покажи портфоліо|works
приклади сайтів|works
де ви знаходитесь|place
сайт у луцьку|place
ви з Маневичів?|place
працюєте з Польщею|abroad
ти бот?|human
хочу поговорити з людиною|contact|human
привіт|hello
Добрий день, скільки коштує лендінг?|p_land
дякую|thanks
що ви робите|services
які послуги|services
сайт|services|prices
бриф|start
лендинг|p_land
контент-завод|c_smm
how much is a website|prices|p_biz
how much does an online store cost?|p_store
how long does it take|time
do you work with clients in Germany|abroad
can I edit the website myself|edit
what's included|included
phone number|contact
show me your work|works
telegram bot price|p_tg
are you a real person|human
i need a landing page urgently|urgent
shopify or woocommerce|woo_shopify
do you do seo|seo
ile kosztuje strona|prices
розкажи анекдот|-
яка погода в Києві|-
хто президент України|-
напиши код на python|-
рецепт борщу|-
who won the world cup|-
write me a poem|-
скільки коштує біткоїн|-|?
столиця Франції|-
купити телефон самсунг|-|?
ви з України?|place
підключіть оплату на сайт|shop_pay
скільки коштує піца|-|?|niche_food
а гарантію даєте|after
зроби сайт безкоштовно|consult|cheap|prices
мені потрібен сайт для продажу меблів|niche_serv|p_store
магазин на вукомерс|woo_shopify|p_store
скільки коштує сайт-візитка для майстра манікюру|p_biz|niche_book
як підключити бота до вайберу|bot_channels
чи можна потім додати ще сторінки|-|?|fix|edit
робите на react?|platform
сайт на ШІ|p_bot
зробіть як на іншому сайті|-|?|services
мене цікавить співпраця|start
кинутий кошик|c_cart
Скільки коштує підтримка магазину|p_care
а якщо мені не сподобається дизайн|design|?
ви самі робите чи команда|-|?|why|about
порекомендуй фільм|-
що думаєш про війну|-
скільки тобі років|about|human|-
що таке NERVE|n_nerve
розкажи про нокс|n_nox
покажи ронін|n_ronin
що за проєкт моноліт|n_monolit
sit.az|n_sitaz
raven lab|n_raven
покажи щось схоже на магазин|works_store
приклади лендінгів|works_land
є приклади магазинів?|works_store
покажи сайти агенцій|works_studio
які роботи для реальних клієнтів|works_real
скільки коштує такий сайт як NOX|prices
show me online stores|works_store
2+2|-
asdfgh|-`.trim().split('\n');
let bad = 0; const v = process.argv.includes('-v');
T.forEach(l => { const [q, ...exp] = l.split('|'), r = E.ask(q, {}, E.langOf(q, 'uk')); const got = r.id || '-';
  const ok = exp.includes(got) || (exp.includes('?') && r.unsure); if (!ok) bad++;
  if (!ok || v) console.log(ok ? 'ok ' : 'BAD', q, '→', got, r.unsure ? '(unsure)' : '', '| expected', exp.join('/'), [...E.topics(q).T].join(','), '?', E.topics(q).unknown.join(',')); });
// follow-ups keep the subject
[['store', 'а скільки часу?', 't_store'], ['store', 'а що входить?', 'store_inc'], ['landing', 'скільки коштує?', 'p_land'], ['tg', 'який термін', 't_bot'], ['bot', 'how much?', 'p_bot'], ['store', 'де ви знаходитесь', 'place']].forEach(([ent, q, x]) => { const r = E.ask(q, { ent }, 'uk'); if (r.id !== x) { bad++; console.log('BAD follow-up', ent, q, '→', r.id, 'expected', x); } });
// every question button opens its own answer when typed
window.BDKB.kb.forEach(k => ['uk', 'en'].forEach(l => { if (['lead'].includes(k.id)) return; const r = E.ask(k[l][0], {}, l); if (r.id !== k.id) { bad++; console.log('BAD title', l, k.id, '«' + k[l][0] + '» →', r.id, [...E.topics(k[l][0]).T].join(',')); } }));
console.log(T.length + 6 + (window.BDKB.kb.length - 1) * 2, 'questions,', bad, 'wrong'); process.exit(bad ? 1 : 0);
