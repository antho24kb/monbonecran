/* Barre d'achat mobile des fiches techniques (04/12/2026).
   Visible une fois le bloc « Où acheter » dépassé, masquée dès qu'un autre bouton d'achat est à l'écran,
   refermable (mémorisé pour la session). Le clic est suivi par mbe-analytics.js (placement barre_mobile). */
/* Couleurs des fiches techniques (accord avec l'accueil). Ici pour éviter de régénérer les 600 fiches. */
(function () {
  if (location.pathname.indexOf("/fiches/") !== 0) return;
  var st = document.createElement("style");
  st.textContent = ":root{--bg:#F3EBFF;--line:rgba(109,40,217,.22);--gold:#6D28D9;--gold2:#5B21B6;--accent:#6D28D9;--ink:#24143F;--muted:#5E5276}" +
    "html{background:#F3EBFF}" +
    "body{background:linear-gradient(180deg,#FFD9BF 0,#EADBFF 420px,#F6E4F4 60%,#FFE1CC 100%);color:var(--ink)}" +
    "h1{color:#2A1070}h1::before{color:#C2410C}" +
    "h2{color:#3B1A8F}h2::after{content:'';display:block;width:56px;height:4px;border-radius:4px;margin-top:8px;background:linear-gradient(90deg,#FF8A1F,#8B4DFF)}" +
    ".card{background:linear-gradient(160deg,#fff 0,#FBF8FF 45%,#F1E8FF 100%);border-color:var(--line);box-shadow:0 14px 34px rgba(76,29,149,.14)}" +
    "body .tv-photo{border:3px solid transparent;background:linear-gradient(#fff,#fff) padding-box,linear-gradient(135deg,#FF8A1F,#8B4DFF) border-box;box-shadow:0 14px 34px rgba(76,29,149,.18)}" +
    "th,body .ess dt{color:#6D28D9}th,td,body .ess>div{border-bottom-color:rgba(109,40,217,.14)}" +
    ".card li a,.lk,.btn,body .fa-reg{background:#fff;border-color:var(--line)}" +
    "body .fa-none{background:#F1E8FF}" +
    "body main .buy,body main .fa-buy,body .achat-bar .buy{background:linear-gradient(135deg,#C2410C,#6D28D9);color:#fff;box-shadow:0 10px 24px rgba(109,40,217,.32)}" +
    "body main .fa-buy small{color:#fff}" +
    "body .achat-bar.on{background:rgba(249,245,255,.97)}";
  document.head.appendChild(st);
})();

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

/* Prix marchands (data/prix.json, mis à jour chaque jour). Un prix de plus de 48 h n'est pas affiché. */
(function () {
  if (!window.fetch) return;
  fetch("/data/prix.json", {cache: "no-cache"}).then(function (r) { return r.json(); }).then(function (prix) {
    function frais(a) {
      var q = new URL(a.href, location.href).searchParams, dest = q.get("url") || q.get("ued");
      var e = dest && prix[dest.split("?")[0]];
      return e && Date.now() - Date.parse(e.releve) < 48 * 3600e3 ? e : null;
    }
    function texte(montant) {
      return "À partir de " + Math.round(montant).toLocaleString("fr-FR", {style: "currency", currency: "EUR", minimumFractionDigits: 0, maximumFractionDigits: 0});
    }
    function poser() {
      /* encart LG de l'accueil : un seul prix par modèle (le plus bas), au-dessus des boutons de taille */
      Array.prototype.forEach.call(document.querySelectorAll(".lgp-b:not([data-prix])"), function (bloc) {
        bloc.setAttribute("data-prix", "");
        var tous = Array.prototype.map.call(bloc.querySelectorAll("a"), frais).filter(Boolean);
        if (!tous.length) return;
        var p = document.createElement("p");
        p.className = "lgp-prix";
        p.style.cssText = "margin:10px 0 0;font-weight:800;font-size:1.1rem;color:#A50034";
        p.textContent = texte(Math.min.apply(null, tous.map(function (e) { return e.prix; })));
        bloc.parentNode.insertBefore(p, bloc);
      });
      /* cartes « Trouver sa télé » et classements : le prix le plus bas de la taille proposée, visible sans ouvrir la liste */
      Array.prototype.forEach.call(document.querySelectorAll(".opt.pick:not([data-prix])"), function (carte) {
        carte.setAttribute("data-prix", "");
        var tous = Array.prototype.map.call(carte.querySelectorAll('.shops a[rel~="sponsored"]'), frais).filter(Boolean);
        var info = carte.querySelector("small");
        if (!tous.length || !info) return;
        var p = document.createElement("small");
        p.className = "pick-prix";
        p.style.cssText = "display:block;margin-top:4px;font-weight:800;font-size:1rem;color:#6D28D9";
        p.textContent = texte(Math.min.apply(null, tous.map(function (e) { return e.prix; })));
        info.parentNode.insertBefore(p, info.nextSibling);
      });
      Array.prototype.forEach.call(document.querySelectorAll('a[rel~="sponsored"]:not([data-prix])'), function (a) {
        a.setAttribute("data-prix", "");
        var e = !a.closest(".lgp-b") && frais(a);
        if (!e) return;
        var s = document.createElement("small");
        s.style.cssText = "display:block;width:100%;font-size:12px;font-weight:600;line-height:1.3";
        s.textContent = texte(e.prix);
        a.style.flexWrap = "wrap";
        a.appendChild(s);
      });
    }
    poser();
    new MutationObserver(poser).observe(document.body, {childList: true, subtree: true});
  }).catch(function () {});
})();
