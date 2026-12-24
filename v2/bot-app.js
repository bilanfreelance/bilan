/* Bilan Design — site helper: understands a question by topics and answers from bot-kb.js. No AI and no outside services:
   everything runs in the browser; only a request the visitor sends himself goes to send.php → Telegram. */
(function (root) {
  /* ================= engine (no DOM, tested by tools/test_bot.js) ================= */
  function Engine(KB) {
    const LEX = [];                                              // [topic, stem, exact]
    for (const t in KB.lex) KB.lex[t].split(' ').forEach(w => { if (w) LEX.push(w[0] === '=' ? [t, w.slice(1), 1] : [t, w, 0]); });
    const PHR = KB.phr.map(([re, to]) => [new RegExp('(^|[^\\p{L}\\d])(?:' + re.replace(/\\w/g, '[\\p{L}\\d]') + ')(?![\\p{L}\\d])', 'gu'), to]);
    const ENT = new Set(KB.ent), ATTR = new Set(KB.attr), WEAK = new Set(KB.weak);
    const STOP = new Set(('а і й в у з із зі до на не по як що це чи та то ти ви я ми мені вас вам ваш ваша ваші мій моя моє мого моєї його її є буде бути для про від за ж же би б ще там тут так ні треба хочу хотів хотіла можна може можете скажіть підкажіть будь ласка якщо коли який яка яке які чим де під над при без через тільки лише дуже більше розробка розробки розробку розробити зробити зробіть зробите робити робите робиться займе займає вийде працюєте працює працювати потрібен потрібна потрібно потрібний мене даєте дає цікавить цікаво сподобається зроблені зроблено такий така таке такі ' +
      'и с к от мне мой есть будет надо нужно можно хочу как что это или для the a an i you your my me we is are be to of for in on and with it this that can could would do does please want need have has how what which who tell about from make build get take takes development work happens happen media').split(' '));
    const clean = s => ' ' + s.toLowerCase().replace(/[’'ʼ`´"«»“”]/g, m => /[’'ʼ`´]/.test(m) ? '' : ' ').replace(/ё/g, 'е').replace(/[^\p{L}\d$+]+/gu, ' ').trim() + ' ';
    function near(a, b) {                                        // one typo: a letter changed, missing, extra or two swapped
      if (a === b) return true; const n = a.length, m = b.length; if (Math.abs(n - m) > 1) return false;
      let i = 0; while (i < n && i < m && a[i] === b[i]) i++;
      if (n === m) return a.slice(i + 1) === b.slice(i + 1) || (a[i] === b[i + 1] && a[i + 1] === b[i] && a.slice(i + 2) === b.slice(i + 2));
      return n > m ? a.slice(i + 1) === b.slice(i) : a.slice(i) === b.slice(i + 1);
    }
    function topics(text) {
      let s = clean(text).replace(/^ (а |і |ну )?чи /, ' '); const T = new Set(), unknown = [];
      PHR.forEach(([re, to]) => { s = s.replace(re, (m, p) => p + ' ' + to + ' '); });
      s.split(/\s+/).forEach(w => {
        if (!w) return;
        if (w[0] === '_') { T.add(w.slice(1)); return; }
        if (w[0] === '$') { T.add('price'); return; }
        let hit = false;
        LEX.forEach(([t, st, ex]) => { if (ex ? w === st : w.startsWith(st)) { T.add(t); hit = true; } });
        if (hit || STOP.has(w) || /^\d+$/.test(w)) return;
        if (w.length >= 5) LEX.forEach(([t, st, ex]) => {
          if (st.length < 5 || ex || w.length > st.length + (st.length > 5 ? 5 : 1)) return;
          const L = st.length; if (near(w.slice(0, L), st) || near(w.slice(0, L + 1), st) || near(w.slice(0, L - 1), st)) { T.add(t); hit = true; }
        });
        if (!hit) unknown.push(w);
      });
      // "скільки лендінг?" is about money, "скільки тижнів?" is not
      if (T.has('howmany') && !['time', 'lang', 'fix', 'payback', 'exp', 'work', 'review'].some(x => T.has(x))) T.add('price');
      T.delete('howmany');
      if (T.has('store') && T.has('goods')) T.delete('goods');
      if (T.has('bot') && T.has('ai')) T.delete('ai');
      if (T.has('site') && ['landing', 'store', 'biz', 'creative'].some(x => T.has(x))) T.delete('site');
      return { T, unknown };
    }
    const w = t => t === 'site' ? .5 : WEAK.has(t) ? 1 : 2;
    const canon = m => { const a = m.split(' '); return a.filter(x => !(x === 'goods' && a.includes('store')) && !(x === 'ai' && a.includes('bot')) && !(x === 'site' && a.some(y => ['landing', 'store', 'biz', 'creative'].includes(y)))); };
    const PAT = []; KB.kb.forEach((e, i) => e.m.forEach(m => PAT.push([i, canon(m)])));
    function rank(T) {
      const all = [...T], best = new Map();
      PAT.forEach(([i, p]) => {
        if (!p.length || !p.every(x => T.has(x))) return;
        const sc = p.reduce((a, x) => a + w(x), 0), lost = all.filter(x => !p.includes(x)).reduce((a, x) => a + w(x), 0), v = sc - lost * .45;
        if (!best.has(i) || best.get(i).v < v) best.set(i, { i, v, lost });
      });
      return [...best.values()].sort((a, b) => b.v - a.v || a.i - b.i);
    }
    const ix = {}; KB.kb.forEach((e, i) => { ix[e.id] = i; });
    function similar(words, lang) {                              // nothing matched: look for the same words in questions and answers
      const st = words.filter(x => x.length > 4).map(x => x.slice(0, Math.max(5, x.length - 2))); if (!st.length) return [];
      return KB.kb.map((e, i) => { const q = clean(e[lang][0]), a = clean(e[lang][1]); return { i, v: st.reduce((n, x) => n + (q.includes(' ' + x) ? 2 : a.includes(' ' + x) ? 1 : 0), 0) }; })
        .filter(x => x.v > 1 && KB.kb[x.i].act !== 'lead').sort((a, b) => b.v - a.v).slice(0, 3).map(x => KB.kb[x.i].id);
    }
    /* → {id} sure answer | {id, unsure} | {miss, near:[ids]} */
    function ask(text, ctx, lang) {
      const { T, unknown } = topics(text); ctx = ctx || {};
      ['hello', 'thanks', 'bye'].forEach(g => { if (T.has(g) && T.size > 1) T.delete(g); });
      const ents = [...T].filter(x => ENT.has(x));
      if (!T.size) return { miss: true, near: similar(clean(text).trim().split(' ').filter(x => !STOP.has(x)), lang) };
      let R = rank(T);
      // short follow-up without a subject: "а скільки часу?" → about the service from the previous answer
      if (!ents.length && ctx.ent && [...T].some(x => ATTR.has(x)) && !unknown.length && clean(text).trim().split(' ').length <= 6) {
        const T2 = new Set(T); T2.add(ctx.ent); const R2 = rank(T2); if (R2[0] && (!R[0] || R2[0].v > R[0].v)) R = R2;
      }
      if (!R.length) return { miss: true, near: similar(clean(text).trim().split(' ').filter(x => !STOP.has(x)), lang) };
      const top = R[0], strong = [...T].some(x => ENT.has(x) || !WEAK.has(x) && !ATTR.has(x));
      const attr = [...T].some(x => ATTR.has(x) || x === 'services');
      if (top.v <= 0 || !strong && unknown.length > (attr ? 1 : 0)) return { miss: true, near: R.slice(0, 3).map(x => KB.kb[x.i].id) };
      return { id: KB.kb[top.i].id, unsure: top.lost >= 4 || (!strong && unknown.length > 0) || (T.size === 1 && unknown.length > 1), also: R.slice(1, 4).filter(x => x.v > 0).map(x => KB.kb[x.i].id) };
    }
    const langOf = (text, page) => /[а-яіїєґ]/i.test(text) ? 'uk' : /\b(how|what|where|who|when|why|the|do|does|can|is|are|you|your|price|cost|website|need|want|much|hi|hello)\b/i.test(text) ? 'en' : page;
    /* same arithmetic as the calculator on pricing.html; the numbers come from app.js through make_bot.py */
    function calc(s) {
      const C = KB.calc, t = C.CT[s.type], [pm, tm] = C.CSZ[s.size], L = C.CLG[s.lang]; let pct = 0, add = 0, care = 0, ai = false;
      s.ex.forEach(i => { const x = C.CEX[i]; if (x.pct && !(x.id === 'motion' && t.id === 'signature')) pct += x.pct; if (x.add) add += x.add; if (x.care) care += x.care; if (x.mo) ai = true; });
      let sum = t.p * pm * L.v * (1 + pct) + add, a = t.d[0] * tm * (1 + L.t), b = t.d[1] * tm * (1 + L.t);
      if (s.time) { sum *= 1.3; a = Math.max(2, a * .3); b = Math.max(4, b * .5); }
      const r = v => Math.round(v / 50) * 50;
      return { lo: Math.max(t.p, r(sum * .92)), hi: r(sum * 1.15), care, ai, days: b <= 12, a: b <= 12 ? Math.round(a) : Math.max(1, Math.round(a / 7)), b: b <= 12 ? Math.round(b) : Math.round(b / 7) };
    }
    return { ask, topics, langOf, calc, ix };
  }
  if (typeof module !== 'undefined') { module.exports = Engine; return; }

  /* ================= chat window ================= */
  const KB = root.BDKB, E = Engine(KB), D = document, H = D.documentElement;
  const pageLang = () => (H.lang || '').startsWith('uk') ? 'uk' : 'en';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const KEY = 'bd-chat';
  let lang = pageLang(), U = KB.ui[lang], st = { log: [], ent: '', asked: [], type: '' }, flow = null, box, log, inp, form, last, opener, lock = 0;

  const el = (tag, cls, txt) => { const n = D.createElement(tag); if (cls) n.className = cls; if (txt != null) n.textContent = txt; return n; };
  const PG = KB.page[location.pathname.split('/').pop().replace(/\.html$/, '')] || ['', ''];       // [first questions, subject] of this page
  const first = () => (PG[0] ? PG[0].split(' ') : U.quick).map(chipOf);
  /* only the text of an unanswered question, for the weekly report: no name, no page, contacts are cut out */
  const missed = q => {
    if (location.hostname !== 'bilandesign.site') return;
    q = q.replace(/[^\s@]+@[^\s@]+\.[^\s@]+/g, '[email]').replace(/(https?:\/\/|www\.)\S+/gi, '[link]').replace(/@[\w.]{3,}/g, '[contact]').replace(/\+?\d(?:[\s().-]*\d){6,}/g, '[phone]').slice(0, 200);
    try { navigator.sendBeacon((H.dataset.base || '') + 't.php', new Blob([JSON.stringify({ e: 'ask', q })], { type: 'application/json' })); } catch (e) {}
  };
  const save = () => { try { sessionStorage.setItem(KEY, JSON.stringify({ log: st.log.slice(-30), ent: st.ent, asked: st.asked.slice(-12), type: st.type })); } catch (e) {} };
  const load = () => { try { const v = JSON.parse(sessionStorage.getItem(KEY)); if (v && Array.isArray(v.log)) st = v; } catch (e) {} };
  const money = v => '$' + String(v).replace(/\B(?=(\d{3})+$)/g, lang === 'uk' ? '\u00a0' : ',');
  const entry = id => KB.kb[E.ix[id]];
  const setLang = l => { lang = l; U = KB.ui[l]; };
  const href = h => /^(https?:|tel:|mailto:)/.test(h) ? h : (lang === 'uk') === !!H.dataset.base ? h : lang === 'uk' ? 'uk/' + h : '../' + h;   // Ukrainian pages live in /uk/
  const down = () => { log.scrollTo({ top: log.scrollHeight, behavior: reduce ? 'auto' : 'smooth' }); };

  function put(who, text, html) {
    const m = el('div', 'bh-m ' + who); if (html) m.innerHTML = text; else m.textContent = text;
    log.appendChild(m); return m;
  }
  function links(keys) {
    if (!keys.length) return; const w = el('div', 'bh-l');
    keys.forEach(k => { const [h, en, uk] = KB.links[k], a = el('a', '', lang === 'uk' ? uk : en); a.href = href(h); if (/^https/.test(h)) { a.target = '_blank'; a.rel = 'noopener'; } w.appendChild(a); });
    log.appendChild(w);
  }
  function chips(items) {                                        // [[label, fn, main]]
    dropChips(); if (!items.length) return; const w = el('div', 'bh-c');
    items.forEach(([t, fn, main]) => { const b = el('button', main ? 'on' : '', t); b.type = 'button'; b.addEventListener('click', () => { if (!lock) fn(b); }); w.appendChild(b); });
    log.appendChild(w); return w;
  }
  const dropChips = () => log.querySelectorAll('.bh-c').forEach(n => n.remove());
  const chipOf = id => [id === 'lead' ? U.lead : entry(id)[lang][0], () => { say(id === 'lead' ? U.lead : entry(id)[lang][0]); open(id); }, id === 'lead'];
  function say(t) { dropChips(); put('me', t); st.log.push(['me', t, lang]); save(); down(); }
  function think(fn) {
    lock++; const t = put('bot bh-t', '<i></i><i></i><i></i>', 1); down();
    setTimeout(() => { t.remove(); lock--; const before = log.lastChild; fn(); const first = before ? before.nextSibling : log.firstChild;
      if (first && first.offsetHeight > log.clientHeight * .8) first.scrollIntoView({ block: 'start' }); else down(); }, reduce ? 60 : 420);
  }
  const reply = (t, html) => { put('bot', t, html); };

  function contacts() {
    const w = el('div', 'bh-k');
    KB.contacts.forEach(([k, h, t]) => { const a = el('a'); a.href = h; if (/^https/.test(h)) { a.target = '_blank'; a.rel = 'noopener'; } a.append(el('span', '', U.cont[k]), el('b', '', t)); w.appendChild(a); });
    log.appendChild(w);
  }
  /* shows a stored answer (also used to draw the chat again on the next page) */
  function show(id, pre) {
    const e = entry(id); reply((pre ? pre + '\n' : '') + e[lang][1]);
    if (e.act === 'contacts') contacts(); links(e.l);
  }
  function open(id, pre) {
    const e = entry(id);
    if (e.ent) st.ent = e.ent; if (e.type) st.type = e.type;
    if (e.act === 'lead') { think(() => leadStart()); return; }
    if (e.act === 'calc') { think(() => { reply(e[lang][1]); calcStart(); }); return; }
    think(() => { show(id, pre); st.log.push(['a', id, lang, pre || '']); save(); chips(e.n.map(chipOf)); });
  }
  function question(text) {
    setLang(E.langOf(text, lang)); say(text); st.asked.push(text.slice(0, 200));
    const r = E.ask(text, { ent: st.ent || PG[1] }, lang);
    if (r.id) { open(r.id, r.unsure ? U.unsure : ''); return; }
    missed(text);
    think(() => {
      reply(U.miss + (r.near.length ? '\n' + U.near : '')); st.log.push(['m', '', lang]); save();
      chips(r.near.map(chipOf).concat([[U.pass_, () => { say(U.pass_); think(() => leadStart(text)); }, true]]));
    });
  }

  /* ---------- request → the same send.php as the contact form ---------- */
  const okContact = c => /[^\s@]@/.test(c) ? /[^\s@]+@[^\s@]+\.[^\s@.]{2,}/.test(c) : /[a-z][\w.]{4,}/i.test(c) || /@[\w.]{3,}/.test(c) || c.replace(/\D/g, '').length >= 9;
  const cancel = () => [U.cancel, () => { flow = null; mode(); say(U.cancel); think(() => { reply(U.cancelled); chips(first()); }); }];
  function mode(type, auto) { inp.type = type || 'text'; inp.autocomplete = auto || 'off'; inp.placeholder = U.ph; }
  function leadStart(msg, est) {
    flow = { k: 'name', msg: msg || '', est, ready: !!(msg || est) }; mode('text', 'name'); reply(U.askName); chips([cancel()]); inp.focus();
  }
  function leadStep(v) {
    say(v);
    if (flow.k === 'name') { flow.name = v; flow.k = 'contact'; mode(); think(() => { reply(U.askContact); reply(U.priv, 1); chips([cancel()]); }); return; }
    if (flow.k === 'contact') {
      if (!okContact(v)) { think(() => { reply(U.badContact); chips([cancel()]); }); return; }
      flow.contact = v; if (flow.ready) { leadSend(); return; }
      flow.k = 'msg'; think(() => { reply(U.askMsg); chips([[U.skip, () => { say(U.skip); leadSend(); }], cancel()]); }); return;
    }
    flow.msg = v; leadSend();
  }
  function leadSend() {
    const f = flow, L = { uk: KB.ui.uk, en: KB.ui.en }.uk; flow = null; mode(); dropChips();
    const bare = s => s.replace(/https?:\/\/(www\.)?|www\./gi, '');       // send.php drops messages with several links as spam
    const asked = st.asked.filter(q => q !== f.msg);
    const msg = ['[' + L.src + ']', f.est ? f.est.text : '', f.msg, asked.length ? L.asked + ': ' + asked.join(' / ') : ''].filter(Boolean).map(bare).join('\n').slice(0, 1900);
    const data = { name: f.name.slice(0, 120), contact: f.contact.slice(0, 160), type: f.est ? f.est.type : st.type, budget: f.est ? f.est.budget : '', urgent: f.est && f.est.urgent ? '1' : '', msg, page: location.href, lang, t: Math.round(performance.now()), website: '' };
    try { data.tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
    lock++; const w = put('bot', U.sending); down();
    fetch((H.dataset.base || '') + 'send.php', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
      .then(r => r.json().then(j => { if (!r.ok || !j.ok) throw 0; }))
      .then(() => { w.textContent = U.sent; st.log.push(['t', U.sent, lang]); st.asked = []; if (root.gtag) gtag('event', 'generate_lead', { lead_type: data.type || 'helper', lead_page: location.pathname }); if (root.clarity) clarity('event', 'lead'); chips(['works', 'prepare', 'steps'].map(chipOf)); })
      .catch(() => { w.textContent = U.fail; links(['tgme']); chips([[U.lead, () => leadStart(f.msg, f.est), true]]); })
      .finally(() => { lock--; save(); down(); });
  }

  /* ---------- estimate in five taps ---------- */
  function calcStart() { calcStep({ type: 0, size: 0, lang: 0, ex: new Set(), time: 0 }, 0); }
  function calcStep(s, k) {
    const C = KB.calc, name = x => x.n[lang] + (x.s ? ' · ' + x.s[lang] : ''); reply(U.q[k]);
    const pick = (field, list, f) => chips(list.map((x, i) => [f(x), () => { s[field] = i; say(f(x)); think(() => calcStep(s, k + 1 < 5 ? k + 1 : 5)); }]));
    if (k === 0) pick('type', C.CT, name);
    if (k === 1) pick('size', C.CT[s.type].sz, x => x[lang]);
    if (k === 2) pick('lang', C.CLG, x => x.n[lang]);
    if (k === 3) {
      const w = chips(C.CEX.map((x, i) => [name(x), b => { s.ex.has(i) ? s.ex.delete(i) : s.ex.add(i); b.setAttribute('aria-pressed', s.ex.has(i)); go.textContent = s.ex.size ? U.done : U.none; }]).concat([[U.none, () => {
        say([...s.ex].map(i => C.CEX[i].n[lang]).join(', ') || U.none); think(() => calcStep(s, 4)); }, true]]));
      const go = w.lastChild; [...w.children].slice(0, -1).forEach(b => b.setAttribute('aria-pressed', 'false'));
    }
    if (k === 4) chips(C.CTM.map((x, i) => [name(x), () => { s.time = i; say(x.n[lang]); think(() => estimate(s)); }]));
  }
  function estimate(s) {
    const C = KB.calc, r = E.calc(s), t = C.CT[s.type];
    const sum = money(r.lo) + '–' + money(r.hi), term = r.a + '–' + r.b + ' ' + (r.days ? U.days : U.weeks);
    const tags = [t.n[lang], t.sz[s.size][lang], C.CLG[s.lang].n[lang], ...[...s.ex].map(i => C.CEX[i].n[lang]), ...(s.time ? [C.CTM[1].n[lang]] : [])].join(', ');
    const mo = [r.care ? money(r.care) : '', r.ai ? C.CTX[lang].ai : ''].filter(Boolean).join(' + ');
    const c = el('div', 'bh-e'); c.append(el('span', '', U.est), el('b', '', sum), el('span', '', U.term + ': ' + term + (mo ? ' · ' + U.mo + ': ' + mo : '')), el('small', '', tags)); log.appendChild(c); reply(U.note);
    st.ent = ['landing', 'store', 'creative', 'auto'][s.type]; st.type = { t1: 'Landing', t2: 'Store', t3: 'Signature', t5: 'Automation' }[t.form];
    st.log.push(['t', U.est + ': ' + sum + ', ' + term + ' (' + tags + ')', lang]); save();
    const avg = (r.lo + r.hi) / 2, est = { text: U.est + ': ' + tags + ' — ' + sum + ', ' + term, type: st.type, budget: avg < 1000 ? '<1k' : avg <= 3000 ? '1-3k' : '3k+', urgent: s.time };
    chips([[U.sendEst, () => { say(U.sendEst); think(() => leadStart('', est)); }, true], [U.again, () => { say(U.again); think(calcStart); }], chipOf('contact')]);
  }

  /* ---------- window ---------- */
  function hello() { reply(U.hi); chips(first()); }
  function restore() {
    log.textContent = ''; if (!st.log.length) { hello(); return; }
    let l = null; st.log.forEach(x => { setLang(x[2]); if (x[0] === 'me') put('me', x[1]); else if (x[0] === 'a' && entry(x[1])) { show(x[1], x[3]); l = x; } else if (x[0] === 'm') reply(U.miss); else if (x[0] === 't') reply(x[1]); });
    chips(PG[0] || !l || !entry(l[1]).n.length ? first() : entry(l[1]).n.map(chipOf)); log.scrollTop = log.scrollHeight;
  }
  function build() {
    const I = d => '<svg viewBox="0 0 20 20" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + d + '</svg>';
    box = el('section', 'bh'); box.id = 'bh'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', U.name); box.setAttribute('data-lenis-prevent', '');
    box.innerHTML = '<header><i class="bh-d" aria-hidden="true"></i><div><b></b><span></span></div><button type="button" class="bh-r">' + I('<path d="M4 10a6 6 0 1 0 2-4.5M4 3.5V7h3.5"/>') + '</button><button type="button" class="bh-x">' + I('<path d="m5 5 10 10M15 5 5 15"/>') + '</button></header>'
      + '<div class="bh-log" role="log" aria-live="polite" tabindex="0"></div><form autocomplete="off"><input type="text" name="q" maxlength="400" enterkeyhint="send"><button type="submit">' + I('<path d="M10 16V4M5 9l5-5 5 5"/>') + '</button></form>';
    D.body.appendChild(box); log = box.querySelector('.bh-log'); form = box.querySelector('form'); inp = form.querySelector('input');
    const t = () => { box.querySelector('header b').textContent = U.name; box.querySelector('header span').textContent = U.sub; box.querySelector('.bh-r').setAttribute('aria-label', U.reset); box.querySelector('.bh-r').title = U.reset; box.querySelector('.bh-x').setAttribute('aria-label', U.close); inp.placeholder = U.ph; inp.setAttribute('aria-label', U.ph); form.querySelector('button').setAttribute('aria-label', U.send); log.setAttribute('aria-label', U.name); };
    t();
    form.addEventListener('submit', e => { e.preventDefault(); const v = inp.value.trim(); if (!v || lock) return; inp.value = ''; flow ? leadStep(v) : question(v); });
    box.querySelector('.bh-x').addEventListener('click', close);
    box.querySelector('.bh-r').addEventListener('click', () => { if (lock) return; st = { log: [], ent: '', asked: [], type: '' }; flow = null; setLang(pageLang()); mode(); save(); restore(); });
    D.addEventListener('keydown', e => { if (e.key === 'Escape' && box.classList.contains('on')) close(); });
    load(); restore(); setLang(pageLang());
    const vv = root.visualViewport;                                       // phones: the keyboard must not cover the input
    if (vv) { const fit = () => { if (matchMedia('(max-width:600px)').matches) { box.style.height = vv.height + 'px'; box.style.top = vv.offsetTop + 'px'; } else box.style.height = box.style.top = ''; }; vv.addEventListener('resize', fit); vv.addEventListener('scroll', fit); addEventListener('resize', fit); fit(); }
  }
  function close() { box.classList.remove('on'); H.classList.remove('bh-on'); if (opener) { opener.setAttribute('aria-expanded', 'false'); opener.focus({ preventScroll: true }); } }
  root.bdHelper = btn => {
    opener = btn; if (!box) { build(); box.offsetWidth; }
    if (box.classList.contains('on')) { close(); return; }
    box.classList.add('on'); H.classList.add('bh-on'); btn.setAttribute('aria-expanded', 'true'); log.scrollTop = log.scrollHeight;
    if (matchMedia('(hover:hover)').matches) inp.focus({ preventScroll: true }); else box.querySelector('.bh-x').focus({ preventScroll: true });
  };
})(typeof window !== 'undefined' ? window : globalThis);
