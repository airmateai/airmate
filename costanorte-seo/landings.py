#!/usr/bin/env python3
"""Costa Norte · páginas de surf camp para SEO (una por búsqueda), en costanorte/surf-camps/<slug>/index.html.
Solo datos reales de Costa Norte (web, packs y descuentos del panel, dosier Costa Verde). Ejecutar: python3 landings.py"""
import json, os, html

AQUI = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.join(AQUI, '..', 'costanorte')
BASE = 'https://airmate.es/costanorte/'   # cambiar al pasar al dominio propio
WA = 'https://wa.me/34609282963?text='

COMUN_POR_QUE = [
    ('Duermes a 50 metros del mar', 'Apartamento propio junto a la escuela y la playa de Merón, no una habitación compartida. Veinte apartamentos de 2 a 5 personas, con cocina, wifi, lavadora y guarda tablas.'),
    ('Escuela oficial desde 2005', 'Homologada por las federaciones cántabra, española y europea de surf. Monitores titulados ISA, TD1, TD2 e INEF.'),
    ('Con Rip Curl desde 2006', 'Trajes Rip Curl en las clases y tienda embajadora de Rip Curl en Cantabria.'),
    ('Precio claro y reserva al momento', 'Eliges fechas, apartamento y clases, y ves el precio final con el descuento de surf camp ya aplicado. Sin esperar a que te contesten.'),
]

