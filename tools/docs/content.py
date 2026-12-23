"""Bilan Design — texts of the document templates, Ukrainian + English.
Blocks: h heading | p paragraph | b bullets | c checkboxes | n numbered clauses | t table | s signatures | br page break | k key box | note (grey hint for Valentyn, delete before sending)
[Square brackets] = fields to fill in (highlighted in yellow). **bold**."""

CLIENT = [  # id, title, one-line purpose
 ('offer', ('Комерційна пропозиція', 'Proposal'), ('Після брифу: задача, три варіанти ціни, термін', 'After the brief: the task, three price options, timeline')),
 ('contract', ('Договір з додатками', 'Service agreement'), ('Обсяг, оплата 50/50, 2 кола правок, права, приймання', 'Scope, 50/50 payment, 2 revision rounds, rights, acceptance')),
 ('invoice', ('Рахунок', 'Invoice'), ('На передоплату і на другу частину', 'For the deposit and for the second part')),
 ('act', ('Акт виконаних робіт', 'Acceptance certificate'), ('Після здачі, перед закриттям проєкту', 'After handover, to close the project')),
 ('materials', ('Що потрібно від клієнта', 'What I need from you'), ('Тексти, фото, доступи: список із галочками', 'Texts, photos, access: a checklist')),
 ('rules', ('Як ми працюємо', 'How we work'), ('Зв’язок, етапи, правила правок на одну сторінку', 'Communication, stages and revisions on one page')),
 ('report', ('Щотижневий звіт', 'Weekly report'), ('Зроблено, далі, що потрібно від клієнта', 'Done, next, what I need from you')),
 ('guide', ('Інструкція після запуску', 'After-launch guide'), ('Доступи, як міняти тексти, що робити при збої', 'Access, how to edit, what to do if something breaks')),
 ('support', ('Пропозиція підтримки', 'Support plan'), ('Щомісячний супровід після 30 днів', 'Monthly care after the first 30 days')),
]
MINE = [
 ('calc', ('Калькулятор ціни', 'Price calculator'), ('Твоя мінімальна ціна, запас і межа для знижки', 'Your minimum price, buffer and discount limit')),
 ('launch', ('Чекліст запуску', 'Launch checklist'), ('Перевірити перед тим, як віддати сайт', 'Check before you hand the site over')),
 ('replies', ('Готові відповіді', 'Ready replies'), ('Складні розмови: копіюй, підстав своє, надсилай', 'Difficult conversations: copy, adjust, send')),
]
SITE = 'bilandesign.site · Telegram @bilan_valentyn · bilan.webdesign@gmail.com'

UK, EN = {}, {}

UK['offer'] = ('Комерційна пропозиція', '[Назва проєкту] для [Назва компанії]', [
 ('p', 'Підготував: Валентин Білан, Bilan Design. Дата: [дд.мм.рррр]. Пропозиція дійсна 14 днів.'),
 ('h', 'Як я зрозумів задачу'),
 ('p', '[2–3 речення словами клієнта: чим займається компанія, що зараз не працює, який результат потрібен.]'),
 ('k', '**Мета:** [наприклад: отримувати від 20 заявок на місяць із сайту]'),
 ('h', 'Що пропоную'),
 ('p', '[1–2 речення: яке рішення і чому саме воно вирішує цю задачу.]'),
 ('h', 'Три варіанти'),
 ('t', [30, 23, 24, 23], [['', 'Базовий', 'Оптимальний', 'Максимальний'],
   ['Для чого підходить', '[Швидко почати]', '[Рекомендую: закриває всю задачу]', '[Виділитися й рости далі]'],
   ['Сторінки / екрани', '[ ]', '[ ]', '[ ]'], ['Дизайн', '[ ]', '[ ]', '[ ]'], ['Анімація', '[ ]', '[ ]', '[ ]'], ['Інтеграції', '[Заявки в Telegram]', '[ ]', '[ ]'],
   ['Термін', '[ ] тижнів', '[ ] тижнів', '[ ] тижнів'], ['**Ціна**', '**[$ ]**', '**[$ ]**', '**[$ ]**']]),
 ('h', 'Уже в ціні кожного варіанта'),
 ('b', ['Дизайн для телефона й комп’ютера', 'Допомога зі структурою й текстами', 'Адмінка, де ви самі міняєте тексти й фото', 'Google PageSpeed 90+ на момент здачі, безпека й базове SEO', '2 кола правок', '30 днів безкоштовних виправлень після запуску']),
 ('h', 'Оплачується окремо'),
 ('b', ['Домен і хостинг: приблизно $25–60 на рік для невеликого сайту', 'Підписки на сторонні сервіси, якщо вони потрібні: [перелік або «немає»]', 'Комісія платіжної системи', 'Нові функції, яких немає в цій пропозиції. Спершу називаю ціну, вирішуєте ви']),
 ('h', 'Етапи й оплата'),
 ('t', [44, 28, 28], [['Етап', 'Термін', 'Оплата'], ['Старт: договір і матеріали', '[дата]', '50% передоплата'], ['Дизайн і погодження', '[ ] днів', ''], ['Розробка й перевірка', '[ ] днів', ''], ['Приймання й запуск', '[ ] днів', '50% перед запуском']]),
 ('h', 'Наступний крок'),
 ('p', 'Напишіть, який варіант обираєте. Я надішлю договір і рахунок на передоплату й розпочну роботу [дата].'),
 ('p', 'Приклади робіт: bilandesign.site/uk/work.html')])
EN['offer'] = ('Proposal', '[Project name] for [Company name]', [
 ('p', 'Prepared by Valentyn Bilan, Bilan Design. Date: [date]. Valid for 14 days.'),
 ('h', 'The task as I understand it'),
 ('p', '[2–3 sentences in the client’s own words: what the company does, what is not working now, what result is needed.]'),
 ('k', '**Goal:** [for example: at least 20 requests a month from the website]'),
 ('h', 'What I suggest'),
 ('p', '[1–2 sentences: the solution and why it fits this task.]'),
 ('h', 'Three options'),
 ('t', [30, 23, 24, 23], [['', 'Basic', 'Recommended', 'Full'],
   ['Best for', '[A quick start]', '[Covers the whole task]', '[Standing out and growing]'],
   ['Pages / screens', '[ ]', '[ ]', '[ ]'], ['Design', '[ ]', '[ ]', '[ ]'], ['Animation', '[ ]', '[ ]', '[ ]'], ['Integrations', '[Requests to Telegram or email]', '[ ]', '[ ]'],
   ['Timeline', '[ ] weeks', '[ ] weeks', '[ ] weeks'], ['**Price**', '**[$ ]**', '**[$ ]**', '**[$ ]**']]),
 ('h', 'Included in every option'),
 ('b', ['Design for phone and computer', 'Help with structure and texts', 'An admin panel to edit texts and photos yourself', 'Google PageSpeed 90+ at handover, security and basic SEO', '2 revision rounds', '30 days of free fixes after launch']),
 ('h', 'Paid separately'),
 ('b', ['Domain and hosting: about $25–60 a year for a small site', 'Subscriptions to third-party services, if needed: [list or “none”]', 'Payment system fees', 'New features that are not in this proposal. I name the price first, you decide']),
 ('h', 'Stages and payment'),
 ('t', [44, 28, 28], [['Stage', 'Time', 'Payment'], ['Start: agreement and materials', '[date]', '50% deposit'], ['Design and approval', '[ ] days', ''], ['Development and testing', '[ ] days', ''], ['Acceptance and launch', '[ ] days', '50% before launch']]),
 ('h', 'Next step'),
 ('p', 'Tell me which option you choose. I will send the agreement and the deposit invoice and start on [date].'),
 ('p', 'My work: bilandesign.site/work.html')])

