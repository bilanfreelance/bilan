/* Bilan Design — service pages & blog: i18n fallback, header, reveal, scenes */
(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const de = document.documentElement;
const DICT = typeof UK === 'object' ? UK : {};
const nodes = $$('[data-i]'), EN = {};
nodes.forEach(n => { if (!(n.dataset.i in EN)) EN[n.dataset.i] = n.innerHTML; });
let lang = de.lang === 'uk' ? 'uk' : 'en';
const T = (en, uk) => lang === 'uk' ? uk : en;
const sleep = ms => new Promise(r => setTimeout(r, ms));

function apply(l) {               // in-place fallback (when /uk/ isn't built)
  lang = l; de.lang = l;
  const d = l === 'uk' ? DICT : EN;
  nodes.forEach(n => { const v = d[n.dataset.i]; if (v != null) n.innerHTML = v; });
  setLangBtns(); dispatchEvent(new Event('langchange'));
}
function setLangBtns() { $$('.lang button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.lang === lang))); }
$$('.lang button').forEach(b => b.addEventListener('click', () => { if (b.dataset.lang === lang) return; if (window.bdGoLang) bdGoLang(b.dataset.lang, apply); else apply(b.dataset.lang); }));
setLangBtns();

/* menu, header, reveal, button glow */
(() => {
  const b = $('#bgr'), m = $('#mnav'); if (!b || !m) return;
  const set = v => { de.classList.toggle('mopen', v); b.setAttribute('aria-expanded', String(v)); m.setAttribute('aria-hidden', String(!v)); if (window.lenis) v ? lenis.stop() : lenis.start(); };
  b.addEventListener('click', () => set(!de.classList.contains('mopen')));
  m.addEventListener('click', e => { if (e.target.closest('a')) set(false); });
  addEventListener('keydown', e => { if (e.key === 'Escape') set(false); });
  addEventListener('resize', () => { if (innerWidth > 1100) set(false); });
})();
const hdr = $('.hdr'), sc = () => hdr && hdr.classList.toggle('sc', scrollY > 40);
addEventListener('scroll', sc, { passive: true }); sc();
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: .06 });
$$('[data-r]').forEach(el => io.observe(el));
document.addEventListener('pointermove', e => { const t = e.target.closest('.btn'); if (!t) return; const r = t.getBoundingClientRect(); t.style.setProperty('--x', ((e.clientX - r.left) / r.width * 100) + '%'); t.style.setProperty('--y', ((e.clientY - r.top) / r.height * 100) + '%'); }, { passive: true });

/* article: reading progress + active TOC item */
const prog = $('.prog');
if (prog) {
  const art = $('.prose'), links = $$('.toc a'), hs = links.map(a => document.getElementById(a.getAttribute('href').slice(1)));
  let raf = 0;
  const upd = () => { raf = 0; const r = art.getBoundingClientRect(), p = Math.min(1, Math.max(0, -r.top / Math.max(1, r.height - innerHeight))); prog.style.setProperty('--p', p.toFixed(4));
    let k = 0; hs.forEach((h, i) => { if (h && h.getBoundingClientRect().top < 160) k = i; }); links.forEach((a, i) => a.classList.toggle('on', i === k)); };
  addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(upd); }, { passive: true }); upd();
}

/* ---------- scenes: run only while visible ---------- */
const SC = {};
const seen = new IntersectionObserver(es => es.forEach(e => {
  const s = e.target; s.classList.toggle('run', e.isIntersecting);
  const f = SC[s.dataset.scene]; if (!f) return;
  if (e.isIntersecting && !s._live) { s._live = true; s._gen = (s._gen || 0) + 1; f(s, s._gen).catch(() => {}); }
  if (!e.isIntersecting) { s._live = false; s._gen = (s._gen || 0) + 1; }
}), { threshold: .2 });
const alive = (s, g) => s._live && s._gen === g;
addEventListener('langchange', () => $$('.scn').forEach(s => { if (s._live) { s._gen++; s._live = false; seen.unobserve(s); seen.observe(s); } }));

