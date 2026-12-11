/* Light smooth scroll (Lenis). Wheel only; touch stays native. */
(function () {
  if (!window.Lenis || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const lenis = new Lenis({ lerp: 0.11, wheelMultiplier: 0.95, anchors: { offset: -90 }, autoRaf: true });
  window.lenis = lenis;
})();
