/* Bilan Design — client brief: steps, live sheet, draft in localStorage, → brief.php → Telegram */
(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const f = $('#bf'); if (!f) return;
const de = document.documentElement, KEY = 'brief', D = typeof UK === 'object' ? UK : {};
const uk = () => de.lang === 'uk', T = (en, u) => uk() ? u : en;
const TYPES = ['landing', 'website', 'store', 'automation'];
const panes = $$('.pn', f), qs = $$('.q', f), nav = $$('.st button', f), note = $('#bn'), last = panes.length - 1;
const t0 = performance.now();
let step = 0, reached = 0, draft = false;

/* ---------- answers ---------- */
const type = () => (f.elements.type.value || '');
const live = q => !q.dataset.for || q.dataset.for.split(' ').includes(type());
const boxes = q => $$('.chs input', q);
const label = q => $('legend [data-i^="q."], .ql [data-i]', q);
const strip = s => { const d = document.createElement('div'); d.innerHTML = s; return d.textContent.trim(); };
// client: true → page language, false → always Ukrainian (that is what I read in Telegram)
function answer(q, client) {
  const b = boxes(q);
  if (!b.length) return $('input,textarea', q).value.trim();
  return b.filter(x => x.checked).map(x => { const l = x.nextElementSibling; return client ? l.textContent : strip(D[l.dataset.i] || l.textContent); }).join(', ');
}
const question = (q, client) => { const l = label(q); return client ? l.textContent : strip(D[l.dataset.i] || l.textContent); };

/* ---------- draft ---------- */
function save() {
  const o = { type: type(), step, reached };
  qs.forEach(q => { const b = boxes(q), id = q.dataset.q; const v = b.length ? b.filter(x => x.checked).map(x => x.value) : $('input,textarea', q).value; if (v.length) o['q_' + id] = v; });
  try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) {}
}
function load() {
  let o = null; try { o = JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) {}
  if (!o) return;
  draft = true;
  if (TYPES.includes(o.type)) $('#ty-' + o.type).checked = true;
  qs.forEach(q => { const v = o['q_' + q.dataset.q]; if (v == null) return; const b = boxes(q); if (b.length) b.forEach(x => { x.checked = v.includes(x.value); }); else $('input,textarea', q).value = v; });
  reached = Math.min(last, +o.reached || 0); step = Math.min(last, +o.step || 0);
}

/* ---------- live sheet ---------- */
let seen = null;
function sheet() {
  qs.forEach(q => { q.hidden = !live(q); });
  const act = qs.filter(live), done = act.filter(q => answer(q)), n = done.length + (type() ? 1 : 0), p = Math.round(n / (act.length + 1) * 100);
  $('#sp').textContent = p + '%'; $('#sb').style.transform = 'scaleX(' + p / 100 + ')';
  const t = $('#st'), c = $('#b-company').value.trim(), tl = type() ? $('#ty-' + type() + '+label b').textContent : '';
  t.textContent = c || tl || T('New project', D['sh.new'] || 'Новий проєкт');
  if (c && tl) { const s = document.createElement('small'); s.textContent = tl; t.append(s); }
  const left = act.length + 1 - n;
  $('#sm').textContent = !n ? '' : left === 0 ? T('Everything is filled in, you can send it.', 'Усе заповнено, можна надсилати.') : step === last ? T('Leave a contact and send it.', 'Залиште контакт і надсилайте.')
    : p >= 50 ? T('More than half is done.', 'Більше половини вже є.') : T('Good start.', 'Гарний початок.');
  const now = new Set(done.map(q => q.dataset.q)), dl = $('#sl'); dl.textContent = '';
  done.filter(q => q.dataset.q !== 'company').forEach(q => {
    const b = document.createElement('button'), a = document.createElement('span'), d = document.createElement('b'), w = document.createElement('li');
    b.type = 'button'; a.textContent = question(q, true); d.textContent = answer(q, true);
    b.append(a, d); w.append(b); dl.append(w); if (seen && !seen.has(q.dataset.q)) { w.className = 'nw'; if (dl.scrollHeight > dl.clientHeight) dl.scrollTop = w.offsetTop - dl.offsetTop - 60; }
    b.addEventListener('click', () => { go(+q.closest('.pn').dataset.step); ($('input:checked,input,textarea', q)).focus({ preventScroll: true }); toView(q); });
  });
  seen = now;
}
const toView = el => { const y = el.getBoundingClientRect().top + scrollY - 110; window.lenis ? lenis.scrollTo(y, { duration: .8 }) : scrollTo({ top: y, behavior: 'smooth' }); };
const grow = a => { a.style.height = 'auto'; a.style.height = a.scrollHeight + 2 + 'px'; };

/* ---------- steps ---------- */
function go(i, user = true) {
  if (i > 0 && !type()) { step = 0; note.textContent = T('Choose what we are making first.', 'Спершу оберіть, що робимо.'); i = 0; } else note.textContent = '';
  f.style.setProperty('--dir', i < step ? -1 : 1); step = i; reached = Math.max(reached, i);
  panes.forEach((p, k) => { p.hidden = k !== i; p.classList.toggle('go', user && k === i); });
  nav.forEach((b, k) => { b.classList.toggle('on', k === i); b.classList.toggle('dn', k < i); b.disabled = k > reached; k === i ? b.setAttribute('aria-current', 'step') : b.removeAttribute('aria-current'); });
  $('#bb').hidden = i === 0; $('#bx').hidden = i === last; $('#bs').hidden = $('#bp').hidden = i !== last;
  sheet(); $$('textarea', panes[i]).forEach(a => { if (!a.closest('[hidden]')) grow(a); }); save();
  if (user) { $('h2', panes[i]).focus({ preventScroll: true }); const r = f.getBoundingClientRect(); if (r.top < 60 || r.top > innerHeight * .5) toView(f); }
}
panes.forEach(p => [...p.children].forEach((c, n) => c.style.setProperty('--n', n)));
nav.forEach((b, k) => b.addEventListener('click', () => go(k)));
$('#bx').addEventListener('click', () => go(step + 1));
$('#bb').addEventListener('click', () => go(step - 1));
// a click (not arrow keys) on a project type goes straight to the next step
$$('.ty label', f).forEach(l => l.addEventListener('click', () => setTimeout(() => go(1), 260)));
// a second tap on a chosen single answer clears it
$$('.chs input[type=radio]', f).forEach(x => { const l = x.nextElementSibling; let was = false;
  l.addEventListener('pointerdown', () => { was = x.checked; });
  l.addEventListener('click', e => { if (was) { e.preventDefault(); was = false; x.checked = false; x.dispatchEvent(new Event('input', { bubbles: true })); } }); });