UK['contract'] = ('Договір про створення сайту', '№ [номер] від [дд.мм.рррр], м. [місто]', [
 ('note', 'Підказка для Валентина, видали перед надсиланням. Жовті поля заповни. У пункті 2.6 залиш один варіант: А, якщо працюєш як фізична особа, або Б, якщо маєш ФОП. Отримувач оплати має бути той самий, хто підписує договір. Перед першим використанням покажи договір юристу.'),
 ('p', '**Виконавець:** [ПІБ повністю], [фізична особа, РНОКПП / ФОП, номер і дата запису в ЄДР], та **Замовник:** [ПІБ або назва компанії], [РНОКПП / код ЄДРПОУ], в особі [посада, ПІБ], що діє на підставі [статуту / довіреності], уклали цей договір.'),
 ('h', '1. Предмет договору'),
 ('n', ['Виконавець створює для Замовника [сайт / інтернет-магазин / лендінг / автоматизацію] (далі «Проєкт»), а Замовник приймає і оплачує його.', 'Що саме входить у Проєкт, а що ні, описано в Додатку 1. Етапи, терміни й платежі описано в Додатку 2. Обидва додатки є частиною договору.']),
 ('h', '2. Ціна та оплата'),
 ('n', ['Ціна Проєкту: [сума цифрами] ([сума словами]) гривень.', 'Замовник сплачує 50% як передоплату протягом 3 робочих днів після підписання. Робота починається після надходження передоплати.', 'Решту 50% Замовник сплачує після приймання Проєкту за розділом 5, до запуску на його домені й передачі повних доступів.', 'Ціна не змінюється, доки не змінюється обсяг у Додатку 1.', 'Домен, хостинг, платні сервіси й комісії платіжних систем не входять у ціну. Замовник оплачує їх напряму.', '**Варіант А** (Виконавець є фізичною особою без ФОП). Якщо Замовник є юридичною особою або ФОП, він як податковий агент утримує з винагороди й сплачує податки та внески, передбачені законом. Якщо Замовник є фізичною особою, податки з доходу декларує і сплачує Виконавець. **Варіант Б** (Виконавець є ФОП). Виконавець є платником єдиного податку [група], сплачує податки самостійно, без ПДВ.']),
 ('h', '3. Терміни'),
 ('n', ['Термін виконання: [кількість] робочих днів. Він починається, коли надійшли передоплата й матеріали зі списку в Додатку 1.', 'Якщо Замовник затримує матеріали, відповідь або погодження, термін продовжується на час затримки.', 'Якщо затримка виникає з боку Виконавця, він повідомляє про це до настання терміну й називає нову дату. Якщо прострочення перевищує [15] робочих днів, Замовник може відмовитися від договору й отримати назад оплату за невиконану частину.']),
 ('h', '4. Правки та зміни'),
 ('n', ['У ціну входять 2 кола правок. Замовник може використати їх на етапі дизайну або на готовому Проєкті.', 'Коло правок означає один зібраний список зауважень до етапу. Замовник надсилає його протягом 5 робочих днів після показу етапу.', 'Виправлення помилок Виконавця не вважається колом правок і завжди безкоштовне.', 'Додаткове коло коштує [сума]. Зміни вже погодженого етапу й нові функції оцінюються окремо. Виконавець починає їх лише після письмової згоди Замовника з ціною й терміном.']),
 ('h', '5. Здача та приймання'),
 ('n', ['Виконавець показує готовий Проєкт за тестовим посиланням.', 'Замовник протягом 5 робочих днів приймає Проєкт або надсилає письмовий список невідповідностей Додатку 1.', 'Якщо протягом цього часу немає ні прийняття, ні зауважень, Виконавець надсилає нагадування. Якщо відповіді немає ще 5 робочих днів, Проєкт вважається прийнятим.', 'Приймання підтверджується актом виконаних робіт. Після другого платежу Виконавець протягом 3 робочих днів запускає Проєкт і передає доступи.']),
 ('h', '6. Права на результат'),
 ('n', ['Майнові права на дизайн, тексти й код, створені Виконавцем саме для цього Проєкту, переходять до Замовника після повної оплати, без обмеження території, на весь строк чинності прав. До цього моменту вони належать Виконавцю.', 'Шрифти, бібліотеки, плагіни, теми та інші сторонні компоненти використовуються за ліцензіями їхніх власників. Власні універсальні напрацювання Виконавця Замовник може безстроково використовувати у складі Проєкту.', 'Замовник підтверджує, що має права на надані ним тексти, фото, логотипи й дані.', 'Виконавець може показувати Проєкт у портфоліо після запуску. Якщо Замовник проти, сторони зазначають це тут: [дозволено / не дозволено].']),
 ('h', '7. Гарантія'),
 ('n', ['Протягом 30 календарних днів після запуску Виконавець безкоштовно виправляє помилки, через які Проєкт не відповідає Додатку 1.', 'Гарантія не поширюється на зміни, які зробили Замовник або треті особи, на збої хостингу й сторонніх сервісів та на нові побажання.', 'На момент здачі основні сторінки сайту мають 90+ балів у всіх чотирьох категоріях Google PageSpeed Insights. Умова не діє для сторонніх скриптів і матеріалів, доданих на вимогу Замовника.', 'Виконавець не гарантує конкретного місця в Google, кількості заявок або продажів.']),
 ('h', '8. Якщо зв’язок зник або договір припиняється'),
 ('n', ['Якщо Замовник не відповідає 10 робочих днів, Виконавець зупиняє роботу й письмово попереджає про це. Після відновлення зв’язку сторони погоджують нову дату.', 'Якщо відповіді немає 30 календарних днів після попередження, Виконавець може припинити договір.', 'Кожна сторона може припинити договір, письмово попередивши іншу за 5 робочих днів.', 'У разі припинення сторони рахують вартість фактично виконаної роботи. Якщо сплачено більше, Виконавець повертає різницю протягом 10 робочих днів. Якщо сплачено менше, Замовник доплачує різницю в той самий строк. Оплачену частину роботи Виконавець передає Замовнику.']),
 ('h', '9. Відповідальність'),
 ('n', ['За прострочення оплати або виконання винна сторона сплачує пеню 0,1% від простроченої суми чи вартості простроченої роботи за кожен день, але не більше подвійної облікової ставки НБУ.', 'Загальна відповідальність кожної сторони обмежується ціною Проєкту, крім умисної шкоди та випадків, коли закон забороняє таке обмеження.', 'Сторони не відповідають за невиконання через обставини непереборної сили, зокрема воєнні дії та тривалу відсутність електроенергії чи зв’язку. Сторона, якої це стосується, повідомляє іншу, щойно має змогу.']),
 ('h', '10. Конфіденційність і дані'),
 ('n', ['Сторони не розголошують доступи, комерційну інформацію та персональні дані, отримані під час роботи.', 'Виконавець використовує доступи лише для Проєкту. Після завершення Замовнику слід змінити паролі.']),
 ('h', '11. Інші умови'),
 ('n', ['Повідомлення, погодження й зауваження в електронній пошті та месенджерах, зазначених у реквізитах, вважаються письмовими.', 'Договір можна підписати на папері або кваліфікованим електронним підписом, зокрема через «Дію».', 'До договору застосовується право України. Спори сторони спершу вирішують переговорами протягом 30 днів, а далі в суді за законом.', 'Договір діє з дня підписання до повного виконання зобов’язань. Зміни дійсні, якщо їх письмово погодили обидві сторони.']),
 ('h', '12. Реквізити та підписи'),
 ('s', ('Виконавець', 'Замовник'), ['[ПІБ / назва]', '[РНОКПП / ЄДРПОУ]', '[Адреса]', 'IBAN: [номер рахунку]', '[Банк]', 'Email: [ ]', 'Telegram / телефон: [ ]'], ('Підпис', 'Дата')),
 ('br',), ('h', 'Додаток 1. Що входить, а що ні'),
 ('p', 'До договору № [номер] від [дата].'),
 ('t', [50, 50], [['Входить у ціну', 'Не входить'], ['Сторінки: [перелік]', 'Домен і хостинг'], ['Адаптація для телефона, планшета й комп’ютера', 'Платні плагіни, шрифти, фото, підписки'], ['Функції: [форма, каталог, оплата…]', 'Фотозйомка, відео, логотип і брендинг'], ['Інтеграції: [Telegram, CRM…]', 'Наповнення понад [кількість] сторінок / товарів'], ['Мови: [перелік]', 'Переклад текстів'], ['Адмінка для зміни текстів і фото', 'Реклама та просування в Google'], ['SSL, захист форм, резервна копія', 'Функції, не названі в лівій колонці'], ['Базове SEO: заголовки, описи, карта сайту', 'Підтримка після 30 днів'], ['2 кола правок', 'Додаткові кола правок']]),
 ('p', '**Замовник надає:** [логотип, тексти, фото, прайс, доступи] до [дата].'),
 ('p', '**Платформа:** [власний код / WordPress / Shopify].'),
 ('h', 'Додаток 2. Етапи й оплата'),
 ('t', [8, 44, 24, 24], [['№', 'Етап і результат', 'Термін', 'Оплата'], ['1', 'Старт: підписаний договір, матеріали', '[дата]', '50%: [сума]'], ['2', 'Дизайн: макети погоджено', '[ ] роб. днів', ''], ['3', 'Розробка: сайт на тестовому посиланні', '[ ] роб. днів', ''], ['4', 'Приймання: акт підписано', '[ ] роб. днів', '50%: [сума]'], ['5', 'Запуск на домені, доступи, інструкція', '3 роб. дні', '']]),
 ('s', ('Виконавець', 'Замовник'), [], ('Підпис', 'Дата'))])

