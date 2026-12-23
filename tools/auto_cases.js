/* case scenes: steps switch on one by one while the scene is on screen, then start again */
(function () {
  var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('.scn').forEach(function (sc) {
    var el = [].slice.call(sc.querySelectorAll('[data-s]')), n = +sc.dataset.n, k = 0, id = 0;
    var draw = function () {
      el.forEach(function (e) { e.classList.toggle('on', +e.dataset.s <= k); if (e.dataset.off) e.classList.toggle('off', +e.dataset.off <= k); });
    };
    if (still) { k = 99; draw(); return; }
    var step = function () { k += .5; if (k > n + 4) k = 0; draw(); };
    new IntersectionObserver(function (es) {
      var v = es[es.length - 1].isIntersecting; sc.classList.toggle('run', v); clearInterval(id);
      if (v) id = setInterval(step, 420);
    }, { threshold: .25 }).observe(sc);
  });
})();
/* Make.com screenshots: click → full screen, arrows inside one case */
(function () {
  var lb = document.getElementById('lb'); if (!lb || !lb.showModal) return;
  var im = lb.querySelector('img'), cap = lb.querySelector('p'), nav = [].slice.call(lb.querySelectorAll('[data-d]')), set = [], i = 0;
  var show = function () { im.src = set[i].querySelector('img').src; cap.textContent = im.alt = set[i].querySelector('.shc').textContent; nav.forEach(function (b) { b.hidden = set.length < 2; }); lb.firstElementChild.scrollLeft = 0; };
  document.querySelectorAll('.shb').forEach(function (b) {
    b.addEventListener('click', function () { set = [].slice.call(b.parentNode.children); i = set.indexOf(b); show(); lb.showModal(); if (window.lenis) lenis.stop(); });
  });
  var go = function (d) { if (set.length > 1) { i = (i + d + set.length) % set.length; show(); } };
  nav.forEach(function (b) { b.addEventListener('click', function () { go(+b.dataset.d); }); });
  lb.addEventListener('click', function (e) { if (e.target === lb || e.target.closest('[data-x]')) lb.close(); });
  lb.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') go(1); if (e.key === 'ArrowLeft') go(-1); });
  lb.addEventListener('close', function () { if (window.lenis) lenis.start(); });
})();