PAGINAS = [
    dict(slug='adultos', crumb='Surf camp para adultos',
         title='Surf Camp para adultos en Cantabria · San Vicente de la Barquera | Costa Norte',
         desc='Surf camp para adultos en San Vicente de la Barquera: apartamento a 50 m del mar, clases de surf de 2 o 4 horas, tabla y traje Rip Curl. Precio al momento y reserva online.',
         h1='Surf camp para adultos en Cantabria',
         lead='Una semana, un puente o los días que quieras: tu apartamento a pie de playa y clases cada día en Merón, con la escuela oficial de San Vicente.',
         img='camp-sanvi.jpg', alt='Alumnos adultos del surf camp de Costa Norte en la playa',
         incluye=['Apartamento a pie de playa para ti o tu grupo', 'Clases cada día de 2 o 4 horas, en grupos reducidos', 'Tabla, traje Rip Curl y seguro', 'Charlas, longskate, cine surfero y vídeo-corrección', 'Fiesta de despedida y diploma'],
         precio=[('Clases', '10 % de descuento en todas las clases si te alojas con nosotros'), ('Alojamiento', '5 % menos con 3 noches y 10 % menos desde 4 noches'), ('Packs de 2 días', 'Surf Camp 190 €, Extreme 240 € y Rip Curl 260 € por persona')],
         cta=('Monta tu surf camp', '../../apartamentos/?surfcamp=1#buscar'),
         faq=[('¿Necesito saber surfear?', 'No. Hay grupos de iniciación, de perfeccionamiento y de competición. Te ponemos en el grupo de tu nivel.'),
              ('¿Cuánto cuesta el surf camp?', 'Depende de las fechas, del apartamento y de las clases que elijas. En la reserva ves el precio final al momento, con el descuento de surf camp ya aplicado.'),
              ('¿Dónde son las clases?', 'En la playa de Merón, en San Vicente de la Barquera, y en la ría para SUP. La escuela y los apartamentos están a 50 metros del mar.'),
              ('¿Puedo venir con amigos o en pareja?', 'Sí. Los apartamentos son de 2 a 5 personas, así que podéis estar juntos en el vuestro.')]),
    dict(slug='fin-de-semana', crumb='Surf camp de fin de semana',
         title='Surf Camp de fin de semana en Cantabria | Costa Norte San Vicente',
         desc='Fin de semana de surf en San Vicente de la Barquera con apartamento propio a pie de playa y clases con material. Ejemplo en mayo: 148 € por persona con 2 noches y 2 clases.',
         h1='Surf camp de fin de semana',
         lead='Dos días de surf con todo el material y tu propio apartamento frente al mar. Llegas el viernes y el lunes vuelves con otra cara.',
         img='camp-extreme.jpg', alt='Alumnos del pack Extreme de fin de semana en el agua',
         incluye=['Dos días de clases con tabla, traje Rip Curl y seguro', 'Apartamento propio a pie de playa, no habitación compartida', '10 % de descuento en las clases por alojarte con nosotros'],
         precio=[('Ejemplo real: 14 a 16 de mayo de 2027, 2 personas', '296 € en total (148 € por persona): apartamento propio 2 noches y 2 clases de surf en grupo, con el 10 % de descuento en clases'), ('Surf Camp', '190 € por persona: dos días, una clase de 2 horas cada día'), ('Extreme', '240 € por persona: dos días, 4 horas de agua cada día'), ('Rip Curl', '260 € por persona: 4 horas al día, surfskate y vídeo-corrección')],
         cta=('Elegir fechas y apartamento', '../../apartamentos/?surfcamp=1&clases=2#buscar'),
         faq=[('¿Qué incluye el fin de semana?', 'Las clases de los dos días con todo el material y el seguro. El apartamento lo eliges tú y se suma con el descuento de surf camp.'),
              ('¿Cuántas noches?', 'Las que quieras. Lo normal es viernes y sábado, pero en la reserva puedes elegir otras fechas.'),
              ('¿Y si el mar no acompaña?', 'Los monitores eligen cada día el sitio y la hora con mejores condiciones entre Merón y la ría.')]),
    dict(slug='ninos', crumb='Surf camp para niños',
         title='Surf Camp para niños en Cantabria · campamento de verano | Costa Norte',
         desc='Campamento de surf de verano para chavales en Cantabria con Costa Verde Surf Experience: pensión completa, 15 horas de surf con Costa Norte y monitores 24 h. 780 € la semana.',
         h1='Surf camp para niños en Cantabria',
         lead='Una semana de verano en una casa rural frente a la playa de Merón. El surf lo damos nosotros, con monitores titulados de la escuela oficial de San Vicente.',
         img='cv/grupo.jpg', alt='Chavales del campamento de surf en círculo con sus tablas en la arena',
         incluye=['Pensión completa, con menús para cualquier dieta', '15 horas de surf con monitores titulados de Costa Norte', 'Material, sudadera y camisetas del campamento', 'Monitores las 24 horas, actividades, fiestas y visita a Comillas', 'Seguro de responsabilidad civil y de accidentes', 'Fotos y vídeos para las familias'],
         precio=[('28 de junio al 5 de julio', '780 €'), ('5 al 11 de julio', '780 €'), ('Reserva', 'Precio especial reservando con Costa Norte (normal, 880 €). La plaza se reserva con 200 €.')],
         cta=('Inscribirse', '../#inscripcion'),
         faq=[('¿Tiene que saber surfear?', 'No. Hay chavales que no se han subido nunca a una tabla y otros que ya surfean. Se hacen grupos por nivel.'),
              ('¿Quién da las clases de surf?', 'Los monitores titulados de Costa Norte, la escuela oficial de San Vicente de la Barquera.'),
              ('¿Cómo se reserva la plaza?', 'Rellenas la inscripción en dos minutos, te llamamos en menos de 24 horas y la plaza queda reservada con 200 €.'),
              ('¿Hay dosier con toda la información?', 'Sí, puedes descargarlo desde la página de surf camps.')]),
    dict(slug='semana-santa', crumb='Surf camp en Semana Santa',
         title='Surf Camp en Semana Santa en Cantabria | Costa Norte San Vicente',
         desc='Semana Santa de surf en San Vicente de la Barquera: apartamento a pie de playa, clases de surf o SUP con material y descuento de surf camp. Reserva online.',
         h1='Surf camp en Semana Santa',
         lead='Aprovecha los días de fiesta para surfear en Merón: tu apartamento a 50 metros del mar y clases cada día con la escuela oficial de San Vicente.',
         img='camps-hero.jpg', alt='Surf camp de Costa Norte en la playa de Merón',
         incluye=['Apartamento a pie de playa para la familia o el grupo', 'Clases de surf o SUP cada día, con material y seguro', 'Grupos por nivel, también para quien empieza'],
         precio=[('Clases', '10 % de descuento en todas las clases si te alojas con nosotros'), ('Alojamiento', '5 % menos con 3 noches y 10 % menos desde 4 noches')],
         cta=('Ver Semana Santa 2027', '../../apartamentos/?surfcamp=1&entrada=2027-03-25&salida=2027-03-28#buscar'),
         faq=[('¿Qué días son?', 'Los que elijas. El botón te lleva al jueves 25 de marzo de 2027, pero en la reserva puedes cambiar las fechas.'),
              ('¿Hay plazas?', 'La reserva te enseña los apartamentos libres en esas fechas al momento.'),
              ('¿Vale para familias?', 'Sí. Hay apartamentos de hasta 5 personas y clases desde 7 años en SUP.')]),
    dict(slug='solo-chicas', crumb='Surf camp solo chicas',
         title='Surf Camp solo chicas en Cantabria | Costa Norte San Vicente',
         desc='Surf camp solo para chicas en San Vicente de la Barquera: clases de surf con material, apartamento a pie de playa y buen ambiente. Pide fechas por WhatsApp.',
         h1='Surf camp solo chicas',
         lead='Un camp pensado para chicas: agua cada día, apartamento compartido con tus amigas frente al mar y la escuela oficial de San Vicente.',
         img='camp-chicas.jpg', alt='Tres alumnas del surf camp solo chicas en el agua',
         incluye=['Clases cada día con tabla, traje Rip Curl y seguro', 'Apartamento a pie de playa', 'Charlas, longskate, cine surfero y vídeo-corrección'],
         precio=[('Clases', '10 % de descuento en todas las clases si te alojas con nosotros'), ('Fechas', 'Pídenos las fechas del próximo camp por WhatsApp')],
         cta=('Pedir fechas', WA + 'Hola%2C%20quiero%20fechas%20del%20surf%20camp%20solo%20chicas'),
         faq=[('¿Hace falta experiencia?', 'No. Se hacen grupos por nivel.'), ('¿Puedo ir sola?', 'Sí. Es una buena forma de conocer gente que surfea.')]),
]

