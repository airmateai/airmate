/* Costa Norte · historia en tira horizontal: los años arriba, las tarjetas se deslizan (sin JS queda como lista deslizable igualmente) */
(function () {
  var sec = document.querySelector('.hist'); if (!sec) return;
  var tira = sec.querySelector('.hist__caps'), caps = [].slice.call(sec.querySelectorAll('.hist__cap'));
  var botones = [].slice.call(sec.querySelectorAll('[data-ir]')), actual = -1, fijo = null;
  sec.classList.add('hist--tira');
  var flechas = document.createElement('div'); flechas.className = 'hist__flechas';
  flechas.innerHTML = '<button type="button" data-d="-1" aria-label="Anterior">←</button><button type="button" data-d="1" aria-label="Siguiente">→</button>';
  sec.querySelector('.hist__grid').appendChild(flechas);
  var suave = matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';
  function ir(i) { i = Math.max(0, Math.min(caps.length - 1, i)); fijo = i; pon(i); tira.scrollTo({ left: caps[i].offsetLeft - tira.offsetLeft, behavior: suave }); }
  function pon(i) {
    if (i === actual) return; actual = i;
    botones.forEach(function (b, k) { if (k === i) b.setAttribute('aria-current', 'step'); else b.removeAttribute('aria-current'); });
  }
  function mira() {
    if (fijo !== null) { pon(fijo); return; }
    var x = tira.scrollLeft, mejor = 0, d = 1e9;
    caps.forEach(function (c, k) { var e = Math.abs(c.offsetLeft - tira.offsetLeft - x); if (e < d) { d = e; mejor = k; } });
    pon(mejor);
  }
  botones.forEach(function (b, k) { b.addEventListener('click', function () { ir(k); }); });
  ['wheel', 'touchstart', 'pointerdown'].forEach(function (ev) { tira.addEventListener(ev, function () { fijo = null; }, { passive: true }); });
  flechas.addEventListener('click', function (e) { var d = +e.target.getAttribute('data-d'); if (d) ir(Math.max(actual, 0) + d); });
  tira.addEventListener('scroll', function () { requestAnimationFrame(mira); }, { passive: true });
  mira();
})();