SC.shop = async (s, g) => {
  const add = $('.add', s), cart = $('.cart b', s), stk = $('.stk b', s), toast = $('.toast', s), ptr = $('.ptr', s);
  let n = +cart.textContent || 0, q = +stk.textContent || 12, ord = 1048;
  const sumEl = $('.toast span', s), em = $('.toast em', s);
  while (alive(s, g)) {
    const r = s.getBoundingClientRect(), a = add.getBoundingClientRect();
    ptr.style.transform = `translate(${s.clientWidth * .9}px,${s.clientHeight * .95}px)`; await sleep(700); if (!alive(s, g)) return;
    ptr.style.transform = `translate(${a.left - r.left + a.width * .55}px,${a.top - r.top + a.height * .5}px)`; await sleep(1000); if (!alive(s, g)) return;
    add.classList.add('prs'); await sleep(180); add.classList.remove('prs');
    cart.textContent = ++n; cart.parentNode.classList.add('bump'); setTimeout(() => cart.parentNode.classList.remove('bump'), 600);
    await sleep(700); if (!alive(s, g)) return;
    q = q <= 3 ? 12 : q - 1; stk.textContent = q;
    sumEl.innerHTML = T(`New order #${++ord} · $129<small>Paid · Nova Poshta · stock updated</small>`, `Нове замовлення #${++ord - 0} · 5 290 ₴<small>Оплачено · Нова пошта · залишок оновлено</small>`);
    em.textContent = T('0.4 s', '0,4 с');
    toast.classList.add('in'); await sleep(2600); toast.classList.remove('in'); await sleep(900);
  }
};
SC.land = async (s, g) => {
  const rows = $$('.fn div', s);
  while (alive(s, g)) {
    rows.forEach(d => d.style.setProperty('--w', '0%'));
    const V = 900 + Math.round(Math.random() * 400), cta = Math.round(V * (.42 + Math.random() * .1)), L = Math.round(V * (.055 + Math.random() * .025));
    const vals = [V, cta, L, (L / V * 100).toFixed(1).replace('.', T('.', ',')) + '%'], ws = ['100%', (cta / V * 100) + '%', (L / V * 400) + '%', (L / V * 400) + '%'];
    for (let i = 0; i < rows.length; i++) {
      if (!alive(s, g)) return;
      const b = $('b', rows[i]); rows[i].style.setProperty('--w', ws[i]);
      if (i < 3) { const to = vals[i], t0 = performance.now(); await new Promise(res => { (function f(now) { const k = Math.min(1, (now - t0) / 900); b.textContent = Math.round(to * (1 - Math.pow(1 - k, 3))).toLocaleString(lang === 'uk' ? 'uk-UA' : 'en-US'); k < 1 && alive(s, g) ? requestAnimationFrame(f) : res(); })(t0); }); }
      else b.textContent = vals[3];
      await sleep(350);
    }
    await sleep(4200);
  }
};
const BOT = {
  en: [['Telegram', 'Do you deliver to Lutsk tomorrow?', 'Yes! Order before 18:00 and it arrives tomorrow. Shall I check your item?'],
       ['Instagram', 'How much is the 55" TV from your post?', '$489 — in stock. I can reserve it for you and send a payment link 👇'],
       ['WhatsApp', 'Can I book a call with a manager?', 'Sure — free slots tomorrow: 10:00, 12:30, 16:00. Which one suits you?'],
       ['Website', 'Do you have a warranty?', '12 months official warranty + 14 days to return. Want the full terms?']],
  uk: [['Telegram', 'Доставите в Луцьк на завтра?', 'Так! Замовте до 18:00 — і завтра товар у вас. Перевірити наявність?'],
       ['Instagram', 'Скільки коштує телевізор 55" з посту?', '19 990 ₴ — є в наявності. Можу зарезервувати й надіслати посилання на оплату 👇'],
       ['WhatsApp', 'Можна записатися на дзвінок з менеджером?', 'Звісно — завтра вільно о 10:00, 12:30 і 16:00. Який час зручний?'],
       ['Сайт', 'Чи є гарантія?', '12 місяців офіційної гарантії + 14 днів на повернення. Надіслати повні умови?']]
};
SC.bot = async (s, g) => {
  const tabs = $$('.ch span', s), box = $('.ms', s); let k = 0;
  const add = (cls, html) => { const m = document.createElement('div'); m.className = 'm ' + cls; m.innerHTML = html; box.appendChild(m); while (box.children.length > 5) box.firstChild.remove(); return m; };
  while (alive(s, g)) {
    const [ch, q, a] = BOT[lang][k++ % 4];
    tabs.forEach((t, i) => t.classList.toggle('on', i === (k - 1) % 4));
    add('c', '').textContent = q; await sleep(800); if (!alive(s, g)) return;
    const ty = add('a ty', '<i></i><i></i><i></i>'); await sleep(900); ty.remove(); if (!alive(s, g)) return;
    const m = add('a', `<small>AI · ${ch} · ${T('1.2 s', '1,2 с')}</small>`); m.appendChild(document.createTextNode(a));
    await sleep(2600);
  }
};
SC.build = async () => {};
$$('.scn').forEach(s => seen.observe(s));
})();

/* hero stage: step list highlights in a loop while the scene is visible */
document.querySelectorAll('.stage').forEach(st => {
  const li = [...st.querySelectorAll('.stage-l li')]; if (!li.length) return;
  let i = 0, t = null;
  const step = () => { li.forEach((x, k) => x.classList.toggle('on', k === i)); i = (i + 1) % li.length; };
  new IntersectionObserver(es => es.forEach(e => {
    clearInterval(t); t = null;
    if (e.isIntersecting && !matchMedia('(prefers-reduced-motion: reduce)').matches) { step(); t = setInterval(step, 2600); }
    else if (e.isIntersecting) li.forEach(x => x.classList.add('on'));
  })).observe(st);
});