EN['contract'] = ('Service Agreement', 'No. [number], dated [date]', [
 ('note', 'Note for Valentyn, delete before sending. This version is for clients outside Ukraine. Fill in the yellow fields. The person who signs must be the one who receives the payment. Have a lawyer check it before first use.'),
 ('p', '**Contractor:** [full name], [individual / registered sole proprietor, tax number], Ukraine, and **Client:** [name or company], [registration number, country], represented by [name, position], agree as follows.'),
 ('h', '1. Subject'),
 ('n', ['The Contractor will create [a website / an online store / a landing page / an automation] (the “Project”), and the Client will accept and pay for it.', 'Schedule 1 lists what is and is not included. Schedule 2 sets the stages, dates and payments. Both are part of this Agreement.']),
 ('h', '2. Price and payment'),
 ('n', ['Project price: [amount] [USD / EUR].', 'The Client pays a 50% deposit within 3 business days of signing. Work starts when the deposit arrives.', 'The Client pays the remaining 50% after acceptance under section 5 and before launch on the Client’s domain and handover of full access.', 'The price does not change unless the scope in Schedule 1 changes.', 'Payment is made to the account in section 12. Each party pays the fees of its own bank; the Contractor must receive at least [the invoiced amount / the invoiced amount less ordinary bank fees].', 'Each party pays its own taxes in its own country. If the Client must by law withhold tax, it tells the Contractor before signing.', 'Domain, hosting, paid services and payment system fees are not included. The Client pays for them directly.']),
 ('h', '3. Timeline'),
 ('n', ['The Project takes [number] business days, counted from the day the deposit and the materials listed in Schedule 1 are received.', 'If the Client is late with materials, answers or approvals, the deadline moves by the same time.', 'If the Contractor is running late, he says so before the deadline and gives a new date. If the delay exceeds [15] business days, the Client may end the Agreement and get back the payment for work not done.']),
 ('h', '4. Revisions and changes'),
 ('n', ['The price includes 2 revision rounds. The Client may use them on the design or on the finished Project.', 'A round is one complete list of comments on a stage, sent within 5 business days after the stage is shown.', 'Fixing the Contractor’s own errors is not a revision round and is always free.', 'An extra round costs [amount]. Changes to an approved stage and new features are quoted separately and start only after the Client agrees to the price and time in writing.']),
 ('h', '5. Handover and acceptance'),
 ('n', ['The Contractor shows the finished Project on a test link.', 'Within 5 business days the Client accepts it or sends a written list of points that do not match Schedule 1.', 'If there is neither acceptance nor comments, the Contractor sends a reminder. If there is no reply for another 5 business days, the Project is considered accepted.', 'Acceptance is confirmed by an acceptance certificate or by email. Within 3 business days after the second payment the Contractor launches the Project and hands over access.']),
 ('h', '6. Rights'),
 ('n', ['On full payment, the Contractor assigns to the Client all economic rights in the design, texts and code created specifically for the Project, worldwide and for the full term of protection. Until then they belong to the Contractor.', 'Fonts, libraries, plugins, themes and other third-party components are used under their owners’ licences. The Client may use the Contractor’s own general-purpose tools within the Project without a time limit.', 'The Client confirms it has the rights to the texts, photos, logos and data it provides.', 'The Contractor may show the Project in his portfolio after launch: [allowed / not allowed].']),
 ('h', '7. Warranty'),
 ('n', ['For 30 calendar days after launch the Contractor fixes, free of charge, any errors that make the Project differ from Schedule 1.', 'The warranty does not cover changes made by the Client or third parties, failures of hosting or third-party services, or new wishes.', 'At handover the main pages score 90+ in all four Google PageSpeed Insights categories. This does not apply to third-party scripts and materials added at the Client’s request.', 'The Contractor does not guarantee a specific position in Google, number of requests or sales.']),
 ('h', '8. Silence and termination'),
 ('n', ['If the Client does not reply for 10 business days, the Contractor pauses the work and says so in writing. When contact resumes, the parties agree a new date.', 'If there is no reply for 30 calendar days after that notice, the Contractor may end the Agreement.', 'Either party may end the Agreement with 5 business days’ written notice.', 'On termination the parties calculate the value of the work actually done. If more has been paid, the Contractor returns the difference within 10 business days. If less has been paid, the Client pays the difference in the same period. The Contractor hands over the paid part of the work.']),
 ('h', '9. Liability'),
 ('n', ['For late payment or late delivery the party at fault pays 0.1% of the overdue amount, or of the value of the overdue work, per day, up to 10% of that amount or the limit set by law, whichever is lower.', 'Each party’s total liability is limited to the Project price, except for intentional harm and where the law does not allow such a limit.', 'Neither party is liable for events beyond its control, including military action and long power or internet outages. The affected party tells the other as soon as it can.']),
 ('h', '10. Confidentiality and data'),
 ('n', ['The parties keep access details, business information and personal data confidential.', 'The Contractor uses access only for the Project. The Client should change the passwords when it is finished.', 'If the Contractor will process personal data of people in the EU or UK on the Client’s behalf, the parties sign a separate data processing agreement.']),
 ('h', '11. General terms'),
 ('n', ['Notices, approvals and comments sent by email or in the messengers listed below count as written.', 'The Agreement may be signed electronically and in separate copies.', 'The governing law is the law of [Ukraine]. The parties first try to settle a dispute by negotiation for 30 days, then in the courts of [Ukraine], unless mandatory law says otherwise.', 'The Agreement is in force from signing until all obligations are fulfilled. Changes are valid when both parties agree in writing.']),
 ('h', '12. Details and signatures'),
 ('s', ('Contractor', 'Client'), ['[Name]', '[Tax / registration number]', '[Address, country]', 'IBAN: [account]', 'Bank, SWIFT: [ ]', 'Email: [ ]', 'Messenger / phone: [ ]'], ('Signature', 'Date')),
 ('br',), ('h', 'Schedule 1. What is and is not included'),
 ('p', 'To Agreement No. [number] dated [date].'),
 ('t', [50, 50], [['Included', 'Not included'], ['Pages: [list]', 'Domain and hosting'], ['Layouts for phone, tablet and computer', 'Paid plugins, fonts, photos, subscriptions'], ['Features: [form, catalogue, payment…]', 'Photo and video shoots, logo, branding'], ['Integrations: [Telegram, CRM…]', 'Filling in more than [number] pages / products'], ['Languages: [list]', 'Translation'], ['Admin panel for texts and photos', 'Advertising and ongoing SEO'], ['SSL, form protection, backup copy', 'Features not named in the left column'], ['Basic SEO: titles, descriptions, sitemap', 'Support after 30 days'], ['2 revision rounds', 'Extra revision rounds']]),
 ('p', '**The Client provides:** [logo, texts, photos, price list, access] by [date].'),
 ('p', '**Platform:** [custom code / WordPress / Shopify].'),
 ('h', 'Schedule 2. Stages and payment'),
 ('t', [8, 44, 24, 24], [['No.', 'Stage and result', 'Time', 'Payment'], ['1', 'Start: agreement signed, materials received', '[date]', '50%: [amount]'], ['2', 'Design: layouts approved', '[ ] business days', ''], ['3', 'Development: site on a test link', '[ ] business days', ''], ['4', 'Acceptance: certificate signed', '[ ] business days', '50%: [amount]'], ['5', 'Launch, access, guide', '3 business days', '']]),
 ('s', ('Contractor', 'Client'), [], ('Signature', 'Date'))])

