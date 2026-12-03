/* Costa Norte · menú móvil y aparición suave (compartido por todas las páginas) */
(function () {
  var nav = document.querySelector('.nav'), b = document.querySelector('.nav__menu');
  if (nav && b) {
    b.addEventListener('click', function () { var a = nav.classList.toggle('abierto'); b.setAttribute('aria-expanded', a); });
    nav.querySelectorAll('ul a').forEach(function (l) { l.addEventListener('click', function () { nav.classList.remove('abierto'); b.setAttribute('aria-expanded', 'false'); }); });
  }
  var els = [].slice.call(document.querySelectorAll('[data-reveal]'));
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { els.forEach(function (e) { e.classList.add('in'); }); return; }
  function ver() {
    var h = window.innerHeight || 800;
    els = els.filter(function (e) { if (e.getBoundingClientRect().top < h * 0.92) { e.classList.add('in'); return false; } return true; });
    if (!els.length) { removeEventListener('scroll', ver); removeEventListener('resize', ver); }
  }
  addEventListener('scroll', ver, { passive: true }); addEventListener('resize', ver); addEventListener('load', ver); ver();
})();
(function () {
  var ahorro = navigator.connection && navigator.connection.saveData;
  if (!ahorro && !matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  document.querySelectorAll('.sub__img video, .ahero__v').forEach(function (v) { v.removeAttribute('autoplay'); v.pause(); });
})();

/* selector de idioma */
(function () {
  var c = document.querySelector('.idiomas'); if (!c) return;
  var b = c.querySelector('.idiomas__btn');
  function pon(a) { c.classList.toggle('abierto', a); b.setAttribute('aria-expanded', a); }
  b.addEventListener('click', function (e) { e.stopPropagation(); pon(!c.classList.contains('abierto')); });
  document.addEventListener('click', function (e) { if (!c.contains(e.target)) pon(false); });
  addEventListener('keydown', function (e) { if (e.key === 'Escape') pon(false); });
  c.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { try { localStorage.setItem('cn-idioma', a.getAttribute('hreflang')); } catch (er) {} }); });
})();

/* asistente de dudas flotante */
(function () {
  var ACTIVO = false; // se activa cuando el servidor de IA tenga clave de pago (el gratuito se satura); para probarlo: ?chat=1
  if (!ACTIVO && !/[?&]chat=1/.test(location.search)) return;
  if (/\/checkin\//.test(location.pathname)) return;
  var yo = document.querySelector('script[src*="comun.js"]'); if (!yo) return;
  var s = document.createElement('script'); s.src = yo.src.replace(/comun\.js.*$/, 'chat.js?v=1'); s.defer = true; document.body.appendChild(s);
})();
/* 3-dic · barra fija en el móvil: siempre a mano reservar clase, apartamentos y WhatsApp */
(function () {
  if (document.querySelector('.barra-movil') || /checkin|reservas/.test(location.pathname)) return;
  var q = function (s) { var a = document.querySelector(s); return a ? a.getAttribute('href') : null; };
  var clases = q('a[href*="costa-norte-reservas"]'), aptos = q('a[href*="apartamentos/#buscar"]') || q('.nav a[href*="apartamentos"]');
  if (!clases && !aptos) return;
  var L = { es: ['Reservar clase', 'Apartamentos'], en: ['Book a lesson', 'Apartments'], fr: ['Réserver un cours', 'Appartements'], de: ['Kurs buchen', 'Apartments'], nl: ['Les boeken', 'Appartementen'], it: ['Prenota lezione', 'Appartamenti'], ar: ['احجز درسًا', 'الشقق'] };
  var t = L[(document.documentElement.lang || 'es').slice(0, 2)] || L.es;
  var b = document.createElement('nav'); b.className = 'barra-movil'; b.setAttribute('aria-label', 'Reservas');
  function a(href, txt, cls) { if (!href) return; var e = document.createElement('a'); e.href = href; e.textContent = txt; e.className = cls; b.appendChild(e); }
  a(clases, t[0], 'bm-pri'); a(aptos, t[1], 'bm-sec');
  var w = document.createElement('a'); w.href = 'https://wa.me/34609282963'; w.className = 'bm-wa'; w.setAttribute('aria-label', 'WhatsApp');
  w.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2c0 1.3.9 2.5 1.1 2.7.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>';
  b.appendChild(w); document.body.appendChild(b); document.body.classList.add('con-barra');
})();
/* 3-dic · las tarjetas de clases y surf camps se pueden pulsar (antes no abrían nada) */
(function () {
  var V = { es: 'Ver más', en: 'See more', fr: 'Voir plus', de: 'Mehr sehen', nl: 'Meer zien', it: 'Scopri di più', ar: 'المزيد' };
  var txt = V[(document.documentElement.lang || 'es').slice(0, 2)] || V.es;
  var h = function (s) { var a = document.querySelector(s); return a ? a.getAttribute('href') : null; };
  var camps = h('a[href="surf-camps/"]'), surf = h('a[href="clases-de-surf/"]'), sup = h('a[href="clases-de-sup/"]');
  function enlaza(sel, destinos) {
    document.querySelectorAll(sel).forEach(function (c, i) {
      var d = destinos[i]; if (!d || c.querySelector('.card-link')) return;
      var a = document.createElement('a'); a.className = 'card-link'; a.href = d; a.textContent = txt + ' →';
      c.appendChild(a); c.classList.add('card-pulsable');
    });
  }
  if (camps) enlaza('#camps .camp', [camps + '#camps', camps + '#camps', camps + '#camps', camps.replace(/\/$/, '/solo-chicas/')]);
  if (surf) enlaza('#clases .serv', [surf, surf, surf, sup || surf]);
})();