let tm = 0;
f.addEventListener('input', e => {
  if (e.target.tagName === 'TEXTAREA') grow(e.target);
  const q = e.target.closest('.q'); if (q) q.classList.remove('er');
  clearTimeout(tm); tm = setTimeout(() => { sheet(); save(); }, 160);
});
addEventListener('pagehide', () => { if (!f.hidden) save(); });
f.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.matches('input') && step < last) { e.preventDefault(); go(step + 1); } });

/* ---------- copy for the client ---------- */
const text = () => {
  const L = [T('PROJECT BRIEF', 'БРИФ') + ' — ' + ($('#b-company').value.trim() || f.elements.name.value.trim()), type() ? $('#ty-' + type() + '+label b').textContent : '', new Date().toLocaleDateString(uk() ? 'uk-UA' : 'en-GB'), ''];
  qs.filter(live).forEach(q => { const a = answer(q, true); if (a) L.push(question(q, true), a, ''); });
  return L.concat('Bilan Design · bilandesign.site · Telegram @bilan_valentyn').join('\r\n');
};
let copy = '';
$('[data-copy]').addEventListener('click', () => {
  const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob(['\ufeff' + copy], { type: 'text/plain;charset=utf-8' }));
  a.download = 'brief-bilan-design.txt'; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
});

/* ---------- send ---------- */
const okContact = c => /[^\s@]@/.test(c) ? /[^\s@]+@[^\s@]+\.[^\s@.]{2,}/.test(c)
  : /[a-z][\w.]{4,}/i.test(c) || /@[\w.]{3,}/.test(c) || c.replace(/\D/g, '').length >= 9;
const bad = (el, m) => { note.textContent = m; el.closest('.q').classList.add('er'); el.focus(); };
f.addEventListener('submit', async e => {
  e.preventDefault();
  if (step < last) { go(step + 1); return; }
  const n = $('#b-name'), c = f.elements.contact;
  if (!type()) { go(0); return; }
  if (!n.value.trim()) return bad(n, T('Please write your name.', 'Напишіть, будь ласка, ім’я.'));
  if (!okContact(c.value.trim())) return bad(c, T('Please check your contact: @telegram, email or phone number.', 'Перевірте контакт: @telegram, email або номер телефону.'));
  const act = qs.filter(live), pick = id => { const q = act.find(x => x.dataset.q === id); return q ? answer(q) : ''; };
  const items = act.filter(q => !['name', 'contact'].includes(q.dataset.q)).map(q => ({ s: strip(D['s.' + q.closest('.pn').dataset.step] || ''), q: question(q), a: answer(q) })).filter(x => x.a);
  const data = { name: n.value.trim(), contact: c.value.trim(), type: type(), company: $('#b-company').value.trim(), budget: pick('budget'), when: pick('when'),
    items, total: act.length - 2, website: f.elements.website.value, lang: de.lang, page: location.href, t: Math.round(performance.now() - t0) + (draft ? 1e4 : 0)   /* a returning client may send at once */ };
  const b = $('#bs'); b.disabled = true; note.textContent = T('Sending…', 'Надсилаю…');
  try {
    const r = await fetch((de.dataset.base || '') + 'brief.php', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) });
    const j = await r.json().catch(() => ({}));
    if (!r.ok || !j.ok) throw new Error(j.e || r.status);
    if (!/\[test\]/i.test(data.name)) { if (window.gtag) gtag('event', 'generate_lead', { lead_type: 'brief_' + data.type }); if (window.clarity) clarity('event', 'brief'); }
    copy = text(); try { localStorage.removeItem(KEY); } catch (e) {}
    clearTimeout(tm); f.hidden = true; const k = $('#bk'); k.hidden = false; k.focus({ preventScroll: true }); toView(k);
    $('#sm').textContent = T('Sent.', 'Надіслано.'); $('.sh-n').hidden = true; $('#sp').textContent = '100%'; $('#sb').style.transform = 'none'; $$('#sl button').forEach(x => { x.disabled = true; });
  } catch (err) {
    note.textContent = T('Couldn’t send it. Your answers are saved: try again in a minute or message me on Telegram @bilan_valentyn.', 'Не вдалося надіслати. Відповіді збережено: спробуйте за хвилину або напишіть мені в Telegram @bilan_valentyn.');
  } finally { b.disabled = false; }
});

/* ---------- start: draft, then the personal link (?type=store&for=Company) ---------- */
load();
const u = new URLSearchParams(location.search), ut = u.get('type'), uf = (u.get('for') || '').slice(0, 80).trim();
if (TYPES.includes(ut) && ut !== type()) { $('#ty-' + ut).checked = true; if (!step) step = 1; }
if (uf && !$('#b-company').value) $('#b-company').value = uf;
go(step, false);
addEventListener('langchange', sheet);
})();
