#!/usr/bin/env python3
"""Costa Norte · SEO extra: páginas de clases (surf, SUP) y guía de San Vicente en las MISMAS direcciones que tenía
su WordPress (heredan lo que ya posicionan), y datos estructurados de empresa en portada y apartamentos.
Precios reales: tabla TARIFAS_PRE / PRIVADA_CFG de costa-norte-reservas.html. Ejecutar: python3 paginas_seo.py"""
import json, os, re, html

AQUI = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.join(AQUI, '..', 'costanorte')
BASE = 'https://airmate.es/costanorte/'   # dominio.py lo cambia por el dominio
WA = 'https://wa.me/34609282963?text='
e = html.escape

NEGOCIO = {
    '@context': 'https://schema.org', '@type': ['SportsActivityLocation', 'LocalBusiness'], '@id': BASE + '#escuela',
    'name': 'Costa Norte Surf Center', 'alternateName': 'Escuela de Surf Costa Norte',
    'description': 'Escuela oficial de surf y SUP de San Vicente de la Barquera desde 2005, con Rip Curl desde 2006. Clases, surf camps y apartamentos a 50 m de la playa.',
    'url': BASE, 'logo': BASE + 'img/logo-negro.png', 'image': BASE + 'img/camps-hero.jpg',
    'telephone': '+34942712504', 'email': 'comunicacion@escueladesurfcostanorte.com', 'foundingDate': '2005', 'priceRange': '€€',
    'address': {'@type': 'PostalAddress', 'streetAddress': 'Av. Francisco Giner de los Ríos, 46', 'addressLocality': 'San Vicente de la Barquera',
                'addressRegion': 'Cantabria', 'postalCode': '39540', 'addressCountry': 'ES'},
    'areaServed': ['San Vicente de la Barquera', 'Cantabria'],
    'sameAs': ['https://www.instagram.com/costanorteescueladesurf/', 'https://www.youtube.com/channel/UCWpwUpDIlmbCWQ2x1b0gcdw', 'https://www.facebook.com/costanorte.escueladesurf'],
}
ALOJ = {
    '@context': 'https://schema.org', '@type': 'LodgingBusiness', 'name': 'Apartamentos Costa Norte', 'url': BASE + 'apartamentos/',
    'description': 'Veinte apartamentos a 50 metros de la playa de San Vicente de la Barquera, junto a la escuela de surf Costa Norte. Reserva directa, sin comisiones.',
    'image': BASE + 'img/camps-hero.jpg', 'telephone': '+34942712504', 'address': NEGOCIO['address'],
    'amenityFeature': [{'@type': 'LocationFeatureSpecification', 'name': n, 'value': True} for n in ['Wifi', 'Cocina', 'Lavadora', 'Guarda tablas']],
    'containedInPlace': {'@id': BASE + '#escuela'},
}

def oferta(nombre, precio, desc):
    return {'@type': 'Offer', 'name': nombre, 'price': str(precio), 'priceCurrency': 'EUR', 'description': desc, 'url': BASE + 'costa-norte-reservas.html'}

