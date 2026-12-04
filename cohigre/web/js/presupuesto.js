(function () {
  'use strict';
  var SB = 'https://vjofxmfwdybktpwiuanc.supabase.co';
  var KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InZqb2Z4bWZ3ZHlia3Rwd2l1YW5jIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzQ0NzU5NDYsImV4cCI6MjA5MDA1MTk0Nn0.ixU-33c0FEkO7F5xjWb3YHkvj_pQuR0gsJETrGA8ZTE';
  var WA = '34630101025';
  var $ = function (s) { return document.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };
  var DET = {
    'Depósito': [['uso', 'Uso', ['Agua potable', 'Riego', 'Reserva contra incendios', 'Otro líquido']], ['col', 'Colocación', ['Aéreo', 'Enterrado', 'No lo sé']], ['cap', 'Capacidad', ['Hasta 5 m³', '5 a 30 m³', '30 a 100 m³', 'Más de 100 m³', 'No lo sé']]],
    'Depuradora': [['ori', 'Para', ['Vivienda', 'Alojamiento turístico', 'Restaurante', 'Industria', 'Otro']], ['he', 'Personas o h-e', ['Hasta 10', '10 a 50', 'Más de 50', 'No lo sé']], ['sit', 'Situación', ['Obra nueva', 'Sustituir una fosa o depuradora', 'Ampliación']]],
    'Piscina': [['tip', 'Tipo', ['Poliéster prefabricada', 'Liner de PVC', 'Spa', 'Aún no lo sé']], ['tam', 'Tamaño', ['Pequeña (hasta 6 m)', 'Mediana (6 a 8 m)', 'Grande (más de 8 m)']], ['ext', 'Extras', ['Ninguno', 'Clorador salino', 'Bomba de calor', 'Varios']]],
    'Contra incendios': [['eq', 'Necesito', ['Depósito de reserva', 'Grupo de presión', 'Depósito y grupo', 'Material de instalación']], ['pro', '¿Hay proyecto?', ['Sí', 'En preparación', 'No']]],
    'Tanque de gran capacidad': [['uso', 'Uso', ['Riego', 'Agua potable', 'Contra incendios', 'Industrial']], ['cap', 'Capacidad', ['100 a 500 m³', '500 a 2.000 m³', 'Más de 2.000 m³']]],
    'Cisterna flexible': [['uso', 'Uso', ['Agua potable', 'Riego', 'Contra incendios', 'Otro']], ['cap', 'Capacidad', ['10 a 50 m³', '50 a 150 m³', '150 a 500 m³']]],
    'Depósito industrial': [['pro', 'Producto', ['Químico', 'Hidrocarburo', 'Abono líquido', 'Otro']], ['cap', 'Capacidad', ['Hasta 5 m³', '5 a 30 m³', 'Más de 30 m³']]],
    'Mantenimiento': [['eq', 'Equipo', ['Depuradora', 'Piscina o spa', 'Bombeo o aljibe', 'Contra incendios', 'Otro']], ['tip', 'Tipo', ['Revisión puntual', 'Contrato anual', 'Avería urgente']]]
  };
  var paso = 1, sel = {};
  var q = new URLSearchParams(location.search);

  function pinta() {
    $$('.paso').forEach(function (p) { p.classList.toggle('on', +p.dataset.p === paso); });
    $$('.pres__prog li').forEach(function (li, k) { li.classList.toggle('on', k < Math.min(paso, 4)); });
    $('#atras').style.visibility = paso > 1 && paso < 5 ? 'visible' : 'hidden';
    $('#navf').style.display = paso === 5 ? 'none' : 'flex';
    $('#sig').textContent = paso === 4 ? 'Enviar' : 'Siguiente';
    $('#err').textContent = '';
  }
  function detalles() {
    var d = DET[sel.tipo] || [];
    $('#t2').textContent = sel.tipo;
    var box = $('#det'); box.innerHTML = '';
    d.forEach(function (c) {
      var l = document.createElement('label'); l.className = 'campo'; l.textContent = c[1];
      var s = document.createElement('select'); s.id = 'd-' + c[0];
      c[2].forEach(function (o) { var op = document.createElement('option'); op.textContent = o; s.appendChild(op); });
      l.appendChild(s); box.appendChild(l);
    });
  }
  function elige(v) {
    sel.tipo = v; $$('.op').forEach(function (x) { x.classList.toggle('on', x.dataset.v === v); });
    detalles(); paso = 2; pinta();
  }
  $$('.op').forEach(function (b) { b.addEventListener('click', function () { elige(b.dataset.v); }); });
  $('#atras').addEventListener('click', function () { paso--; pinta(); });

  async function envia() {
    var det = {}; (DET[sel.tipo] || []).forEach(function (c) { det[c[1]] = $('#d-' + c[0]).value; });
    var lead = { ref: 'CT-' + Date.now().toString(36).slice(-5).toUpperCase(), fecha: new Date().toISOString(), tipo: sel.tipo, detalles: det,
      isla: $('#isla').value, zona: $('#zona').value.trim(), cuando: $('#cuando').value, nombre: $('#nom').value.trim(), telefono: $('#tel').value.trim(),
      email: $('#mail').value.trim(), empresa: $('#emp').value.trim(), mensaje: $('#dmsg').value.trim(), estado: 'Nuevo', origen: 'Web' };
    try { var L = JSON.parse(localStorage.getItem('cohigre_leads') || '[]'); L.unshift(lead); localStorage.setItem('cohigre_leads', JSON.stringify(L)); } catch (e) {}
    var resumen = Object.keys(det).map(function (k) { return k + ': ' + det[k]; }).join(' · ');
    var ok = true;
    try {
      var r = await fetch(SB + '/rest/v1/web_requests', { method: 'POST',
        headers: { 'Content-Type': 'application/json', apikey: KEY, Authorization: 'Bearer ' + KEY, Prefer: 'return=minimal' },
        body: JSON.stringify({ business_name: 'Cohigre Tanks Canarias', business_type: 'cohigre-presupuesto', phone: lead.telefono, email: lead.email || null, status: 'new',
          notes: '[PRESUPUESTO WEB]\nRef: ' + lead.ref + '\nNombre: ' + lead.nombre + (lead.empresa ? ' (' + lead.empresa + ')' : '') + '\nQué: ' + lead.tipo + '\n' + resumen +
                 '\nDónde: ' + lead.isla + (lead.zona ? ' · ' + lead.zona : '') + '\nCuándo: ' + lead.cuando + (lead.mensaje ? '\nNotas: ' + lead.mensaje : '') }) });
      if (!r.ok) throw new Error('HTTP ' + r.status);
    } catch (e) { ok = false; }
    $('#ref').textContent = lead.ref;
    var txt = 'Hola, soy ' + lead.nombre + '. Acabo de pedir presupuesto en la web (' + lead.ref + '): ' + lead.tipo + '. ' + resumen + '. ' + lead.isla + (lead.zona ? ', ' + lead.zona : '') + '.' + (lead.mensaje ? ' ' + lead.mensaje : '');
    $('#wa').href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(txt);
    if (!ok) { var p = document.querySelector('.paso--fin p'); p.textContent = 'No hemos podido enviarlo por la web. Mándanoslo por WhatsApp con el botón de abajo y te contestamos enseguida.'; }
    paso = 5; pinta();
  }
  $('#sig').addEventListener('click', function () {
    if (paso === 1 && !sel.tipo) { $('#err').textContent = 'Elige qué necesitas'; return; }
    if (paso === 4) {
      if (!$('#nom').value.trim() || $('#tel').value.replace(/\D/g, '').length < 9) { $('#err').textContent = 'Pon tu nombre y un teléfono de 9 cifras'; return; }
      if (!$('#okp').checked) { $('#err').textContent = 'Marca la casilla para que podamos contactarte'; return; }
      var b = $('#sig'); b.disabled = true; b.textContent = 'Enviando…';
      envia().finally(function () { b.disabled = false; });
      return;
    }
    paso++; pinta();
  });
  // viene de una página de producto o de una calculadora
  var t = q.get('tipo'); if (t && DET[t]) elige(t);
  if (q.get('calc')) $('#dmsg').value = 'Cálculo de la web: ' + q.get('calc');
  pinta();
})();