UK['invoice'] = ('Рахунок на оплату', '№ [номер] від [дд.мм.рррр]', [
 ('note', 'Підказка, видали перед надсиланням. Отримувач має збігатися з Виконавцем у договорі.'),
 ('t', [50, 50], [['Отримувач', 'Платник'], ['[ПІБ / ФОП ПІБ]', '[ПІБ / назва компанії]'], ['РНОКПП: [ ]', 'РНОКПП / ЄДРПОУ: [ ]'], ['IBAN: [ ]', 'Адреса: [ ]'], ['Банк: [ ]', 'Email: [ ]']]),
 ('p', 'Підстава: договір № [номер] від [дата].'),
 ('t', [8, 56, 12, 24], [['№', 'Послуга', 'К-сть', 'Сума, грн'], ['1', '[Передоплата 50% за створення сайту / Друга частина 50% за створення сайту]', '1', '[сума]'], ['', '**Разом до сплати, без ПДВ**', '', '**[сума]**']]),
 ('p', 'Сума словами: [сума словами] гривень.'),
 ('k', '**Сплатити до [дата].** Призначення платежу: оплата за послуги зі створення сайту згідно з договором № [номер] від [дата], без ПДВ.'),
 ('p', 'Після оплати надішліть, будь ласка, квитанцію в Telegram @bilan_valentyn або на bilan.webdesign@gmail.com.'),
 ('p', 'Виставив: [ПІБ] ____________________')])
EN['invoice'] = ('Invoice', 'No. [number], dated [date]', [
 ('note', 'Note, delete before sending. The payee must be the Contractor named in the agreement.'),
 ('t', [50, 50], [['From', 'Bill to'], ['[Full name]', '[Name / company]'], ['Tax number: [ ]', 'Registration / VAT number: [ ]'], ['[Address], Ukraine', '[Address, country]'], ['Email: bilan.webdesign@gmail.com', 'Email: [ ]']]),
 ('p', 'Under Agreement No. [number] dated [date].'),
 ('t', [8, 56, 12, 24], [['No.', 'Service', 'Qty', 'Amount, [USD / EUR]'], ['1', '[50% deposit for website development / Second part, 50%, for website development]', '1', '[amount]'], ['', '**Total due**', '', '**[amount]**']]),
 ('k', '**Due by [date].** Payment reference: website development, Agreement No. [number], Invoice No. [number].'),
 ('t', [32, 68], [['Payment details', ''], ['Beneficiary', '[Full name]'], ['IBAN', '[ ]'], ['Bank', '[Name, address]'], ['SWIFT / BIC', '[ ]'], ['Correspondent bank', '[if your bank gives one]']]),
 ('p', 'Please send the payment confirmation to bilan.webdesign@gmail.com.'),
 ('p', 'Issued by: [Full name] ____________________')])

UK['act'] = ('Акт виконаних робіт', '№ [номер] від [дд.мм.рррр]', [
 ('p', 'До договору № [номер] від [дата].'),
 ('p', '**Виконавець** [ПІБ / ФОП] передав, а **Замовник** [ПІБ / назва] прийняв результат робіт:'),
 ('t', [8, 64, 28], [['№', 'Робота', 'Вартість, грн'], ['1', '[Створення сайту: дизайн, розробка, налаштування]', '[сума]'], ['2', '[Додаткові роботи, якщо були]', '[сума]'], ['', '**Разом, без ПДВ**', '**[сума]**']]),
 ('n0', ['Роботи виконано повністю й відповідно до договору. Замовник не має зауважень до обсягу та якості.', 'Раніше сплачено: [сума]. Залишок до сплати: [сума], до [дата].', 'Адреса Проєкту: [посилання]. Гарантійні 30 днів починаються з дня запуску.', 'Майнові права на результат переходять до Замовника після повної оплати, як визначено в розділі 6 договору.', 'Акт складено у двох примірниках, по одному для кожної сторони, або підписано електронно.']),
 ('s', ('Виконавець', 'Замовник'), ['[ПІБ / назва]', '[РНОКПП / ЄДРПОУ]'], ('Підпис', 'Дата'))])
EN['act'] = ('Acceptance Certificate', 'No. [number], dated [date]', [
 ('p', 'To Agreement No. [number] dated [date].'),
 ('p', 'The **Contractor** [full name] handed over, and the **Client** [name] accepted, the following work:'),
 ('t', [8, 64, 28], [['No.', 'Work', 'Price, [USD / EUR]'], ['1', '[Website: design, development, setup]', '[amount]'], ['2', '[Extra work, if any]', '[amount]'], ['', '**Total**', '**[amount]**']]),
 ('n0', ['The work is complete and matches the Agreement. The Client has no comments on its scope or quality.', 'Already paid: [amount]. Balance due: [amount], by [date].', 'Project address: [link]. The 30-day warranty starts on the launch day.', 'Economic rights pass to the Client on full payment, as set out in section 6 of the Agreement.', 'This certificate is made in two copies, one for each party, or signed electronically.']),
 ('s', ('Contractor', 'Client'), ['[Name]', '[Tax / registration number]'], ('Signature', 'Date'))])

