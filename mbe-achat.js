/* Barre d'achat mobile des fiches techniques (04/12/2026).
   Visible une fois le bloc « Où acheter » dépassé, masquée dès qu'un autre bouton d'achat est à l'écran,
   refermable (mémorisé pour la session). Le clic est suivi par mbe-analytics.js (placement barre_mobile). */
/* Barre d'achat : contenu centré et remonté du bord bas. Ici pour éviter de régénérer les fiches. */
(function () {
  var st = document.createElement("style");
  st.textContent = "@media(max-width:760px){body .achat-bar.on{justify-content:center;gap:12px;padding:12px 16px calc(24px + env(safe-area-inset-bottom))}" +
    "body .achat-bar .t{flex:1;text-align:center}body .achat-bar .t b{white-space:normal}body.bar-on main{padding-bottom:130px}}";
  document.head.appendChild(st);
})();

/* Transition fondu zoom entre les pages (fiches, accueil et rubriques). */
(function () {
  var vt = document.createElement("style");
  vt.textContent = "::view-transition-old(root){animation:mbeOut .65s cubic-bezier(.4,0,.2,1) both}" +
    "::view-transition-new(root){animation:mbeIn .65s cubic-bezier(.4,0,.2,1) both}" +
    "@keyframes mbeOut{to{opacity:0;transform:scale(1.12);filter:blur(10px)}}" +
    "@keyframes mbeIn{from{opacity:0;transform:scale(.9);filter:blur(10px)}}";
  document.head.appendChild(vt);
  function entree() {
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches || !document.body.animate) return;
    document.body.animate([{opacity: 0, transform: "scale(.9)", filter: "blur(10px)"}, {opacity: 1, transform: "scale(1)", filter: "blur(0px)"}],
      {duration: 650, easing: "cubic-bezier(.4,0,.2,1)", id: "mbeEntree"});
  }
  var nav = (performance.getEntriesByType("navigation")[0] || {}).type;
  if (nav === "back_forward" || document.referrer.indexOf(location.origin + "/") === 0) entree();
  window.addEventListener("pageshow", function (e) { if (e.persisted) entree(); });
})();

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
