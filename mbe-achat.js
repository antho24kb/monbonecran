/* Barre d'achat mobile des fiches techniques (04/12/2026).
   Visible une fois le bloc « Où acheter » dépassé, masquée dès qu'un autre bouton d'achat est à l'écran,
   refermable (mémorisé pour la session). Le clic est suivi par mbe-analytics.js (placement barre_mobile). */
(function () {
  var bar = document.querySelector(".achat-bar"), top = document.querySelector(".achat");
  if (!bar || !top || !("IntersectionObserver" in window)) return;
  try { if (sessionStorage.getItem("mbe_bar_off")) return; } catch (e) {}
  var past = false, seen = [], off = false;
  function upd() {
    var on = !off && past && seen.length === 0;
    bar.classList.toggle("on", on);
    document.body.classList.toggle("bar-on", on);
  }
  new IntersectionObserver(function (es) {
    es.forEach(function (e) { past = !e.isIntersecting && e.boundingClientRect.top < 0; });
    upd();
  }).observe(top);
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      var i = seen.indexOf(e.target);
      if (e.isIntersecting && i < 0) seen.push(e.target);
      if (!e.isIntersecting && i >= 0) seen.splice(i, 1);
    });
    upd();
  });
  Array.prototype.forEach.call(document.querySelectorAll('main a[rel~="sponsored"]'), function (a) {
    if (!bar.contains(a)) io.observe(a);
  });
  bar.querySelector("button").addEventListener("click", function () {
    off = true; upd();
    try { sessionStorage.setItem("mbe_bar_off", "1"); } catch (e) {}
  });
})();
