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