UK['materials'] = ('Що потрібно від вас', 'Проєкт: [назва]. Надішліть до [дата]', [
 ('p', 'Позначте готове й надішліть одним посиланням на Google Диск. Термін роботи рахується з дня, коли матеріали зібрано. Чого немає, пишіть: вирішимо разом.'),
 ('h', 'Про компанію'), ('c', ['Логотип: SVG, AI, PDF або PNG без фону', 'Фірмові кольори й шрифти, якщо є', 'Контакти: телефон, пошта, адреса, графік роботи', 'Посилання на соцмережі', 'Юридична назва й реквізити для сторінки контактів і політики конфіденційності']),
 ('h', 'Тексти'), ('c', ['Опис послуг або товарів своїми словами', 'Ціни або «від»', 'Чому обирають саме вас: 3–5 фактів із цифрами', 'Відгуки клієнтів, на публікацію яких є згода', 'Часті питання клієнтів і ваші відповіді']),
 ('h', 'Фото й відео'), ('c', ['Фото робіт, товарів або команди, від 1600 пікселів по ширині', 'Відео, якщо є', 'Підтвердження, що ці матеріали можна використовувати']),
 ('h', 'Для магазину'), ('c', ['Таблиця товарів: назва, ціна, фото, опис, залишок', 'Способи оплати й доставки', 'Умови повернення й гарантії']),
 ('h', 'Доступи'), ('c', ['Домен', 'Хостинг', 'Чинний сайт, якщо є', 'Google Analytics, Search Console, Google Business', 'CRM, платіжна система, служба доставки, якщо підключаємо']),
 ('k', '**Паролі не надсилайте в документі чи загальному чаті.** Краще додайте мене окремим користувачем: bilan.webdesign@gmail.com. Після запуску доступ можна забрати.')])
EN['materials'] = ('What I need from you', 'Project: [name]. Please send by [date]', [
 ('p', 'Tick what is ready and send it as one Google Drive link. The timeline starts when the materials are in. If something is missing, tell me and we will sort it out together.'),
 ('h', 'About the company'), ('c', ['Logo: SVG, AI, PDF or a PNG without background', 'Brand colours and fonts, if you have them', 'Contacts: phone, email, address, opening hours', 'Social media links', 'Legal name and details for the contact page and privacy policy']),
 ('h', 'Texts'), ('c', ['Your services or products in your own words', 'Prices, or “from” prices', 'Why people choose you: 3–5 facts with numbers', 'Client reviews you are allowed to publish', 'Common questions and your answers']),
 ('h', 'Photos and video'), ('c', ['Photos of work, products or the team, at least 1600 pixels wide', 'Video, if you have it', 'Confirmation that these materials may be used']),
 ('h', 'For a store'), ('c', ['Product table: name, price, photo, description, stock', 'Payment and delivery methods', 'Return and warranty terms']),
 ('h', 'Access'), ('c', ['Domain', 'Hosting', 'Current website, if any', 'Google Analytics, Search Console, Google Business', 'CRM, payment system, delivery service, if we connect them']),
 ('k', '**Please don’t send passwords in a document or a shared chat.** It is safer to add me as a separate user: bilan.webdesign@gmail.com. You can remove the access after launch.')])

UK['rules'] = ('Як ми працюємо', 'Коротко, щоб обом було спокійно', [
 ('h', 'Зв’язок'), ('b', ['Пишемо в одному чаті: [Telegram / пошта]. Важливі рішення фіксуємо текстом.', 'Відповідаю в робочі дні протягом 24 годин.', 'Щотижня надсилаю короткий звіт: що зроблено, що далі, що потрібно від вас.', 'З вашого боку остаточні рішення погоджує одна людина: [ПІБ].']),
 ('h', 'Етапи'), ('t', [26, 44, 30], [['Етап', 'Що ви отримуєте', 'Що потрібно від вас'], ['Старт', 'План і термін', 'Договір, 50% передоплати, матеріали'], ['Дизайн', 'Макети для телефона й комп’ютера', 'Один список зауважень'], ['Розробка', 'Робочий сайт за посиланням', 'Перевірити й написати зауваження'], ['Запуск', 'Сайт на домені, доступи, інструкція', 'Акт і решта 50%'], ['Після запуску', '30 днів безкоштовних виправлень', 'Писати, якщо щось не працює']]),
 ('h', 'Правки'), ('b', ['У ціну входять 2 кола правок. Зручно взяти одне на дизайн і одне на готовий сайт.', 'Одне коло означає один повний список. Зберіть зауваження всієї команди й надішліть разом, протягом 5 робочих днів.', 'Мої помилки виправляю завжди безкоштовно, це не рахується як правки.', 'Додаткове коло: [сума]. Нову функцію або зміну вже погодженого спершу оцінюю, а починаю після вашої згоди.']),
 ('h', 'Як писати правки, щоб усе вийшло з першого разу'), ('t', [50, 50], [['Складно зрозуміти', 'Легко зробити'], ['«Щось не те з першим екраном»', '«На першому екрані не видно ціни, додайте її під заголовок»'], ['«Зробіть яскравіше»', '«Кнопка губиться на фоні, виділіть її кольором»'], ['Десять повідомлень за день', 'Один список зі скриншотами']]),
 ('h', 'Якщо щось іде не за планом'), ('p', 'Кажіть одразу, і я зроблю так само. Якщо матеріали або відповідь затримуються, термін зсувається на той самий час. Якщо зв’язку немає 10 робочих днів, ставлю проєкт на паузу.')])
EN['rules'] = ('How we work', 'Short and clear for both of us', [
 ('h', 'Communication'), ('b', ['We write in one chat: [Telegram / email]. Important decisions are kept in text.', 'I reply on business days within 24 hours.', 'Every week I send a short report: what is done, what is next, what I need from you.', 'One person on your side gives the final approval: [name].']),
 ('h', 'Stages'), ('t', [26, 44, 30], [['Stage', 'What you get', 'What I need'], ['Start', 'Plan and timeline', 'Agreement, 50% deposit, materials'], ['Design', 'Layouts for phone and computer', 'One list of comments'], ['Development', 'A working site on a link', 'Check it and send comments'], ['Launch', 'Site on your domain, access, guide', 'Certificate and the other 50%'], ['After launch', '30 days of free fixes', 'Tell me if something breaks']]),
 ('h', 'Revisions'), ('b', ['The price includes 2 rounds. It is convenient to use one on the design and one on the finished site.', 'One round is one full list. Collect comments from your whole team and send them together within 5 business days.', 'I always fix my own mistakes for free. They don’t count as revisions.', 'An extra round: [amount]. I price a new feature or a change to an approved stage first and start after you agree.']),
 ('h', 'Comments that work the first time'), ('t', [50, 50], [['Hard to act on', 'Easy to act on'], ['“Something is off with the first screen”', '“The price isn’t visible on the first screen, add it under the headline”'], ['“Make it brighter”', '“The button gets lost on the background, make it stand out”'], ['Ten messages a day', 'One list with screenshots']]),
 ('h', 'If something goes off plan'), ('p', 'Tell me right away, and I will do the same. If materials or answers are late, the deadline moves by the same time. If there is no contact for 10 business days, I pause the project.')])

