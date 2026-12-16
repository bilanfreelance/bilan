/* Bilan Design — theme switch (dark default ↔ light), shared by every page */
(function () {
  var de = document.documentElement;
  var BG = [243, 241, 236]; // light page background

  function rgb(c) {
    c = String(c || '').trim();
    var m = c.match(/^#([0-9a-f]{3}|[0-9a-f]{6})$/i);
    if (m) { var h = m[1]; if (h.length === 3) h = h.replace(/./g, '$&$&'); return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)]; }
    m = c.match(/rgba?\(([^)]+)\)/); if (m) return m[1].split(',').slice(0, 3).map(Number);
    return null;
  }
  function lum(a) { return a.map(function (v) { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }).reduce(function (s, v, i) { return s + v * [.2126, .7152, .0722][i]; }, 0); }
  function contrast(a, b) { var x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); }
  // darken an accent until it reads on the light background (≥ 3:1)
  function ink(c) {
    if (!isLight()) return c;
    var a = rgb(c); if (!a) return c;
    var k = 0; while (contrast(a, BG) < 3.2 && k++ < 40) a = a.map(function (v) { return Math.round(v * .94); });
    return 'rgb(' + a.join(',') + ')';
  }
  function isLight() { return de.dataset.theme === 'light'; }
  window.bdInk = ink;

  // case pages: their accent comes from `html.case-theme{--acc}` and `main{--case}`
  var caseCol = null;
  function fixCase() {
    var main = document.querySelector('main[style*="--case"]'); if (!main) return;
    if (!caseCol) caseCol = getComputedStyle(main).getPropertyValue('--case').trim();
    if (isLight()) { var c = ink(caseCol); main.style.setProperty('--case', c); de.style.setProperty('--acc', c); }
    else { main.style.setProperty('--case', caseCol); de.style.removeProperty('--acc'); }
  }

  function setMeta() {
    var m = document.querySelector('meta[name="theme-color"]'); if (m) m.setAttribute('content', isLight() ? '#f3f1ec' : '#060606');
    var b = document.querySelectorAll('.thm'); for (var i = 0; i < b.length; i++) { b[i].setAttribute('aria-pressed', String(isLight())); b[i].setAttribute('aria-label', isLight() ? 'Switch to dark theme' : 'Switch to light theme'); }
  }

  function apply(t) {
    if (t === 'light') de.dataset.theme = 'light'; else delete de.dataset.theme;
    try { localStorage.setItem('theme', t); } catch (e) {}
    fixCase(); setMeta();
    window.dispatchEvent(new Event('themechange'));
  }

  function toggle(e) {
    var next = isLight() ? 'dark' : 'light';
    var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (!document.startViewTransition || reduce) { apply(next); return; }
    var r = e && e.currentTarget ? e.currentTarget.getBoundingClientRect() : { left: innerWidth - 40, top: 30, width: 0, height: 0 };
    var x = r.left + r.width / 2, y = r.top + r.height / 2;
    var R = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
    de.classList.add('notr');
    var vt = document.startViewTransition(function () { apply(next); });
    vt.ready.then(function () {
      de.animate({ clipPath: ['circle(0px at ' + x + 'px ' + y + 'px)', 'circle(' + R + 'px at ' + x + 'px ' + y + 'px)'] },
        { duration: 700, easing: 'cubic-bezier(.65,0,.25,1)', pseudoElement: '::view-transition-new(root)' });
    }).catch(function () {});
    vt.finished.then(function () { de.classList.remove('notr'); }, function () { de.classList.remove('notr'); });
  }

  function init() {
    var b = document.querySelectorAll('.thm');
    for (var i = 0; i < b.length; i++) b[i].addEventListener('click', toggle);
    fixCase(); setMeta();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
