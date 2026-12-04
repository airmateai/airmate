(function () {
  'use strict';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var num = function (v) { var n = parseFloat(String(v).replace(',', '.')); return isFinite(n) && n > 0 ? n : 0; };
  var f0 = function (n) { return Math.round(n).toLocaleString('es-ES'); };
  var f1 = function (n) { return n.toLocaleString('es-ES', { maximumFractionDigits: 1 }); };
  var base = document.querySelector('link[rel=stylesheet][href*="css/web.css"]').getAttribute('href').split('css/web.css')[0];
  var presu = function (tipo, txt) { return base + 'presupuesto/?tipo=' + encodeURIComponent(tipo) + '&calc=' + encodeURIComponent(txt); };

  // menú móvil
  var bm = $('.top__menu'), nav = $('.top__nav');
  if (bm) bm.addEventListener('click', function () { var a = nav.classList.toggle('abierto'); bm.setAttribute('aria-expanded', a); bm.textContent = a ? 'Cerrar' : 'Menú'; });

  // visor de fotos
  $$('.galeria img').forEach(function (img) {
    img.addEventListener('click', function () {
      var v = document.createElement('div'); v.className = 'visor'; v.setAttribute('role', 'dialog');
      var i = document.createElement('img'); i.src = img.src; i.alt = img.alt; v.appendChild(i);
      v.addEventListener('click', function () { v.remove(); });
      document.addEventListener('keydown', function k(ev) { if (ev.key === 'Escape') { v.remove(); document.removeEventListener('keydown', k); } });
      document.body.appendChild(v);
    });
  });

  // mini calculadora de la portada
  var mini = $('[data-mini]');
  if (mini) {
    var mc = function () {
      var p = num($('[data-m=p]', mini).value), l = num($('[data-m=l]', mini).value), d = num($('[data-m=d]', mini).value);
      var lt = p * l * d;
      $('[data-m=r]', mini).textContent = f1(lt / 1000) + ' m³';
      $('.minicalc__r', mini).lastChild.textContent = ' (' + f0(lt) + ' litros)';
    };
    mini.addEventListener('input', mc); mc();
  }

  // calculadoras
  var R = {
    agua: function (v) {
      var lt = num(v.p) * num(v.l) * num(v.d) + num(v.x) * num(v.d), m3 = lt / 1000;
      var con = m3 <= 30 ? 'Un depósito de PRFV de una pieza, vertical u horizontal, aéreo o enterrado.' :
                m3 <= 500 ? 'Depósito de PRFV de gran tamaño, varios depósitos o una cisterna flexible.' :
                'Tanque de gran capacidad montado en obra (W-Tanks o chapa ondulada).';
      return { n: f1(m3) + ' m³', t: f0(lt) + ' litros de reserva. ' + con, tipo: m3 > 500 ? 'Tanque de gran capacidad' : 'Depósito', res: 'Depósito de unos ' + f1(m3) + ' m³ (' + v.p + ' personas, ' + v.d + ' días)' };
    },
    flexible: function (v) {
      var m = num(v.v), mod = (window.FLEX || []).filter(function (r) { return r[1] >= m; })[0];
      $$('.tabla tr.marcada').forEach(function (t) { t.classList.remove('marcada'); });
      if (!mod) return { n: 'A medida', t: 'Más de 500 m³: te proponemos varias cisternas o un tanque de gran capacidad.', tipo: 'Cisterna flexible', res: 'Cisterna de ' + m + ' m³' };
      return { n: mod[0] + ' · ' + mod[1] + ' m³', t: 'Ocupa ' + mod[2] + ' × ' + mod[3] + ' m, alcanza ' + mod[4] + ' m de altura llena y pesa ' + f0(mod[5]) + ' kg vacía. Deja algo de margen alrededor para el montaje.', tipo: 'Cisterna flexible', res: 'Cisterna flexible ' + mod[0] + ' (' + mod[1] + ' m³)' };
    },
    depuradora: function (v) {
      var he = Math.ceil(num(v.r) + num(v.v) / 3), q = he * num(v.l) / 1000;
      var con = he <= 50 ? 'Entra en las depuradoras compactas certificadas UNE-EN 12566-3 (hasta 50 h-e).' : 'Hace falta un equipo a medida: oxidación total, SBR o MBR según el vertido.';
      return { n: he + ' h-e', t: 'Caudal aproximado de ' + f1(q) + ' m³ al día. ' + con, tipo: 'Depuradora', res: 'Depuradora de unos ' + he + ' h-e (' + f1(q) + ' m³/día)' };
    },
    piscina: function (v) {
      var vol = num(v.la) * num(v.an) * (num(v.p1) + num(v.p2)) / 2 * parseFloat(v.f || 1);
      var sal1 = vol * 4, sal2 = vol * 5, h = num(v.q) ? vol / num(v.q) : 0;
      return { n: f1(vol) + ' m³', t: f0(vol * 1000) + ' litros de agua. Sal para clorador salino: entre ' + f0(sal1) + ' y ' + f0(sal2) + ' kg. Con una bomba de ' + f1(num(v.q)) + ' m³/h, el agua pasa entera por el filtro en ' + f1(h) + ' horas.', tipo: 'Piscina', res: 'Piscina de ' + v.la + ' × ' + v.an + ' m (' + f1(vol) + ' m³)' };
    },
    pci: function (v) {
      var m3 = num(v.q) * num(v.t) / 1000;
      return { n: f1(m3) + ' m³', t: 'Reserva útil de agua para ' + f0(num(v.q)) + ' l/min durante ' + f0(num(v.t)) + ' minutos. El depósito se elige con algo de volumen extra por encima de la reserva útil.', tipo: 'Contra incendios', res: 'Reserva PCI de ' + f1(m3) + ' m³ (' + v.q + ' l/min × ' + v.t + ' min)' };
    }
  };
  $$('[data-calc]').forEach(function (form) {
    var out = $('output', form), k = form.getAttribute('data-calc');
    var go = function () {
      var v = {}; $$('input,select', form).forEach(function (i) { v[i.name] = i.value; });
      var r = R[k](v);
      out.innerHTML = '<b class="n"></b><p></p><a class="btn" href="#">Pedir presupuesto con este cálculo</a>';
      out.querySelector('.n').textContent = r.n; out.querySelector('p').textContent = r.t;
      out.querySelector('a').href = presu(r.tipo, r.res);
      if (k === 'flexible') { var m = r.n.split(' ')[0]; $$('.tabla td:first-child').forEach(function (td) { if (td.textContent === m) td.parentNode.classList.add('marcada'); }); }
    };
    form.addEventListener('input', go); form.addEventListener('submit', function (ev) { ev.preventDefault(); }); go();
  });
})();
// filtro de modelos de piscina + calculadora rellenada desde un modelo
(function () {
  var cs = document.querySelectorAll('.chip');
  cs.forEach(function (c) { c.addEventListener('click', function () {
    cs.forEach(function (x) { x.classList.toggle('on', x === c); });
    var f = c.getAttribute('data-f');
    document.querySelectorAll('.mod').forEach(function (m) { m.hidden = f !== 'todas' && m.getAttribute('data-t') !== f; });
    var box = document.querySelector('.mods'); if (box) box.scrollLeft = 0;
  }); });
  var q = new URLSearchParams(location.search), form = document.querySelector('[data-calc=piscina]');
  if (form && q.get('la')) {
    ['la', 'an', 'p1', 'p2'].forEach(function (k) { var i = form.querySelector('[name=' + k + ']'); if (i && q.get(k)) i.value = q.get(k); });
    form.dispatchEvent(new Event('input'));
  }
})();