UK['report'] = ('Звіт за тиждень', '[Проєкт], [дата] – [дата]', [
 ('k', '**Коротко:** [одне речення, як справи]. Готовність: [ ]%. Запуск: [дата], [за планом / зміщується на … через …].'),
 ('h', 'Зроблено'), ('b', ['[Результат + посилання]', '[Результат + посилання]', '[Результат + посилання]']),
 ('h', 'Наступного тижня'), ('b', ['[Що зроблю]', '[Що зроблю]']),
 ('h', 'Потрібно від вас'), ('t', [58, 20, 22], [['Що', 'До якої дати', 'На що впливає'], ['[Надіслати фото команди]', '[дата]', '[Сторінка «Про нас»]'], ['[Погодити макет каталогу]', '[дата]', '[Дата запуску]']]),
 ('h', 'Рішення й правки'), ('p', 'Використано кіл правок: [0 / 1 / 2] з 2. Домовилися: [рішення тижня].')])
EN['report'] = ('Weekly report', '[Project], [date] – [date]', [
 ('k', '**In short:** [one sentence on how things are going]. Progress: [ ]%. Launch: [date], [on schedule / moved by … because …].'),
 ('h', 'Done'), ('b', ['[Result + link]', '[Result + link]', '[Result + link]']),
 ('h', 'Next week'), ('b', ['[What I will do]', '[What I will do]']),
 ('h', 'What I need from you'), ('t', [58, 20, 22], [['What', 'By', 'What it affects'], ['[Send team photos]', '[date]', '[The About page]'], ['[Approve the catalogue layout]', '[date]', '[The launch date]']]),
 ('h', 'Decisions and revisions'), ('p', 'Revision rounds used: [0 / 1 / 2] of 2. Agreed: [this week’s decisions].')])

UK['guide'] = ('Ваш сайт запущено', '[адреса сайту], [дата]', [
 ('p', 'Вітаю із запуском! Тут усе, що потрібно для роботи із сайтом.'),
 ('h', 'Де що знаходиться'), ('t', [30, 40, 30], [['Що', 'Адреса', 'Хто платить і коли'], ['Адмінка', '[посилання]', '—'], ['Домен', '[реєстратор]', '[сума] до [дата]'], ['Хостинг', '[компанія]', '[сума] до [дата]'], ['Аналітика', '[посилання]', 'Безкоштовно'], ['Резервна копія', '[де лежить]', '—']]),
 ('p', 'Паролі надіслано окремо. Змініть їх після першого входу.'),
 ('h', 'Як змінити текст або фото'), ('n0', ['Увійдіть в адмінку: [посилання].', '[Відкрийте потрібну сторінку і натисніть на текст або фото.]', '[Внесіть зміну й натисніть «Зберегти».]', 'Відкрийте сайт у новій вкладці й перевірте з телефона.']),
 ('p', 'Відеоінструкція: [посилання].'),
 ('h', 'Корисні звички'), ('c', ['Раз на тиждень: надіслати тестову заявку й переконатися, що вона прийшла', 'Раз на місяць: перевірити ціни, контакти й графік роботи', 'Перед завантаженням: зменшити фото до 300 КБ, наприклад на squoosh.app', 'За місяць до дати: оплатити домен і хостинг']),
 ('h', 'Якщо щось не працює'), ('n0', ['Оновіть сторінку й перевірте з іншого пристрою.', 'Перевірте, чи оплачено домен і хостинг.', 'Напишіть мені: що робили, що сталося, скриншот. Telegram @bilan_valentyn.']),
 ('k', '**До [дата] виправлення безкоштовні.** Гарантія покриває помилки в моїй роботі. Нові функції рахуємо окремо.')])
EN['guide'] = ('Your site is live', '[site address], [date]', [
 ('p', 'Congratulations on the launch! Here is everything you need to run the site.'),
 ('h', 'Where things are'), ('t', [30, 40, 30], [['What', 'Address', 'Who pays and when'], ['Admin panel', '[link]', '—'], ['Domain', '[registrar]', '[amount] by [date]'], ['Hosting', '[company]', '[amount] by [date]'], ['Analytics', '[link]', 'Free'], ['Backup copy', '[where it is]', '—']]),
 ('p', 'Passwords are sent separately. Change them after the first login.'),
 ('h', 'How to change a text or photo'), ('n0', ['Log in to the admin panel: [link].', '[Open the page and click the text or photo.]', '[Make the change and press “Save”.]', 'Open the site in a new tab and check it on your phone.']),
 ('p', 'Video guide: [link].'),
 ('h', 'Good habits'), ('c', ['Once a week: send a test request and make sure it arrives', 'Once a month: check prices, contacts and opening hours', 'Before uploading: shrink photos to 300 KB, for example at squoosh.app', 'A month ahead: pay for the domain and hosting']),
 ('h', 'If something doesn’t work'), ('n0', ['Refresh the page and try another device.', 'Check that the domain and hosting are paid.', 'Write to me: what you did, what happened, a screenshot. Telegram @bilan_valentyn.']),
 ('k', '**Fixes are free until [date].** The warranty covers errors in my work. New features are priced separately.')])

UK['support'] = ('Підтримка сайту', 'Для [назва компанії]', [
 ('p', '30 днів безкоштовних виправлень закінчуються [дата]. Далі ви можете вести сайт самі або доручити його мені, щоб він залишався швидким і захищеним, а ви не відволікалися.'),
 ('t', [40, 30, 30], [['', 'Самостійно', 'Підтримка'], ['Хостинг', 'Ви', 'У ціні'], ['Оновлення й безпека', 'Ви', 'Щомісяця'], ['Резервні копії', 'Ви', '[Щотижня]'], ['Контроль роботи сайту', 'Ви', 'Постійно'], ['Дрібні правки', 'Окрема оплата', '[1 година] на місяць у ціні'], ['Відповідь на звернення', 'За можливості', '[До 24 годин] у робочі дні'], ['Звіт у Telegram', '—', 'Щотижня'], ['**Ціна**', '**$0**, роботи за рахунком', '**від $50 на місяць**']]),
 ('h', 'Як це працює'), ('b', ['Оплата на початку місяця. Відмовитися можна будь-коли, попередивши до початку нового місяця.', 'Невикористаний час [не переноситься / переноситься на один місяць].', 'Нові сторінки й функції рахуємо окремо.', 'Доступи й сайт завжди залишаються вашими.']),
 ('k', '**Щоб почати,** напишіть «Підтримка» в Telegram @bilan_valentyn до [дата].')])
EN['support'] = ('Website support', 'For [company name]', [
 ('p', 'The 30 days of free fixes end on [date]. After that you can run the site yourself or leave it to me, so it stays fast and secure while you do your work.'),
 ('t', [40, 30, 30], [['', 'On your own', 'Support'], ['Hosting', 'You', 'Included'], ['Updates and security', 'You', 'Every month'], ['Backups', 'You', '[Every week]'], ['Monitoring', 'You', 'All the time'], ['Small edits', 'Paid separately', '[1 hour] a month included'], ['Reply to a request', 'When possible', '[Within 24 hours] on business days'], ['Telegram report', '—', 'Every week'], ['**Price**', '**$0**, work by invoice', '**from $50 a month**']]),
 ('h', 'How it works'), ('b', ['Paid at the start of the month. Cancel any time by telling me before the next month begins.', 'Unused time [does not roll over / rolls over for one month].', 'New pages and features are priced separately.', 'The site and all access always stay yours.']),
 ('k', '**To start,** write “Support” to Telegram @bilan_valentyn by [date].')])