e = html.escape

def pagina(p):
    url = f'{BASE}surf-camps/{p["slug"]}/'
    faq_ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in p['faq']]}
    bc_ld = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Costa Norte', 'item': BASE},
        {'@type': 'ListItem', 'position': 2, 'name': 'Surf camps', 'item': BASE + 'surf-camps/'},
        {'@type': 'ListItem', 'position': 3, 'name': p['crumb'], 'item': url}]}
    otros = ''.join(f'<li><a href="../{q["slug"]}/">{e(q["crumb"])}</a></li>' for q in PAGINAS if q is not p)
    inc = ''.join(f'<li>{e(x)}</li>' for x in p['incluye'])
    pq = ''.join(f'<div><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in COMUN_POR_QUE)
    pr = ''.join(f'<div><span>{e(a)}</span><b>{e(b)}</b></div>' for a, b in p['precio'])
    fq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in p['faq'])
    ext = p['cta'][1].startswith('http')
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["desc"])}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(p["title"])}">
<meta property="og:description" content="{e(p["desc"])}">
<meta property="og:image" content="{BASE}img/{p["img"]}">
<link rel="icon" href="../../img/logo-negro.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../web.css?v=11">
<link rel="stylesheet" href="../../landing.css?v=1">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(bc_ld, ensure_ascii=False)}</script>
</head>
<body>
<header class="nav">
  <div class="container">
    <a class="nav__logo" href="../../" aria-label="Costa Norte, inicio"><img src="../../img/logo-blanco.png" alt="Costa Norte Surf Center" width="400" height="329"></a>
    <button class="nav__menu" type="button" aria-expanded="false" aria-controls="menu">Menú</button>
    <nav aria-label="Principal">
      <ul id="menu">
        <li><a href="../../#clases">Clases</a></li>
        <li><a href="../" aria-current="page">Surf camps</a></li>
        <li><a href="../../apartamentos/">Apartamentos</a></li>
        <li><a href="../../#historia">Historia</a></li>
        <li><a href="../../#visita">Contacto</a></li>
      </ul>
    </nav>
    <a class="btn btn--pri" href="../../apartamentos/#buscar">Reservar</a>
  </div>
</header>
<main>
  <section class="sub" aria-labelledby="h-sub">
    <div class="sub__img"><img src="../../img/{p["img"]}" alt="{e(p["alt"])}"></div>
    <div class="container sub__txt">
      <p class="migas"><a href="../">Surf camps</a> / {e(p["crumb"])}</p>
      <h1 id="h-sub">{e(p["h1"])}</h1>
      <p>{e(p["lead"])}</p>
      <div class="acts"><a class="btn btn--pri" href="{e(p["cta"][1])}"{' rel="noopener"' if ext else ''}>{e(p["cta"][0])}</a><a class="btn btn--sec" href="{WA}Hola%2C%20quiero%20informaci%C3%B3n%20del%20{e(p["crumb"].replace(" ", "%20"))}">WhatsApp 609 282 963</a></div>
    </div>
  </section>
  <section class="on-paper" aria-labelledby="h-inc">
    <div class="container lnd">
      <div><h2 id="h-inc">Qué incluye</h2><ul class="lnd__lista">{inc}</ul></div>
      <div><h2>Precio</h2><div class="semanas">{pr}</div>
        <div class="acts"><a class="btn btn--pri" href="{e(p["cta"][1])}">{e(p["cta"][0])}</a></div></div>
    </div>
  </section>
  <section aria-labelledby="h-pq">
    <div class="container">
      <div class="head"><h2 id="h-pq">Por qué hacerlo con Costa Norte</h2></div>
      <div class="lnd__pq">{pq}</div>
    </div>
  </section>
  <section class="on-paper" aria-labelledby="h-faq">
    <div class="container lnd__faq">
      <h2 id="h-faq">Preguntas frecuentes</h2>
      {fq}
      <h2 class="lnd__otros-t">Otros surf camps</h2>
      <ul class="lnd__otros">{otros}<li><a href="../">Todos los surf camps</a></li></ul>
    </div>
  </section>
</main>
<footer class="pie">
  <div class="container">
    <img src="../../img/logo-blanco.png" alt="" width="400" height="329">
    <p>Costa Norte Surf Center, Av. Francisco Giner de los Ríos 46, San Vicente de la Barquera. <a href="https://wa.me/34609282963">WhatsApp 609 282 963</a></p>
    <ul>
      <li><a href="https://www.escueladesurfcostanorte.com/aviso-legal/">Privacidad</a></li>
      <li><a href="https://www.escueladesurfcostanorte.com/cookies/">Cookies</a></li>
    </ul>
    <a class="firma" href="https://airmate.es" rel="noopener">Web hecha por <img src="../../img/airmate.png" alt="" width="30" height="24"> Airmate</a>
  </div>
</footer>
<script src="../../js/comun.js"></script>
</body>
</html>
'''

for p in PAGINAS:
    d = os.path.join(WEB, 'surf-camps', p['slug']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(pagina(p))
    print('ok', p['slug'])