PAGINAS = [
    dict(ruta='clases-de-surf/', crumb='Clases de surf',
         title='Clases de surf en San Vicente de la Barquera desde 35 € | Costa Norte',
         desc='Clases de surf en San Vicente de la Barquera (Cantabria) desde 35 €, con tabla, traje Rip Curl y seguro. Iniciación, perfeccionamiento, particulares y bonos de 5 y 10 clases. Reserva online.',
         h1='Clases de surf en San Vicente de la Barquera',
         lead='Sesiones de 2 horas en la playa de Merón, de mañana o de tarde, en grupos reducidos. Tabla, traje Rip Curl y seguro incluidos. Desde 35 €.',
         img='camp-sanvi.jpg', alt='Alumnos de una clase de surf de Costa Norte en la playa de Merón',
         lista_t='Qué incluye cada clase',
         lista=['Sesión de 2 horas, de mañana o de tarde', 'Grupos reducidos por nivel', 'Tabla, traje Rip Curl y seguro', 'Monitores titulados ISA, TD1, TD2 e INEF', 'Teoría en la arena y al agua desde el primer día'],
         precio=[('Iniciación · 1 clase', '35 €'), ('Iniciación · bono de 5 clases', '140 € (28 € la clase)'), ('Iniciación · bono de 10 clases', '230 € (23 € la clase)'),
                 ('Perfeccionamiento · 1 clase', '50 €'), ('Perfeccionamiento · bono de 5 clases', '175 €'), ('Clase particular · 1 persona', '75 €'), ('Surfskate · 1 clase', '20 €')],
         nota='Precios por persona. En la reserva ves el total al momento según clases y personas.',
         cta=('Elegir días y reservar', '../costa-norte-reservas.html'),
         ofertas=[oferta('Clase de surf iniciación', 35, '1 clase de 2 horas con material'), oferta('Bono 5 clases de surf iniciación', 140, '5 clases de 2 horas con material'),
                  oferta('Bono 10 clases de surf iniciación', 230, '10 clases de 2 horas con material'), oferta('Clase de surf perfeccionamiento', 50, '1 clase de 2 horas'),
                  oferta('Clase particular de surf', 75, '1 clase particular, 1 persona')],
         secciones=[('Una clase para cada nivel', ['<b>Iniciación.</b> Tu primera ola, tengas la edad que tengas. Teoría en la arena y al agua desde el primer día.',
                                                   '<b>Perfeccionamiento.</b> Para quien ya coge olas y quiere dar el siguiente paso con un monitor al lado.',
                                                   '<b>Competición.</b> Entrenamiento para campeonatos, con vídeo-corrección de cada sesión.',
                                                   '<b>Particulares.</b> Solo para ti o tu grupo, al ritmo que necesites.']),
                    ('Dónde son las clases', ['En la playa de Merón, la playa de San Vicente de la Barquera, a 50 metros de la escuela. La escuela es la oficial de San Vicente, homologada por las federaciones cántabra, española y europea de surf.'])],
         faq=[('¿Cuánto cuesta una clase de surf?', 'Desde 35 € la clase de iniciación de 2 horas, con tabla, traje y seguro. Con el bono de 5 clases sale a 28 € y con el de 10, a 23 €.'),
              ('¿Desde qué edad?', 'La clase de iniciación es para cualquier edad. Si tienes dudas con un niño pequeño, escríbenos por WhatsApp.'),
              ('¿Qué tengo que llevar?', 'Bañador, toalla y crema solar. Nosotros ponemos la tabla, el traje Rip Curl y el seguro.'),
              ('¿Y si me alojo con vosotros?', 'Si reservas apartamento, las clases tienen un 10 % de descuento.')]),
    dict(ruta='clases-de-sup/', crumb='Clases de SUP',
         title='Clases de SUP (paddle surf) en San Vicente de la Barquera | Costa Norte',
         desc='Clases de SUP y paddle surf en San Vicente de la Barquera desde 35 €: en la ría con agua plana, en las olas de Merón o SUP Race. Desde 7 años, con material incluido.',
         h1='Clases de SUP en San Vicente de la Barquera',
         lead='Paddle surf en la ría, con agua plana para empezar y hacer rutas, en las olas de Merón o en SUP Race. Desde 7 años y con todo el material.',
         img='camps-hero.jpg', alt='Clase de SUP de Costa Norte en San Vicente de la Barquera',
         lista_t='Modalidades', lista=['SUP en la ría: agua plana para empezar y hacer rutas', 'SUP en las olas de Merón', 'SUP Race', 'Clase particular', 'Desde 7 años'],
         precio=[('SUP · 1 clase', '35 €'), ('SUP · bono de 5 clases', '140 € (28 € la clase)')],
         nota='Precios por persona, con tabla, remo, traje y seguro.',
         cta=('Elegir días y reservar', '../costa-norte-reservas.html'),
         ofertas=[oferta('Clase de SUP', 35, '1 clase con material'), oferta('Bono 5 clases de SUP', 140, '5 clases con material')],
         secciones=[('SUP School desde 2014', ['Costa Norte abrió su SUP School en 2014, en la ría y en las olas. Las clases salen de la escuela, a 50 metros del agua.'])],
         faq=[('¿Hace falta experiencia?', 'No. Para empezar vamos a la ría, con agua plana.'),
              ('¿Desde qué edad?', 'Desde 7 años.'),
              ('¿Cuánto cuesta?', '35 € la clase y 140 € el bono de 5 clases, con todo el material.')]),
    dict(ruta='san-vicente-de-la-barquera/', crumb='Surf en San Vicente de la Barquera',
         title='Surf en San Vicente de la Barquera: playas, escuela y webcam | Costa Norte',
         desc='Guía para hacer surf en San Vicente de la Barquera (Cantabria): la playa de Merón, la ría para SUP, Oyambre, la webcam en directo y dónde aprender y dormir a pie de playa.',
         h1='Surf en San Vicente de la Barquera',
         lead='Dónde meterse al agua, cómo ver el mar antes de venir y dónde aprender y dormir a pie de playa, contado por la escuela que enseña aquí desde 2005.',
         img='camp-sanvi.jpg', alt='Surfistas en la playa de Merón, San Vicente de la Barquera',
         lista_t='Lo esencial', lista=['Playa de Merón: olas para surf y SUP', 'La ría: agua plana para empezar en SUP', 'Oyambre: parque natural, a 50 m de los apartamentos', 'Webcam para ver el mar antes de venir', 'Escuela oficial y apartamentos a 50 m del mar'],
         precio=[('Clase de surf', 'desde 35 €'), ('Clase de SUP', 'desde 35 €'), ('Fin de semana con apartamento y 2 clases', 'ejemplo en mayo: 148 € por persona')],
         nota='Precios reales de Costa Norte. En la reserva ves el total al momento.',
         cta=('Ver clases y reservar', '../costa-norte-reservas.html'),
         ofertas=[],
         secciones=[('Merón, la playa de San Vicente', ['Merón es la playa de San Vicente de la Barquera y donde damos las clases de surf y de SUP en olas. La escuela y los apartamentos de Costa Norte están a 50 metros.']),
                    ('La ría, para empezar en SUP', ['La ría de San Vicente tiene agua plana: es el sitio para empezar en SUP y para hacer rutas tranquilas.']),
                    ('Oyambre', ['El parque natural de Oyambre está a 50 metros de los apartamentos.']),
                    ('Aprender y dormir aquí', ['Costa Norte es la escuela oficial de San Vicente desde 2005, con Rip Curl desde 2006. Tiene veinte apartamentos junto a la escuela y la playa, de 2 a 5 personas, con reserva directa y sin comisiones.', '<a href="../surf-camps/">Ver los surf camps</a> · <a href="../apartamentos/">Ver los apartamentos</a> · <a href="../clases-de-surf/">Clases de surf</a>'])],
         faq=[('¿Dónde se hace surf en San Vicente de la Barquera?', 'En la playa de Merón. Para SUP con agua plana, en la ría.'),
              ('¿Hay escuela de surf en San Vicente?', 'Sí. Costa Norte es la escuela oficial de San Vicente de la Barquera desde 2005.'),
              ('¿Dónde dormir cerca de la playa?', 'Los apartamentos de Costa Norte están a 50 metros del mar, junto a la escuela.')]),
]