UK['launch'] = ('Чекліст запуску', '[Проєкт], [дата]', [
 ('h', 'Гроші й документи'), ('c', ['Клієнт прийняв проєкт, акт підписано', 'Друга частина 50% надійшла']),
 ('h', 'Зміст'), ('c', ['Немає тестових текстів, цін і фото', 'Телефон, пошта й адреса правильні, посилання працюють', 'Є політика конфіденційності й банер cookie, якщо є аналітика', 'Усі мови перевірено']),
 ('h', 'Робота сайту'), ('c', ['Кожну форму надіслано, заявка дійшла до клієнта', 'Тестове замовлення: оплата, лист, залишок', 'iPhone, Android, Chrome, Safari', 'Меню, кнопки й посилання працюють, є сторінка 404', 'Анімації не гальмують і вимикаються за системним налаштуванням']),
 ('h', 'Швидкість, SEO, безпека'), ('c', ['PageSpeed 90+ у 4 категоріях, телефон і комп’ютер', 'Зображення у WebP, правильних розмірів', 'Title і description на кожній сторінці, картинка для соцмереж', 'Індексацію відкрито, sitemap надіслано в Search Console', 'SSL працює, http веде на https, www на одну адресу', 'Старі адреси перенаправлено', 'Адмінку захищено, форми захищено від спаму', 'Резервну копію зроблено й збережено окремо']),
 ('h', 'Передача'), ('c', ['Доступи й інструкцію надіслано', 'Коротке відео записано', 'Домен і хостинг оформлено на клієнта', 'Дату кінця гарантії записано в календар: [дата]', 'Через тиждень: запитати, як справи', 'Через 2 тижні: попросити відгук', 'За 5 днів до кінця гарантії: надіслати пропозицію підтримки', 'Кейс у портфоліо, якщо дозволено договором'])])
EN['launch'] = ('Launch checklist', '[Project], [date]', [
 ('h', 'Money and papers'), ('c', ['The client accepted the project, certificate signed', 'The second 50% has arrived']),
 ('h', 'Content'), ('c', ['No placeholder texts, prices or photos', 'Phone, email and address are right, links work', 'Privacy policy and a cookie banner, if there is analytics', 'All languages checked']),
 ('h', 'How the site works'), ('c', ['Every form sent, the request reached the client', 'Test order: payment, email, stock', 'iPhone, Android, Chrome, Safari', 'Menu, buttons and links work, there is a 404 page', 'Animations are smooth and respect the reduced-motion setting']),
 ('h', 'Speed, SEO, security'), ('c', ['PageSpeed 90+ in 4 categories, phone and computer', 'Images in WebP at the right size', 'Title and description on every page, social image', 'Indexing is open, sitemap sent to Search Console', 'SSL works, http goes to https, www to one address', 'Old addresses redirected', 'Admin protected, forms protected from spam', 'Backup made and stored separately']),
 ('h', 'Handover'), ('c', ['Access and guide sent', 'Short video recorded', 'Domain and hosting are in the client’s name', 'Warranty end date is in the calendar: [date]', 'In a week: ask how things are going', 'In 2 weeks: ask for a review', '5 days before the warranty ends: send the support plan', 'Portfolio case, if the agreement allows it'])])