def pagina(p):
    url = BASE + p['ruta']
    lds = [{'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in p['faq']]},
           {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Costa Norte', 'item': BASE}, {'@type': 'ListItem', 'position': 2, 'name': p['crumb'], 'item': url}]}]
    if p['ofertas']:
        lds.append({'@context': 'https://schema.org', '@type': 'Service', 'name': p['h1'], 'provider': {'@id': BASE + '#escuela'}, 'areaServed': 'San Vicente de la Barquera, Cantabria',
                    'offers': p['ofertas']})
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in lds)
    lis = ''.join(f'<li>{e(x)}</li>' for x in p['lista'])
    pr = ''.join(f'<div><span>{e(a)}</span><b>{e(b)}</b></div>' for a, b in p['precio'])
    sec = ''.join(f'<div class="lnd__sec"><h2>{e(t)}</h2>' + ''.join(f'<p>{x}</p>' for x in ps) + '</div>' for t, ps in p['secciones'])
    fq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in p['faq'])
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
<link rel="icon" href="../img/logo-negro.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../web.css?v=11">
<link rel="stylesheet" href="../landing.css?v=2">
<script>document.documentElement.classList.add('js')</script>
{ld}</head>
<body>
<header class="nav">
  <div class="container">
    <a class="nav__logo" href="../" aria-label="Costa Norte, inicio"><img src="../img/logo-blanco.png" alt="Costa Norte Surf Center" width="400" height="329"></a>
    <button class="nav__menu" type="button" aria-expanded="false" aria-controls="menu">Menú</button>
    <nav aria-label="Principal">
      <ul id="menu">
        <li><a href="../clases-de-surf/">Clases</a></li>
        <li><a href="../surf-camps/">Surf camps</a></li>
        <li><a href="../apartamentos/">Apartamentos</a></li>
        <li><a href="../#historia">Historia</a></li>
        <li><a href="../#visita">Contacto</a></li>
      </ul>
    </nav>
    <a class="btn btn--pri" href="../apartamentos/#buscar">Reservar</a>
  </div>
</header>
<main>
  <section class="sub" aria-labelledby="h-sub">
    <div class="sub__img"><img src="../img/{p["img"]}" alt="{e(p["alt"])}"></div>
    <div class="container sub__txt">
      <p class="migas"><a href="../">Costa Norte</a> / {e(p["crumb"])}</p>
      <h1 id="h-sub">{e(p["h1"])}</h1>
      <p>{e(p["lead"])}</p>
      <div class="acts"><a class="btn btn--pri" href="{e(p["cta"][1])}">{e(p["cta"][0])}</a><a class="btn btn--sec" href="{WA}Hola%2C%20quiero%20informaci%C3%B3n">WhatsApp 609 282 963</a></div>
    </div>
  </section>
  <section class="on-paper" aria-labelledby="h-inc">
    <div class="container lnd">
      <div><h2 id="h-inc">{e(p["lista_t"])}</h2><ul class="lnd__lista">{lis}</ul></div>
      <div><h2>Precios</h2><div class="semanas">{pr}</div><p class="lnd__nota">{e(p["nota"])}</p>
        <div class="acts"><a class="btn btn--pri" href="{e(p["cta"][1])}">{e(p["cta"][0])}</a></div></div>
    </div>
  </section>
  <section aria-label="Más información">
    <div class="container lnd__secs">{sec}</div>
  </section>
  <section class="on-paper" aria-labelledby="h-faq">
    <div class="container lnd__faq">
      <h2 id="h-faq">Preguntas frecuentes</h2>
      {fq}
      <h2 class="lnd__otros-t">También te puede interesar</h2>
      <ul class="lnd__otros"><li><a href="../clases-de-surf/">Clases de surf</a></li><li><a href="../clases-de-sup/">Clases de SUP</a></li><li><a href="../surf-camps/">Surf camps</a></li><li><a href="../surf-camps/fin-de-semana/">Fin de semana</a></li><li><a href="../apartamentos/">Apartamentos</a></li><li><a href="../san-vicente-de-la-barquera/">Surf en San Vicente</a></li></ul>
    </div>
  </section>
</main>
<footer class="pie">
  <div class="container">
    <img src="../img/logo-blanco.png" alt="" width="400" height="329">
    <p>Costa Norte Surf Center, Av. Francisco Giner de los Ríos 46, San Vicente de la Barquera. <a href="https://wa.me/34609282963">WhatsApp 609 282 963</a></p>
    <ul>
      <li><a href="https://www.escueladesurfcostanorte.com/aviso-legal/">Privacidad</a></li>
      <li><a href="https://www.escueladesurfcostanorte.com/cookies/">Cookies</a></li>
    </ul>
    <a class="firma" href="https://airmate.es" rel="noopener">Web hecha por <img src="../img/airmate.png" alt="" width="30" height="24"> Airmate</a>
  </div>
</footer>
<script src="../js/comun.js"></script>
</body>
</html>
'''

def inyecta(rel, datos):
    p = os.path.join(WEB, rel); t = open(p, encoding='utf8').read()
    bloque = '<!--ld-->' + ''.join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in datos) + '<!--/ld-->'
    t = re.sub(r'<!--ld-->.*?<!--/ld-->', '', t, flags=re.S)
    t = t.replace('</head>', bloque + '\n</head>', 1)
    open(p, 'w', encoding='utf8').write(t)

for p in PAGINAS:
    d = os.path.join(WEB, p['ruta']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(pagina(p)); print('ok', p['ruta'])
inyecta('index.html', [NEGOCIO])
inyecta('apartamentos/index.html', [ALOJ])
print('datos estructurados en portada y apartamentos')