REPLIES = [  # (group, title, uk, en)
 (('Початок', 'Start'), ('Перша відповідь на заявку', 'First reply to a request'), 'Вітаю, [ім’я]! Дякую, що написали. Щоб назвати точну ціну й термін, мені треба краще зрозуміти задачу. Заповніть, будь ласка, короткий бриф, це близько 7 хвилин: https://bilandesign.site/uk/brief.html. Відповім протягом 24 годин.', 'Hi [name], thank you for writing. To give you an exact price and timeline, I need to understand the task better. Could you fill in a short brief? It takes about 7 minutes: https://bilandesign.site/brief.html. I’ll reply within 24 hours.'),
 (('Початок', 'Start'), ('«Скільки коштує сайт?»', '“How much is a website?”'), 'Лендінг коштує від $400, сайт компанії від $950, магазин від $1 100. Точна сума залежить від кількості сторінок і функцій. Розкажіть у двох реченнях, що продаєте і що має робити сайт, і я скажу, на який варіант орієнтуватися.', 'A landing page starts at $400, a company website at $950, a store at $1,100. The exact sum depends on pages and features. Tell me in two sentences what you sell and what the site should do, and I’ll say which option fits.'),
 (('Початок', 'Start'), ('Клієнт не хоче заповнювати бриф', 'The client won’t fill in the brief'), 'Без проблем, можна й без брифу. Надішліть голосове: чим займаєтеся, що зараз не влаштовує, які сайти подобаються, коли потрібно і на який бюджет розраховуєте. Далі я все оформлю сам.', 'No problem, we can skip the form. Send me a voice message: what you do, what isn’t working now, which sites you like, when you need it and your budget. I’ll write it up myself.'),
 (('Ціна', 'Price'), ('«Дорого»', '“It’s expensive”'), 'Розумію. Порівняно з чим здається дорого: з бюджетом чи з іншою пропозицією? Якщо справа в бюджеті, назвіть суму, і я покажу, що зробити першим, а що відкласти на потім. Якщо порівнюєте пропозиції, надішліть іншу, і я чесно скажу, чим вони відрізняються.', 'I understand. Expensive compared with your budget or with another offer? If it’s the budget, tell me the sum and I’ll show what to do first and what can wait. If you’re comparing offers, send me the other one and I’ll tell you honestly how they differ.'),
 (('Ціна', 'Price'), ('«А знижка буде?»', '“Any discount?”'), 'Ціну рахую за обсягом роботи, тому просто зменшити її не можу. Зате можу зменшити обсяг: наприклад, прибрати [блог / другу мову], і вийде [сума]. Решту додамо, коли сайт почне приносити заявки.', 'The price follows the amount of work, so I can’t simply lower it. I can reduce the scope, though: without [the blog / the second language] it comes to [amount]. We can add the rest once the site brings requests.'),
 (('Ціна', 'Price'), ('«Інший зробить дешевше»', '“Someone else is cheaper”'), 'Таке цілком може бути. Щоб порівняння було чесним, перевірте, чи входять у ту ціну адаптація для телефона, швидкість, SEO, адмінка, правки й виправлення після запуску. У мене це все вже в ціні. Якщо там так само, сміливо обирайте за роботами, які вам ближчі.', 'That may well be true. To compare fairly, check whether that price includes the phone version, speed, SEO, an admin panel, revisions and fixes after launch. Mine does. If theirs does too, choose the one whose work you like more.'),
 (('Ціна', 'Price'), ('«Зробіть спершу тест безкоштовно»', '“Do a free test first”'), 'Безкоштовних тестів не роблю: до макета я витрачаю час на аналіз, і це вже повноцінна робота. Щоб ви не ризикували, можна почати з одного оплаченого етапу: перший екран за [сума]. Якщо продовжимо, ця сума піде в загальну ціну. А стиль видно в кейсах: https://bilandesign.site/uk/work.html', 'I don’t do free tests: before a layout there is research, and that is real work. To lower your risk, we can start with one paid stage: the first screen for [amount]. If we continue, it counts towards the total. You can see my style in the cases: https://bilandesign.site/work.html'),
 (('Ціна', 'Price'), ('«Назвіть ціну зараз, без деталей»', '“Just give me a number now”'), 'Орієнтовно від [сума] до [сума]. Різниця залежить від [кількості сторінок, оплати, інтеграцій]. Точну цифру назву протягом 24 годин після брифу, і вона не зміниться, якщо не зміниться задача.', 'Roughly [amount] to [amount]. The difference depends on [pages, payment, integrations]. I’ll give the exact figure within 24 hours of the brief, and it won’t change unless the task does.'),
 (('Оплата', 'Payment'), ('«Навіщо передоплата?»', '“Why a deposit?”'), 'Передоплата 50% бронює для вас час у моєму графіку й покриває дизайн. Решту ви платите, коли вже побачили готовий сайт. Усе це прописано в договорі, зокрема повернення грошей за невиконану роботу.', 'The 50% deposit books time in my schedule and covers the design. You pay the rest once you’ve seen the finished site. It’s all in the agreement, including a refund for work not done.'),
 (('Оплата', 'Payment'), ('«Оплачу після запуску»', '“I’ll pay after launch”'), 'Розумію, що хочеться спершу переконатися. Тому перед другою оплатою ви отримуєте тестове посилання й перевіряєте весь сайт. Коли все влаштовує, сплачуєте 50%, і я протягом 3 робочих днів запускаю його на вашому домені.', 'I understand you want to be sure first. That’s why you get a test link and check the whole site before the second payment. When you’re happy, you pay the 50% and I launch it on your domain within 3 business days.'),
 (('Оплата', 'Payment'), ('Оплата прострочена, перше нагадування', 'Late payment, first reminder'), 'Вітаю, [ім’я]! Нагадую про рахунок № [номер] на [сума], термін оплати був [дата]. Можливо, він загубився серед листів, тому додаю ще раз. Якщо вже сплатили, надішліть, будь ласка, квитанцію.', 'Hi [name], a reminder about invoice No. [number] for [amount], due on [date]. It may have got lost, so I’m attaching it again. If you’ve already paid, please send me the confirmation.'),
 (('Оплата', 'Payment'), ('Оплата прострочена, друге нагадування', 'Late payment, second reminder'), 'Вітаю, [ім’я]. Рахунок № [номер] на [сума] прострочено на [кількість] днів. Роботу поставив на паузу й продовжу одразу після оплати. Якщо зараз складно сплатити всю суму, напишіть до [дата], домовимося про частини.', 'Hi [name]. Invoice No. [number] for [amount] is [number] days overdue. I’ve paused the work and will resume as soon as it’s paid. If the full sum is difficult now, write to me by [date] and we’ll agree on instalments.'),
 (('Під час роботи', 'During the work'), ('«Ще одна дрібна правка»', '“One more tiny change”'), 'Зроблю. Ми вже використали обидва кола правок, тому ця піде додатково: [сума], [термін]. Або можу записати її в список, і зберемо кілька змін в одне коло, так вийде вигідніше. Як краще?', 'Sure. We’ve used both revision rounds, so this one is extra: [amount], [time]. Or I can put it on a list and we’ll do several changes in one round, which costs less. Which do you prefer?'),
 (('Під час роботи', 'During the work'), ('«А ще додайте…»', '“Could you also add…”'), 'Гарна ідея. У початковий обсяг це не входило, тому порахував окремо: [сума] і [кількість] днів. Можемо додати зараз, тоді запуск зсунеться на [дата], або після запуску. Що обираєте?', 'Good idea. It wasn’t in the original scope, so I priced it separately: [amount] and [number] days. We can add it now, and the launch moves to [date], or do it after launch. Which one?'),
 (('Під час роботи', 'During the work'), ('«Мені не подобається»', '“I don’t like it”'), 'Дякую, що сказали прямо. Допоможіть зрозуміти, що саме: кольори, шрифти, розташування чи настрій загалом? Найкраще, якщо надішлете 1–2 приклади, які вам ближчі, і позначите, що в них подобається. Після цього підготую новий варіант.', 'Thank you for being direct. Help me see what exactly: colours, fonts, layout or the overall mood? It helps most if you send 1–2 examples you prefer and mark what you like in them. Then I’ll prepare a new version.'),
 (('Під час роботи', 'During the work'), ('Клієнт затримує матеріали', 'Materials are late'), 'Вітаю, [ім’я]! Для наступного етапу бракує: [список]. Якщо надішлете до [дата], запустимося вчасно. Якщо ні, термін зсунеться на той самий час. Якщо немає коли писати тексти, надішліть голосове, і я зроблю чернетку.', 'Hi [name]! For the next stage I still need: [list]. If you send it by [date], we launch on time. If not, the date moves by the same time. If you have no time to write, send a voice message and I’ll draft the texts.'),
 (('Під час роботи', 'During the work'), ('«Треба терміново, на вчора»', '“I need it yesterday”'), 'Можу взяти терміново. Лендінг реально зробити від 2 днів, простий магазин від 5, якщо тексти й фото готові. За терміновість додається [сума / %]. Якщо можна зачекати до [дата], ціна звичайна.', 'I can take it as urgent. A landing page is possible from 2 days and a simple store from 5, if texts and photos are ready. The rush fee is [amount / %]. If it can wait until [date], the price is the usual one.'),
 (('Під час роботи', 'During the work'), ('Я не встигаю в термін', 'I’m running late'), 'Вітаю, [ім’я]. Попереджаю заздалегідь: [етап] буде готовий [нова дата], а не [стара дата]. Причина: [коротко]. Уже готово: [що]. На дату запуску це [не впливає / вплине так: …].', 'Hi [name]. I want to tell you in advance: [stage] will be ready on [new date], not [old date]. The reason: [short]. Already done: [what]. The launch date [is not affected / moves to …].'),
 (('Зникнення', 'Silence'), ('Мовчить після пропозиції', 'Silent after the proposal'), 'Вітаю, [ім’я]! Чи встигли подивитися пропозицію? Якщо щось незрозуміло або не підходить за ціною, скажіть, підкоригуємо. Якщо вже неактуально, теж напишіть, я не ображуся й більше не турбуватиму.', 'Hi [name]! Did you have a chance to look at the proposal? If something is unclear or the price doesn’t fit, tell me and we’ll adjust it. If it’s no longer relevant, that’s fine too, just let me know and I won’t bother you again.'),
 (('Зникнення', 'Silence'), ('Зник посеред проєкту', 'Disappeared mid-project'), 'Вітаю, [ім’я]. Не маю від вас відповіді з [дата], тому за договором ставлю проєкт на паузу. Усе зроблене збережено. Коли будете готові, напишіть, і я назву нову дату. Якщо відповіді не буде до [дата], закрию проєкт і порахую виконану частину.', 'Hi [name]. I haven’t heard from you since [date], so under our agreement I’m pausing the project. Everything done so far is saved. When you’re ready, write to me and I’ll give a new date. If there’s no reply by [date], I’ll close the project and calculate the completed part.'),
 (('Завершення', 'Finish'), ('Відмовити від проєкту', 'Turning a project down'), 'Дякую за довіру, [ім’я]. Цей проєкт не візьму: [не моя спеціалізація / немає часу до вашої дати]. Кажу одразу, щоб ви не втрачали час. Якщо з’явиться задача із сайтом або автоматизацією, буду радий.', 'Thank you for your trust, [name]. I won’t take this project: [it’s outside my field / I can’t meet your date]. I’m saying it now so you don’t lose time. If you need a website or automation later, I’ll be glad to help.'),
 (('Завершення', 'Finish'), ('Попросити відгук і рекомендацію', 'Asking for a review and referral'), 'Вітаю, [ім’я]! Сайт працює вже два тижні. Як він вам? Якщо все добре, напишіть, будь ласка, 2–3 речення: з чим прийшли, що отримали, як працювалося. З вашої згоди опублікую на сайті. А якщо комусь зі знайомих потрібен сайт, буду вдячний за рекомендацію.', 'Hi [name]! The site has been live for two weeks. How is it going? If you’re happy, could you write 2–3 sentences: what you came with, what you got, how it was to work together? With your permission I’ll publish it on my site. And if someone you know needs a website, I’d be grateful for a recommendation.'),
]
