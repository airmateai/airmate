#!/usr/bin/env python3
"""Web de Cohigre Tanks Canarias: genera cohigre/web/ (estática, multipágina, SEO).
Datos sacados SOLO del dossier 2026 y de su web actual. Nada inventado.
DEMO=True → noindex (se publica en airmate.es/cohigre/web/). Para lanzar en su dominio: DEMO=False.
"""
import os, json, html, datetime

AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(AQUI, '..', 'web')
DOM = 'https://www.cohigretanks.es/'
DEMO = True
TEL = '630 10 10 25'; TELI = '+34630101025'; WA = '34630101025'
MAIL = 'josegregoriocomercial@gmail.com'
HOY = datetime.date.today().isoformat()
VER = datetime.datetime.now().strftime("%Y%m%d%H%M")
e = html.escape

NAV = [('depositos-agua-potable/', 'Depósitos'), ('depuradoras-aguas-residuales/', 'Depuradoras'),
       ('piscinas-prefabricadas/', 'Piscinas'), ('contra-incendios/', 'Contra incendios'),
       ('calculadoras/', 'Calculadoras'), ('obras/', 'Obras'), ('empresa/', 'Empresa')]

# ---------------------------------------------------------------- productos
PROD = [
 dict(slug='depositos-agua-potable', tipo='Depósito', img='t-verticales.jpg', menu='Depósitos de agua',
  title='Depósitos de agua potable en Canarias | PRFV certificados · Cohigre Tanks',
  desc='Depósitos de poliéster (PRFV) para agua potable, riego y reserva: aéreos y enterrados, verticales y horizontales. Registro sanitario y ensayos de migración. Todo Canarias.',
  h1='Depósitos de agua potable y almacenamiento',
  intro='Depósitos de poliéster reforzado con fibra de vidrio (PRFV) para agua de consumo humano, riego y reserva. Aéreos o para enterrar, verticales u horizontales, y a medida cuando la obra lo pide.',
  puntos=[('Fabricados por filament winding', 'Filamentos continuos de fibra de vidrio bobinados: más resistencia que el acero y el laminado manual, con mucho menos peso.'),
          ('Aptos para agua de consumo', 'Registros sanitarios y ensayos de migración que certifican el contacto con agua potable.'),
          ('Aéreos o enterrados', 'Para enterrar, con nervios reforzados que soportan el empuje del terreno.'),
          ('A medida', 'Rectangulares, de paso estrecho, repartidores de agua o cubas con rompeolas para transporte.')],
  lista=['Depósitos cilíndricos verticales y horizontales', 'Depósitos para enterrar con nervios reforzados', 'Rectangulares y especiales a medida',
         'Cubas cisterna ovaladas con rompeolas para transporte de agua', 'También en PVC, PP, PEAD, galvanizado y acero'],
  galeria=['t-verticales.jpg', 't-horizontal-nave.jpg', 't-verticales-patas.jpg', 't-enterrado.jpg', 't-transporte.jpg', 'd-azul.jpg'],
  calc='agua',
  faq=[('¿Qué material es mejor para un depósito de agua potable?', 'El PRFV (poliéster reforzado con fibra de vidrio) no se oxida, pesa poco y dura muchos años. Nuestros depósitos de PRFV tienen registro sanitario y ensayos de migración para agua de consumo humano.'),
       ('¿Se puede enterrar el depósito?', 'Sí. Para enterrar se fabrican con nervios reforzados que aguantan el empuje del terreno. Te asesoramos sobre la excavación y la instalación.'),
       ('¿Qué capacidad necesito?', 'Depende de cuántas personas lo usan, del consumo y de los días de reserva que quieras tener. Puedes hacer un cálculo orientativo con nuestra calculadora y te confirmamos la medida.')]),

 dict(slug='depuradoras-aguas-residuales', tipo='Depuradora', img='d-depuradora.jpg', menu='Depuradoras',
  title='Depuradoras de aguas residuales en Canarias | Domésticas e industriales · Cohigre Tanks',
  desc='Depuradoras compactas certificadas UNE-EN 12566-3, fosas sépticas, separadores de grasas e hidrocarburos y plantas MBR/SBR. Llave en mano en todo Canarias.',
  h1='Depuradoras de aguas residuales',
  intro='Equipos para tratar y reutilizar aguas residuales de viviendas, alojamientos, restaurantes e industria. Te asesoramos sobre el sistema adecuado y lo entregamos llave en mano.',
  puntos=[('Certificadas', 'Ensayos en AIMPLAS y CENTA según UNE-EN 12566-3:2006+A2:2014 para pequeñas instalaciones de hasta 50 habitantes equivalentes (Reglamento UE 305/2011).'),
          ('Domésticas', 'Oxidación total, fosas sépticas, tanques Imhoff y filtros biológicos compactos.'),
          ('Industriales', 'Tratamientos físico-químicos, DAF, filtros prensa, rejas, rototamices y tornillos.'),
          ('Reutilización', 'Plantas MBR (ultrafiltración) y SBR compactas, incluso portátiles.')],
  lista=['Depuradoras compactas de oxidación total', 'Fosas sépticas, tanques Imhoff y filtros biológicos', 'Separadores de grasas, arenas e hidrocarburos',
         'Plantas MBR y SBR compactas y portátiles', 'Biodiscos CBR, filtros percoladores y sistemas de depuración natural',
         'Pozos de bombeo, soplantes, difusores y dosificadores'],
  galeria=['d-depuradora.jpg', 'depuradora-compacta.jpg', 'depuradoras-compactas.jpg', 'separadores.jpg', 'planta-tratamiento.jpg', 'd-enterrada.jpg'],
  calc='depuradora',
  faq=[('¿Qué depuradora necesita una vivienda aislada?', 'Para viviendas y pequeños alojamientos se usan depuradoras compactas. Las nuestras están certificadas según la norma UNE-EN 12566-3 hasta 50 habitantes equivalentes.'),
       ('¿Qué es un separador de grasas?', 'Es un depósito que retiene grasas, arenas o hidrocarburos antes de que el agua llegue al saneamiento o a la depuradora. Lo suelen necesitar restaurantes, talleres y gasolineras.'),
       ('¿Hacéis la instalación?', 'Controlamos el equipo desde el diseño hasta el suministro y, si lo necesitas, la instalación y la puesta en marcha.')]),

 dict(slug='piscinas-prefabricadas', tipo='Piscina', img='hero.jpg', menu='Piscinas',
  title='Piscinas prefabricadas de poliéster en Canarias: 24 modelos | Cohigre Tanks',
  desc='Piscinas prefabricadas de poliéster, de liner de PVC y spas acrílicos instalados en Tenerife, La Palma y todo Canarias. Filtración, clorador salino y bomba de calor.',
  h1='Piscinas prefabricadas y spas',
  intro='Piscinas de poliéster que llegan terminadas y se colocan con grúa, para enterrar o en superficie. También piscinas de liner de PVC, de obra y spas, con todo el equipo de filtración.',
  puntos=[('Instalación rápida', 'El vaso llega fabricado y se coloca en un día con grúa. La obra se reduce a la excavación y los remates.'),
          ('Enterradas o en superficie', 'Hemos instalado piscinas a enterrar y aéreas en el norte de Tenerife y en La Palma.'),
          ('Equipo completo', 'Filtros, bombas, cloradores salinos, dosificadores de pH, contracorriente, mantas térmicas y enrolladores.'),
          ('Agua caliente', 'Bombas de calor y energía solar para alargar la temporada.')],
  lista=['Piscinas de poliéster prefabricadas', 'Piscinas de liner de PVC', 'Piscinas de obra y en contenedor', 'Spas acrílicos',
         'Filtración, cloradores salinos y dosificadores de pH', 'Bombas de calor, mantas térmicas y enrolladores'],
  galeria=['hero.jpg', 'p-grua.jpg', 'p-vistas.jpg', 'p-madera.jpg', 'p-redonda.jpg', 'p-noche.jpg'],
  calc='piscina',
  faq=[('¿Cuánto tarda en instalarse una piscina prefabricada?', 'El vaso de poliéster se coloca en un día con grúa. El plazo total depende de la excavación, el acceso y los remates de cada parcela.'),
       ('¿Hace falta grúa?', 'Normalmente sí, para colocar el vaso. Lo vemos en la visita según el acceso a la parcela.'),
       ('¿Puedo tener clorador salino?', 'Sí. Suministramos e instalamos cloradores salinos, dosificadores de pH y el resto del equipo de filtración.')]),

 dict(slug='contra-incendios', tipo='Contra incendios', img='d-incendios.jpg', menu='Contra incendios',
  title='Depósitos y grupos contra incendios UNE 23500 en Canarias · Cohigre Tanks',
  desc='Depósitos de reserva y grupos de presión contra incendios según UNE 23500, EN 12845 y CEPREVEN. Representantes de BOHISA-SAER y COTAINSA y distribuidores Victaulic.',
  h1='Depósitos y grupos de presión contra incendios',
  intro='Suministro de depósitos de reserva de agua y grupos de presión contra incendios según UNE 23500, EN 12845 y CEPREVEN, con todo el material de la instalación.',
  puntos=[('Grupos de presión', 'Configuraciones J+E, J+D, J+E+D, J+E+E y J+D+D. Representantes de BOHISA-SAER y COTAINSA.'),
          ('Depósitos de reserva', 'En poliéster, chapa galvanizada y baterías de las marcas Roth y Schutz.'),
          ('Material de instalación', 'Distribuidores de Victaulic: ranurado, rociadores, puestos de control y valvulería CE/UL/FM.'),
          ('Stock en Canarias', 'Tubo ranurado y pintado, tubería de acero sin soldadura, bridas, curvas y soportación.')],
  lista=['Grupos de presión PCI', 'Depósitos de reserva de agua PCI', 'Reducciones excéntricas para aspiración según UNE 23500',
         'Bocas de incendio de 25 y 45 mm, hidrantes y columna seca', 'Protección pasiva NULLIFIRE', 'Ventilación forzada y presurización de escaleras S&P'],
  galeria=['d-incendios.jpg', 'pci-instalacion.jpg', 't-verticales.jpg', 'd-industrial.jpg'],
  calc='pci',
  faq=[('¿Qué normas cumplen los grupos contra incendios?', 'Suministramos grupos y depósitos según UNE 23500, EN 12845 y las reglas CEPREVEN. El caudal y la reserva los define el proyecto de cada edificio.'),
       ('¿Qué capacidad debe tener el depósito contra incendios?', 'La reserva es el caudal que piden los equipos por el tiempo de autonomía exigido. Con esos dos datos del proyecto, nuestra calculadora te da los metros cúbicos.')]),

 dict(slug='tanques-gran-capacidad', tipo='Tanque de gran capacidad', img='w-tanks-montaje.jpg', menu='Grandes tanques',
  title='Tanques de gran capacidad en Canarias | W-Tanks y chapa ondulada · Cohigre Tanks',
  desc='Representantes en Canarias de W-Tanks: tanques atornillados de PRFV hasta 10.000 m³. Tanques de chapa ondulada galvanizada para riego hasta 2.700 m³ y tanques modulares metálicos.',
  h1='Tanques de gran capacidad',
  intro='Para volúmenes que no caben en un depósito de una pieza: tanques que se montan por sectores en obra, para riego, agua potable, contra incendios e industria.',
  puntos=[('W-Tanks atornillados', 'Representantes para Canarias. Paneles de PRFV montados por sectores: hasta 38 m de diámetro, 11 m de altura y 10.000 m³.'),
          ('Chapa ondulada para riego', 'Acero galvanizado Z600, de Ø 3,8 m y 12 m³ a Ø 32 m y 2.700 m³, con hasta 4 anillos de 1,14 a 4,56 m de altura.'),
          ('Modulares y ampliables', 'Se pueden ampliar, trasladar y añadir cubiertas y accesorios.'),
          ('Paneles metálicos e inoxidable', 'Tanques cilíndricos y rectangulares de hasta 31 m de diámetro y 12 m de altura. Representante en Canarias de Fast Tankers.')],
  lista=['Tanques atornillados BIG W-Tanks hasta 10.000 m³', 'Tanques de chapa ondulada galvanizada para riego, agricultura y ganadería',
         'Tanques de paneles metálicos y de acero inoxidable', 'Base de hormigón o lona sobre lecho de arena con zuncho perimetral', 'Cubiertas y accesorios'],
  galeria=['w-tanks-montaje.jpg', 'chapa-riego.jpg', 'chapa-cubierta.jpg', 'd-industrial.jpg'],
  calc='agua',
  faq=[('¿Hasta qué capacidad llegan los tanques W-Tanks?', 'Los tanques atornillados W-Tanks llegan a 10.000 m³, con diámetros de hasta 38 m y alturas de hasta 11 m.'),
       ('¿Los tanques de chapa se pueden ampliar?', 'Sí. Son modulares: se pueden ampliar con más anillos, trasladar y añadir cubierta.')]),

 dict(slug='cisternas-flexibles', tipo='Cisterna flexible', img='d-flexible.jpg', card='d-flexible.jpg', menu='Cisternas flexibles',
  title='Cisternas flexibles de 10 a 500 m³ en Canarias · Cohigre Tanks',
  desc='Cisternas flexibles de polietileno para agua potable, riego y contra incendios, de 10 a 500 m³. Medidas y pesos de cada modelo.',
  h1='Cisternas flexibles de 10 a 500 m³',
  intro='Depósitos flexibles de polietileno negro de 1.500 g/m² para agua potable, riego, contra incendios y otros líquidos. Se despliegan sobre un terreno plano y vacíos ocupan poco.',
  puntos=[('De 10 a 500 m³', '18 modelos de serie y otras medidas por encargo.'),
          ('Para varios usos', 'Agua potable, riego, reserva contra incendios, purines, criaderos y acuicultura.'),
          ('Ligeras', 'Una cisterna de 50 m³ pesa 168 kg vacía.'),
          ('Sin obra', 'Basta con preparar una superficie plana y limpia.')],
  lista=[], galeria=['cisterna-flexible.jpg', 'd-flexible.jpg'], calc='flexible', tabla=True,
  faq=[('¿Qué espacio ocupa una cisterna flexible?', 'Cada modelo tiene sus medidas: por ejemplo, la de 50 m³ ocupa 7,00 × 7,30 m y alcanza 1,40 m de altura llena. Las tienes todas en la tabla.'),
       ('¿Sirven para agua potable?', 'Sí, se usan para agua potable, riego y contra incendios, entre otros líquidos.')]),

 dict(slug='depositos-quimicos-industriales', tipo='Depósito industrial', img='t-horizontal-largo.jpg', menu='Químicos e industria',
  title='Depósitos para productos químicos APQ y uso industrial en Canarias · Cohigre Tanks',
  desc='Depósitos para productos químicos certificados APQ 006, en polietileno de alta densidad o PRFV con resinas viniléster. Hidrocarburos, abonos líquidos y cubas para vehículos.',
  h1='Depósitos para químicos e industria',
  intro='Depósitos para almacenar productos químicos, hidrocarburos y abonos líquidos, con el material y el certificado que pide cada producto.',
  puntos=[('Certificados APQ 006', 'Fabricados por rotomoldeo en polietileno lineal de alta densidad o por extrusión en caliente.'),
          ('PRFV con resinas especiales', 'Tratamiento con resinas epoxi viniléster para productos agresivos.'),
          ('Hidrocarburos y abonos', 'Depósitos para hidrocarburos y abonos líquidos, y cubas para vehículos.'),
          ('Normas europeas', 'UNE 976, UNE 13121-3, UNE 858 y UNE 1825, entre otras.')],
  lista=['Depósitos APQ 006 para productos químicos', 'Depósitos de PRFV con resinas viniléster', 'Depósitos para hidrocarburos y abonos líquidos',
         'Silos, decantadores y espesadores', 'Cubas para vehículos'],
  galeria=['quimicos-silos.jpg', 't-horizontal-largo.jpg', 'd-vertical.jpg', 't-rectangular.jpg'],
  calc=None,
  faq=[('¿Qué es un depósito APQ?', 'Es un depósito apto para el almacenamiento de productos químicos según el reglamento APQ. Fabricamos depósitos certificados APQ 006.')]),

 dict(slug='equipos-industriales-mantenimiento', tipo='Mantenimiento', img='p-tecnico.jpg', menu='Equipos y mantenimiento',
  title='Equipos industriales, bombeo y mantenimiento en Canarias · Cohigre Tanks',
  desc='Electrobombas, grupos de presión, soplantes, ósmosis y descalcificadores, energía solar, perfilería de PRFV y reparaciones en poliéster. Mantenimiento de depuradoras y piscinas.',
  h1='Equipos industriales y mantenimiento',
  intro='Todo lo que rodea a un depósito, una depuradora o una piscina: bombas, tratamiento de agua, estructuras de PRFV, reparaciones y mantenimiento.',
  puntos=[('Bombeo y presión', 'Electrobombas, grupos de presión de agua potable, estaciones de bombeo y aljibes.'),
          ('Tratamiento de agua', 'Ósmosis, descalcificadores, ozono, ultravioleta, cloración y filtración.'),
          ('PRFV a medida', 'Perfilería por pultrusión: trámex, pasarelas, escaleras, cubiertas y cerramientos.'),
          ('Reparaciones', 'Reparación, conexionado y pintado en poliéster.')],
  lista=['Electrobombas, soplantes, difusores y agitadores', 'Ósmosis y descalcificadores', 'Energía solar y bombas de calor',
         'Rejillas trámex, pasarelas y escaleras de PRFV', 'Arquetas, pozos de registro e imbornales de polietileno', 'Mantenimiento de depuradoras, bombeos y piscinas'],
  galeria=['p-tecnico.jpg', 'd-osmosis.jpg', 'equipo-filtracion.jpg', 'd-columna.jpg', 'd-rectangular.jpg'],
  calc=None,
  faq=[('¿Hacéis contratos de mantenimiento?', 'Sí, para depuradoras, bombeos, equipos contra incendios y piscinas. Pídenos presupuesto con el equipo que tienes.')]),
]

FLEX = [('FC010',10,'3,70','4,30','0,95',54),('FC015',15,'3,70','6,20','0,95',80),('FC020',20,'4,20','6,75','1,05',96),('FC025',25,'4,60','6,75','1,15',104),
        ('FC030',30,'5,10','6,75','1,25',118),('FC035',35,'5,50','6,75','1,35',131),('FC040',40,'6,20','6,75','1,40',141),('FC045',45,'6,75','6,75','1,40',153),
        ('FC050',50,'7,00','7,30','1,40',168),('FC060',60,'7,00','8,70','1,40',203),('FC080',80,'7,35','11,00','1,40',258),('FC100',100,'7,35','13,60','1,40',315),
        ('FC150',150,'11,00','13,00','1,45',449),('FC170',170,'11,00','14,80','1,45',510),('FC200',200,'11,00','17,30','1,45',591),('FC300',300,'14,40','19,30','1,45',871),
        ('FC400',400,'14,70','25,70','1,45',1153),('FC500',500,'14,70','31,75','1,45',1451)]

OBRAS = [('d-depuradora.jpg', 'Depuradora SBR en el aeropuerto de Lanzarote', 'Estación depuradora SBR fabricada toda en PRFV.', 'Lanzarote'),
         ('t-horizontal-nave.jpg', 'Depósito de agua potable para una fábrica', 'Depósito especial homologado RGS para agua de consumo humano y reserva contra incendios, en PRFV.', 'Gran Canaria'),
         ('d-industrial.jpg', '3 depósitos de 90 m³', 'Montaje de tres depósitos de agua de 90 m³ cada uno, con estanqueidad mediante membrana de PVC.', 'Las Palmas de Gran Canaria'),
         ('d-incendios.jpg', 'Grupo de presión y depósito contra incendios', 'Suministro e instalación del grupo de presión y el depósito acumulador de agua contra incendios.', 'Canarias'),
         ('d-enterrada.jpg', 'Depuradora y bombeo en una fábrica', 'Estación depuradora y bombeo de aguas residuales en una fábrica industrial.', 'Tenerife'),
         ('p-grua.jpg', 'Piscinas de poliéster en el norte de Tenerife', 'Piscinas prefabricadas de poliéster, a enterrar y aéreas.', 'Tenerife'),
         ('p-vistas.jpg', 'Piscina prefabricada en La Palma', 'Instalación de una piscina prefabricada.', 'La Palma')]

PROC_PISC = [('obra-1.jpg','El terreno','Vemos el acceso y marcamos dónde va la piscina.'),('obra-2.jpg','La excavación','Se excava el hueco con la medida del vaso.'),
  ('obra-3.jpg','La grúa','El vaso llega terminado y se coloca con grúa.'),('obra-4.jpg','Colocada y nivelada','Se nivela, se conecta la filtración y se rellena el perímetro.'),
  ('obra-5.jpg','Terminada','Coronación, remates y llenado.'),('obra-6.jpg','A disfrutar','Lista para bañarse.')]
MODELOS = json.load(open(os.path.join(AQUI, 'modelos_piscinas.json')))
def modelos_html(p):
    tipos = [('todas', 'Todas'), ('grande', 'Grandes (7 m o más)'), ('mediana', 'Medianas (5 a 7 m)'), ('pequena', 'Pequeñas (menos de 5 m)'), ('spa', 'Spas y minipiscinas')]
    chips = ''.join(f'<button type="button" class="chip{" on" if k=="todas" else ""}" data-f="{k}">{n}</button>' for k, n in tipos)
    def f(v): return f'{v:.2f}'.rstrip('0').rstrip('.').replace('.', ',')
    cards = ''
    for m in MODELOS:
        prof = f(m['p1']) if m['p1'] == m['p2'] else f"{f(m['p1'])}–{f(m['p2'])}"
        med = f"{f(m['la'])} × {f(m['an'])} m · prof. {prof} m"
        calc = f"{p}calculadoras/?la={m['la']}&an={m['an']}&p1={m['p1']}&p2={m['p2']}#piscina"
        pres = f"{p}presupuesto/?tipo=Piscina&calc=" + ('Modelo ' + m['n'] + ' (' + med + ')').replace(' ', '%20').replace('×', '%C3%97').replace('·', '%C2%B7').replace('–', '-')
        cards += (f'<article class="mod" data-t="{m["t"]}"><img src="{p}img/modelos/{m["slug"]}.jpg" alt="Piscina prefabricada modelo {e(m["n"])}, {e(med)}" loading="lazy" width="600" height="420">'
                  f'<div class="mod__b"><h3>{e(m["n"])}</h3><p>{e(med)}</p><div class="mod__a"><a href="{pres}">Pedir precio</a><a href="{calc}">Volumen</a></div></div></article>')
    return (f'<section class="sec" id="modelos"><div class="in"><p class="et">Catálogo 2026</p><h2>{len(MODELOS)} modelos de piscina prefabricada</h2>'
            f'<p class="lead">Fabricadas en poliéster por Poliest Sur según la norma UNE-EN 53955. Color estándar blanco o azul; otros colores, consultar.</p>'
            f'<div class="chips" role="group" aria-label="Filtrar por tamaño">{chips}</div><span class="desliza">Desliza para ver más →</span><div class="mods">{cards}</div>'
            f'<p class="nota">Medidas interiores, sin las pestañas (unos 0,15 m más por cada lado). Registro sanitario 39.0003658/SE · ISO 9001:2015. También casetas técnicas para el equipo de filtración.</p></div></section>')

CERTS = ['Declaración de marcado CE', 'Certificados de garantía del fabricante', 'Registros sanitarios nº 39.0004020/MA y nº 39.0003658/SE',
         'UNE ISO 9001:2015 y UNE ISO 14001:2015', 'Ensayos de migración para agua de consumo', 'Certificados visados por el Colegio de Ingenieros',
         'Idoneidad AIMPLAS y CENTA según UNE-EN 12566-3', 'Normas UNE 976, UNE 13121-3, UNE 858 y UNE 1825']

# ---------------------------------------------------------------- plantilla
def pre(depth): return '../' * depth

def head(depth, title, desc, path, extra_ld=None, img='hero.jpg'):
    p = pre(depth); url = DOM + path
    ld = [{
        "@context": "https://schema.org", "@type": "LocalBusiness", "@id": DOM + "#empresa",
        "name": "Cohigre Tanks Canarias", "url": DOM, "telephone": TELI, "email": MAIL,
        "image": DOM + "img/hero.jpg", "logo": DOM + "img/logo.png",
        "description": "Depósitos prefabricados, depuradoras de aguas residuales, piscinas y equipos industriales en Canarias.",
        "address": {"@type": "PostalAddress", "addressLocality": "San Cristóbal de La Laguna", "addressRegion": "Santa Cruz de Tenerife", "addressCountry": "ES"},
        "areaServed": [{"@type": "AdministrativeArea", "name": "Islas Canarias"}],
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "08:00", "closes": "18:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "08:00", "closes": "14:00"}]}]
    if extra_ld: ld += extra_ld
    ldtxt = json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c')
    robots = 'noindex, nofollow' if DEMO else 'index, follow, max-image-preview:large'
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="es_ES"><meta property="og:site_name" content="Cohigre Tanks Canarias">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{DOM}img/{img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0a3d57">
<link rel="icon" href="{p}img/favicon.png">
<link rel="preload" href="{p}fuentes/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}fuentes/fuentes.css">
<link rel="stylesheet" href="{p}css/web.css?v={VER}">
<script type="application/ld+json">{ldtxt}</script>
</head>
<body>
<a class="saltar" href="#main">Saltar al contenido</a>
<header class="top">
  <div class="top__in">
    <a class="top__logo" href="{p or './'}"><img src="{p}img/logo.png" alt="Cohigre Tanks Canarias" width="900" height="220"></a>
    <nav class="top__nav" aria-label="Principal">{''.join(f'<a href="{p}{h}"{" aria-current=page" if path==h else ""}>{t}</a>' for h,t in NAV)}</nav>
    <a class="top__tel" href="tel:{TELI}">{TEL}</a>
    <a class="btn btn--sm" href="{p}presupuesto/">Pedir presupuesto</a>
    <button class="top__menu" aria-label="Abrir menú" aria-expanded="false">Menú</button>
  </div>
</header>
<main id="main">
'''

def foot(depth, js=''):
    p = pre(depth)
    prods = ''.join(f'<li><a href="{p}{x["slug"]}/">{x["menu"]}</a></li>' for x in PROD)
    return f'''</main>
<footer class="pie">
  <div class="pie__in">
    <div><img src="{p}img/logo.png" alt="Cohigre Tanks Canarias" width="180" height="44" class="pie__logo">
      <p>Depósitos, depuradoras, piscinas y equipos industriales en todo Canarias. Firma comercial de Poliest Sur S.L.</p></div>
    <div><h2>Productos</h2><ul>{prods}</ul></div>
    <div><h2>Contacto</h2><ul>
      <li><a href="tel:{TELI}">{TEL}</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li>
      <li><a href="https://wa.me/{WA}" rel="noopener">WhatsApp</a></li>
      <li>Lunes a viernes 8:00–18:00<br>Sábados 8:00–14:00</li></ul></div>
    <div><h2>Más</h2><ul><li><a href="{p}calculadoras/">Calculadoras</a></li><li><a href="{p}obras/">Obras</a></li><li><a href="{p}empresa/">Empresa y certificados</a></li>
      <li><a href="{p}presupuesto/">Pedir presupuesto</a></li><li><a href="{p}aviso-legal/">Aviso legal</a></li><li><a href="{p}privacidad/">Privacidad</a></li><li><a href="{p}cookies/">Cookies</a></li></ul></div>
  </div>
  <p class="pie__fin">© {datetime.date.today().year} Cohigre Tanks Canarias · Tenerife, Islas Canarias</p>
</footer>
<nav class="barra" aria-label="Contacto rápido">
  <a href="tel:{TELI}">Llamar</a><a href="https://wa.me/{WA}" rel="noopener">WhatsApp</a><a href="{p}presupuesto/" class="barra__pres">Presupuesto</a>
</nav>
<script src="{p}js/web.js?v={VER}" defer></script>{js}
</body>
</html>
'''

def miga(depth, nombre, path):
    p = pre(depth)
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Inicio", "item": DOM},
        {"@type": "ListItem", "position": 2, "name": nombre, "item": DOM + path}]}
    return f'<nav class="miga" aria-label="Estás en"><a href="{p or "./"}">Inicio</a> / <span>{e(nombre)}</span></nav>', ld

def faq_html(faq):
    if not faq: return '', None
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    h = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq)
    return f'<section class="sec"><div class="in in--estrecho"><h2>Preguntas frecuentes</h2><div class="faq">{h}</div></div></section>', ld

def cta(depth, tipo=''):
    p = pre(depth); q = f'?tipo={tipo}' if tipo else ''
    return f'''<section class="cta"><div class="in cta__in"><div><h2>¿Tienes una obra en marcha?</h2>
<p>Cuéntanos qué necesitas y te preparamos el presupuesto.</p></div>
<div class="cta__btns"><a class="btn" href="{p}presupuesto/{q}">Pedir presupuesto</a><a class="btn btn--linea" href="https://wa.me/{WA}" rel="noopener">Escribir por WhatsApp</a></div></div></section>'''

def escribe(path, contenido):
    d = os.path.join(OUT, path); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf8').write(contenido)

CALC_NOMBRE = {'agua': 'Calcula la capacidad del depósito', 'depuradora': 'Calcula los habitantes equivalentes', 'piscina': 'Calcula el volumen de tu piscina',
               'pci': 'Calcula la reserva contra incendios', 'flexible': 'Elige el modelo de cisterna'}

# ---------------------------------------------------------------- páginas de producto
for x in PROD:
    path = x['slug'] + '/'; d = 1; p = pre(d)
    mg, ldm = miga(d, x['h1'], path)
    fq, ldf = faq_html(x['faq'])
    ldserv = {"@context": "https://schema.org", "@type": "Service", "name": x['h1'], "description": x['desc'], "provider": {"@id": DOM + "#empresa"}, "areaServed": "Islas Canarias"}
    puntos = ''.join(f'<div class="punto"><h3>{e(t)}</h3><p>{e(s)}</p></div>' for t, s in x['puntos'])
    lista = ('<ul class="lista">' + ''.join(f'<li>{e(l)}</li>' for l in x['lista']) + '</ul>') if x['lista'] else ''
    gal = ''.join(f'<figure><img src="{p}img/{g}" alt="{e(x["h1"])}: foto {i+1}" loading="lazy" width="700" height="500"></figure>' for i, g in enumerate(x['galeria']))
    tabla = ''
    if x.get('tabla'):
        filas = ''.join(f'<tr><td>{m}</td><td>{v} m³</td><td>{f} m</td><td>{l} m</td><td>{a} m</td><td>{kg:,} kg</td></tr>'.replace(',', '.') for m, v, f, l, a, kg in FLEX)
        tabla = f'<section class="sec"><div class="in"><h2>Modelos y medidas</h2><div class="tabla-scroll"><table class="tabla"><thead><tr><th>Modelo</th><th>Capacidad</th><th>Frontal</th><th>Lateral</th><th>Altura llena</th><th>Peso vacía</th></tr></thead><tbody>{filas}</tbody></table></div><p class="nota">Otras medidas y capacidades, por encargo.</p></div></section>'
    proceso = '<section class="sec sec--gris"><div class="in"><p class="et">Así se instala</p><h2>De terreno a piscina</h2><span class="desliza">Desliza para ver más →</span><div class="proceso">' + ''.join(f'<figure><img src="{p}img/{i}" alt="{e(tt)}" loading="lazy" width="700" height="500"><figcaption><b>{n+1}. {e(tt)}</b><span>{e(dd)}</span></figcaption></figure>' for n,(i,tt,dd) in enumerate(PROC_PISC)) + '</div><p class="nota">Recreación ilustrativa del proceso de instalación.</p></div></section>'
    calc = f'<a class="btn btn--linea" href="{p}calculadoras/#{x["calc"]}">{CALC_NOMBRE[x["calc"]]}</a>' if x['calc'] else ''
    cuerpo = f'''{mg}
<section class="phero"><div class="in phero__in">
  <div><p class="et">Cohigre Tanks Canarias</p><h1>{e(x["h1"])}</h1><p class="lead">{e(x["intro"])}</p>
  <div class="phero__btns"><a class="btn" href="{p}presupuesto/?tipo={x["tipo"]}">Pedir presupuesto</a>{calc}</div></div>
  <img class="phero__img" src="{p}img/{x["img"]}" alt="{e(x["h1"])} instalados por Cohigre Tanks" width="700" height="500" fetchpriority="high">
</div></section>
<section class="sec"><div class="in"><div class="puntos">{puntos}</div></div></section>
{f'<section class="sec sec--gris"><div class="in dos"><div><h2>Qué suministramos</h2>{lista}</div><div class="certs"><h3>Certificados</h3><p>Marcado CE, ISO 9001 y 14001, registros sanitarios y ensayos de migración. <a href="{p}empresa/#certificados">Ver todos</a></p></div></div></section>' if lista else ''}
{modelos_html(p) if x['slug']=='piscinas-prefabricadas' else ''}
{proceso if x['slug']=='piscinas-prefabricadas' else ''}
{tabla}
<section class="sec"><div class="in"><h2>Fotos</h2><span class="desliza">Desliza para ver más →</span><div class="galeria">{gal}</div></div></section>
{fq}
{cta(d, x["tipo"])}'''
    escribe(path, head(d, x['title'], x['desc'], path, [ldm, ldserv] + ([ldf] if ldf else []), x['img']) + cuerpo + foot(d))

# ---------------------------------------------------------------- inicio
d = 0; p = ''
tarjetas = ''.join(f'<a class="cat" href="{x["slug"]}/"><img src="img/{x.get("card", x["img"])}" alt="" loading="lazy" width="600" height="420"><span class="cat__t">{x["menu"]}</span><span class="cat__d">{e(x["intro"].split(". ")[0].rstrip("."))}.</span></a>' for x in PROD)
obras = ''.join(f'<figure class="obra"><img src="img/{i}" alt="{e(t)}" loading="lazy" width="600" height="420"><figcaption><b>{e(t)}</b><span>{e(lug)}</span></figcaption></figure>' for i, t, s, lug in OBRAS[:4])
faq_inicio = [('¿Trabajáis en todas las islas?', 'Sí. Hemos hecho obras en Tenerife, Gran Canaria, Lanzarote y La Palma, y suministramos en todo Canarias.'),
              ('¿Instaláis o solo vendéis?', 'Las dos cosas. Controlamos el producto desde el diseño y la fabricación hasta el suministro y, si lo necesitas, la instalación llave en mano.'),
              ('¿Cuánto tarda un presupuesto?', 'Te respondemos lo antes posible y, si la obra lo necesita, pasamos a verla.'),
              ('¿Los depósitos sirven para agua de consumo?', 'Sí. Los depósitos de PRFV tienen registro sanitario y ensayos de migración para agua de consumo humano.')]
fq, ldf = faq_html(faq_inicio)
inicio = f'''<section class="hero">
  <img class="hero__img" src="img/p-grua.jpg" alt="Grúa colocando una piscina prefabricada de Cohigre Tanks en Tenerife" width="1400" height="1050" fetchpriority="high">
  <div class="in hero__in">
    <p class="et et--claro">Tenerife · Todo Canarias</p>
    <h1>Depósitos, depuradoras y piscinas prefabricadas en Canarias</h1>
    <p class="lead">Asesoramos, suministramos e instalamos equipos de almacenamiento y tratamiento de agua. Más de 20 años en el sector de la depuración y el poliéster reforzado con fibra de vidrio.</p>
    <div class="hero__btns"><a class="btn" href="presupuesto/">Pedir presupuesto</a><a class="btn btn--blanco" href="calculadoras/">Calcular mi depósito</a></div>
  </div>
</section>
<section class="datos"><div class="in datos__in">
  <div><b>+20 años</b><span>en depuración y PRFV</span></div>
  <div><b>10.000 m³</b><span>tanques W-Tanks, representantes en Canarias</span></div>
  <div><b>UNE-EN 12566-3</b><span>depuradoras certificadas en AIMPLAS y CENTA</span></div>
  <div><b>ISO 9001 · 14001</b><span>marcado CE y registro sanitario</span></div>
</div></section>
<section class="sec"><div class="in"><p class="et">Qué hacemos</p><h2>Todo para almacenar y tratar el agua</h2><span class="desliza">Desliza para ver más →</span><div class="cats">{tarjetas}</div></div></section>
<section class="sec sec--osc"><div class="in dos">
  <div><p class="et et--claro">Calculadoras</p><h2>Calcula lo que necesitas antes de llamar</h2>
  <p>Capacidad del depósito de agua, habitantes equivalentes de una depuradora, volumen y sal de una piscina, reserva contra incendios y modelo de cisterna flexible. Con el resultado, pides el presupuesto en un clic.</p>
  <a class="btn btn--blanco" href="calculadoras/">Abrir calculadoras</a></div>
  <div class="minicalc" data-mini>
    <label>Personas <input type="number" min="1" value="4" data-m="p"></label>
    <label>Litros por persona y día <input type="number" min="50" value="150" data-m="l"></label>
    <label>Días de reserva <input type="number" min="1" value="3" data-m="d"></label>
    <p class="minicalc__r">Necesitas unos <b data-m="r">1,8 m³</b> (1.800 litros)</p>
  </div>
</div></section>
<section class="sec"><div class="in"><p class="et">Obras</p><h2>Instalaciones recientes</h2><span class="desliza">Desliza para ver más →</span><div class="obras">{obras}</div><p><a class="enlace" href="obras/">Ver todas las obras →</a></p></div></section>
<section class="sec sec--gris"><div class="in dos">
  <div><p class="et">Cómo trabajamos</p><h2>Del diseño a la instalación, una sola empresa</h2>
  <p>Controlamos el producto desde su diseño y fabricación hasta el suministro y la instalación. Representamos a fábricas e ingenierías punteras, así que te proponemos el equipo adecuado para tu caso, no el que tenemos en el almacén.</p></div>
  <ol class="pasos"><li><b>Nos cuentas la obra</b>Por teléfono, WhatsApp o con el formulario.</li><li><b>Te asesoramos</b>Elegimos el equipo y la medida. Si hace falta, vamos a verla.</li><li><b>Presupuesto cerrado</b>Con el suministro y, si quieres, la instalación.</li><li><b>Instalación y puesta en marcha</b>Llave en mano.</li></ol>
</div></section>
{fq}
{cta(0)}'''
escribe('', head(0, 'Depósitos, depuradoras y piscinas prefabricadas en Canarias | Cohigre Tanks', 'Depósitos de agua potable y contra incendios, depuradoras de aguas residuales, piscinas prefabricadas y tanques de gran capacidad. Suministro e instalación en todo Canarias.', '', [ldf], 'p-grua.jpg') + inicio + foot(0))

# ---------------------------------------------------------------- calculadoras
d = 1; p = pre(d); path = 'calculadoras/'
mg, ldm = miga(d, 'Calculadoras', path)
flexjs = json.dumps([[m, v, f, l, a, kg] for m, v, f, l, a, kg in FLEX])
calcs = f'''{mg}
<section class="phero phero--solo"><div class="in"><p class="et">Herramientas gratuitas</p><h1>Calculadoras para depósitos, depuradoras y piscinas</h1>
<p class="lead">Cálculos orientativos para saber por dónde empezar. Con el resultado puedes pedir el presupuesto directamente; el dimensionado final lo revisa nuestro técnico.</p>
<nav class="saltos"><a href="#agua">Depósito de agua</a><a href="#flexible">Cisterna flexible</a><a href="#depuradora">Depuradora</a><a href="#piscina">Piscina</a><a href="#pci">Contra incendios</a></nav></div></section>

<section class="sec"><div class="in">
<article class="calc" id="agua"><div class="calc__txt"><h2>Capacidad del depósito de agua</h2><p>Personas que usan el agua, por el consumo diario de cada una y por los días que quieres tener de reserva si se corta el suministro.</p><p class="nota">En una vivienda se suele contar entre 100 y 200 litros por persona y día.</p></div>
<form class="calc__form" data-calc="agua">
 <label>Personas<input type="number" name="p" min="1" value="4"></label>
 <label>Litros por persona y día<input type="number" name="l" min="20" value="150"></label>
 <label>Días de reserva<input type="number" name="d" min="1" value="3"></label>
 <label>Uso extra al día (riego, animales…) en litros<input type="number" name="x" min="0" value="0"></label>
 <output class="calc__r"></output></form></article>

<article class="calc" id="flexible"><div class="calc__txt"><h2>Modelo de cisterna flexible</h2><p>Pon los metros cúbicos que necesitas y te decimos el modelo más pequeño que los cubre, con el espacio que ocupa.</p></div>
<form class="calc__form" data-calc="flexible"><label>Capacidad necesaria (m³)<input type="number" name="v" min="1" value="40"></label><output class="calc__r"></output></form></article>

<article class="calc" id="depuradora"><div class="calc__txt"><h2>Habitantes equivalentes de la depuradora</h2><p>La depuradora se dimensiona en habitantes equivalentes (h-e). Suma quien vive o duerme allí y una parte de los visitantes de día.</p><p class="nota">Cálculo orientativo: 1 h-e por residente o plaza de alojamiento y 1 h-e por cada 3 personas de día (comensales, trabajadores sin ducha). El proyecto puede pedir otros coeficientes.</p></div>
<form class="calc__form" data-calc="depuradora">
 <label>Residentes o plazas de alojamiento<input type="number" name="r" min="0" value="5"></label>
 <label>Personas de día (comensales, trabajadores)<input type="number" name="v" min="0" value="0"></label>
 <label>Litros por h-e y día<input type="number" name="l" min="100" value="150"></label>
 <output class="calc__r"></output></form></article>

<article class="calc" id="piscina"><div class="calc__txt"><h2>Volumen de la piscina</h2><p>Medidas interiores del vaso. Te damos los litros de agua, la sal para un clorador salino y las horas de filtración.</p><p class="nota">Sal: entre 4 y 5 kg por m³ según el clorador. Filtración: lo que tarda la bomba en mover todo el volumen una vez.</p></div>
<form class="calc__form" data-calc="piscina">
 <label>Forma<select name="f"><option value="1">Rectangular</option><option value="0.89">Rectangular con esquinas redondeadas</option><option value="0.785">Ovalada o redonda</option></select></label>
 <label>Largo (m)<input type="number" name="la" min="1" step="0.1" value="8"></label>
 <label>Ancho (m)<input type="number" name="an" min="1" step="0.1" value="4"></label>
 <label>Profundidad mínima (m)<input type="number" name="p1" min="0.3" step="0.05" value="1.2"></label>
 <label>Profundidad máxima (m)<input type="number" name="p2" min="0.3" step="0.05" value="1.6"></label>
 <label>Caudal de la bomba (m³/h)<input type="number" name="q" min="1" step="0.5" value="8"></label>
 <output class="calc__r"></output></form></article>

<article class="calc" id="pci"><div class="calc__txt"><h2>Reserva de agua contra incendios</h2><p>La reserva es el caudal que piden los equipos por el tiempo de autonomía. Los dos datos vienen en el proyecto de protección contra incendios (UNE 23500).</p></div>
<form class="calc__form" data-calc="pci">
 <label>Caudal total (litros por minuto)<input type="number" name="q" min="1" value="600"></label>
 <label>Autonomía (minutos)<input type="number" name="t" min="1" value="60"></label>
 <output class="calc__r"></output></form></article>
</div></section>
{cta(d)}'''
escribe(path, head(d, 'Calculadoras: depósito de agua, depuradora, piscina y contra incendios | Cohigre Tanks',
                   'Calcula gratis la capacidad de tu depósito de agua, los habitantes equivalentes de una depuradora, el volumen y la sal de tu piscina o la reserva contra incendios.', path,
                   [ldm, {"@context": "https://schema.org", "@type": "WebApplication", "name": "Calculadoras Cohigre Tanks", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Web", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}}])
       + calcs + foot(d, f'<script>window.FLEX={flexjs}</script>'))

# ---------------------------------------------------------------- presupuesto
path = 'presupuesto/'; mg, ldm = miga(1, 'Pedir presupuesto', path)
tipos = [x['tipo'] for x in PROD]
pres = f'''{mg}
<section class="phero phero--solo"><div class="in in--estrecho"><p class="et">Presupuesto sin compromiso</p><h1>Pide tu presupuesto</h1><p class="lead">Cuatro pasos y menos de un minuto.</p></div></section>
<section class="sec"><div class="in in--estrecho">
<form class="pres" id="pres" novalidate>
 <ol class="pres__prog" aria-hidden="true"><li class="on">Qué</li><li>Detalles</li><li>Dónde</li><li>Contacto</li></ol>
 <fieldset class="paso on" data-p="1"><legend>¿Qué necesitas?</legend><div class="ops">{''.join(f'<button type="button" class="op" data-v="{t}">{t}</button>' for t in tipos)}</div></fieldset>
 <fieldset class="paso" data-p="2"><legend id="t2">Detalles</legend><div id="det" class="campos"></div><label class="campo">Medidas, capacidad o lo que sepas de la obra<textarea id="dmsg" rows="3"></textarea></label></fieldset>
 <fieldset class="paso" data-p="3"><legend>¿Dónde es la obra?</legend><div class="campos">
  <label class="campo">Isla<select id="isla"><option>Tenerife</option><option>Gran Canaria</option><option>Lanzarote</option><option>Fuerteventura</option><option>La Palma</option><option>La Gomera</option><option>El Hierro</option></select></label>
  <label class="campo">Municipio o zona<input id="zona" autocomplete="address-level2"></label>
  <label class="campo">¿Para cuándo?<select id="cuando"><option>Lo antes posible</option><option>En 1–3 meses</option><option>Más adelante</option><option>Solo quiero precio</option></select></label></div></fieldset>
 <fieldset class="paso" data-p="4"><legend>¿Cómo te contactamos?</legend><div class="campos">
  <label class="campo">Nombre<input id="nom" autocomplete="name" required></label>
  <label class="campo">Teléfono<input id="tel" type="tel" autocomplete="tel" required></label>
  <label class="campo">Email (opcional)<input id="mail" type="email" autocomplete="email"></label>
  <label class="campo">Empresa (opcional)<input id="emp" autocomplete="organization"></label></div>
  <label class="check"><input type="checkbox" id="okp"> He leído la <a href="../privacidad/" target="_blank">política de privacidad</a> y acepto que me contactéis por este presupuesto.</label></fieldset>
 <div class="paso paso--fin" data-p="5" role="status"><h2>¡Recibido!</h2><p>Tu referencia es <b id="ref"></b>. Te llamamos lo antes posible.</p><p>¿Prefieres adelantarlo por WhatsApp? Te dejamos el mensaje escrito:</p><a class="btn" id="wa" href="#" rel="noopener">Enviar por WhatsApp</a></div>
 <p class="pres__err" id="err" role="alert"></p>
 <div class="pres__nav" id="navf"><button type="button" class="btn btn--linea" id="atras">Atrás</button><button type="button" class="btn" id="sig">Siguiente</button></div>
</form>
<p class="nota">¿Prefieres hablar? Llama al <a href="tel:{TELI}">{TEL}</a> o escribe por <a href="https://wa.me/{WA}" rel="noopener">WhatsApp</a>.</p>
</div></section>'''
escribe(path, head(1, 'Pedir presupuesto de depósito, depuradora o piscina | Cohigre Tanks', 'Pide presupuesto sin compromiso para depósitos, depuradoras, piscinas prefabricadas, equipos contra incendios y mantenimiento en Canarias.', path, [ldm])
       + pres + foot(1, '<script src="../js/presupuesto.js?v=' + VER + '" defer></script>'))

# ---------------------------------------------------------------- obras
path = 'obras/'; mg, ldm = miga(1, 'Obras', path)
ob = ''.join(f'<figure class="obra obra--grande"><img src="../img/{i}" alt="{e(t)}" loading="lazy" width="700" height="500"><figcaption><b>{e(t)}</b><span>{e(lug)}</span><p>{e(s)}</p></figcaption></figure>' for i, t, s, lug in OBRAS)
escribe(path, head(1, 'Obras realizadas en Canarias: depósitos, depuradoras y piscinas | Cohigre Tanks', 'Depuradora SBR en el aeropuerto de Lanzarote, depósitos de 90 m³ en Las Palmas, piscinas en Tenerife y La Palma y más obras de Cohigre Tanks.', path, [ldm], 'd-depuradora.jpg')
       + f'''{mg}<section class="phero phero--solo"><div class="in"><p class="et">Obras</p><h1>Obras realizadas en Canarias</h1><p class="lead">Algunas de las instalaciones que hemos suministrado y montado en las islas.</p></div></section>
<section class="sec"><div class="in"><div class="obras obras--lista">{ob}</div></div></section>{cta(1)}''' + foot(1))

# ---------------------------------------------------------------- empresa
path = 'empresa/'; mg, ldm = miga(1, 'Empresa', path)
certs = ''.join(f'<li>{e(c)}</li>' for c in CERTS)
escribe(path, head(1, 'Quiénes somos y certificados | Cohigre Tanks Canarias', 'Cohigre Tanks Canarias: más de 20 años en depuración y PRFV, firma comercial de Poliest Sur S.L. Marcado CE, ISO 9001 y 14001, registros sanitarios y ensayos.', path, [ldm])
       + f'''{mg}<section class="phero"><div class="in phero__in"><div><p class="et">Empresa</p><h1>Más de 20 años en depuración y poliéster</h1>
<p class="lead">Cohigre Tanks Canarias nace tras más de 20 años en el sector de la depuración y la fabricación de poliéster reforzado con fibra de vidrio, para asesorar y suministrar equipos industriales, sobre todo de tratamiento de agua.</p></div>
<img class="phero__img" src="../img/p-tecnico.jpg" alt="Técnico de Cohigre Tanks revisando un equipo" width="700" height="500"></div></section>
<section class="sec"><div class="in dos"><div><h2>Cómo trabajamos</h2>
<p>Representamos a fábricas y firmas punteras, ingenierías y técnicos especializados, e incorporamos las últimas tecnologías en bombeo y depuración biológica e industrial. Hacemos proyectos llave en mano o te asesoramos sobre el equipo idóneo para tu caso.</p>
<p>Controlamos el producto desde el diseño y la fabricación hasta el suministro y la instalación, con un trato personal y cuidando el trabajo bien hecho.</p>
<p>Somos la firma comercial de Poliest Sur S.L. y representantes en Canarias de W-Tanks, BOHISA-SAER, COTAINSA y Fast Tankers, y distribuidores de Victaulic.</p></div>
<div class="certs" id="certificados"><h2>Certificados y homologaciones</h2><ul class="lista">{certs}</ul></div></div></section>
<section class="sec sec--gris"><div class="in"><h2>Filament winding</h2><p class="lead">Nuestros depósitos cilíndricos de PRFV se fabrican bobinando filamentos continuos de fibra de vidrio con una distribución optimizada. Así resisten más que el acero y que el laminado manual, con mucho menos peso. También trabajamos PVC, PP, PEAD, galvanizado y acero.</p></div></section>
{cta(1)}''' + foot(1))

# ---------------------------------------------------------------- contacto
path = 'contacto/'; mg, ldm = miga(1, 'Contacto', path)
escribe(path, head(1, 'Contacto | Cohigre Tanks Canarias', f'Llama al {TEL}, escribe por WhatsApp o pide presupuesto online. Lunes a viernes de 8:00 a 18:00 y sábados de 8:00 a 14:00.', path, [ldm])
       + f'''{mg}<section class="phero phero--solo"><div class="in"><p class="et">Contacto</p><h1>Hablemos de tu obra</h1></div></section>
<section class="sec"><div class="in contacto">
<a class="ccard" href="tel:{TELI}"><b>Teléfono</b><span>{TEL}</span></a>
<a class="ccard" href="https://wa.me/{WA}" rel="noopener"><b>WhatsApp</b><span>Escríbenos</span></a>
<a class="ccard" href="mailto:{MAIL}"><b>Email</b><span>{MAIL}</span></a>
<a class="ccard" href="../presupuesto/"><b>Presupuesto online</b><span>En menos de un minuto</span></a>
</div><div class="in"><p>Horario: lunes a viernes de 8:00 a 18:00 y sábados de 8:00 a 14:00. Tenerife, Islas Canarias.</p></div></section>''' + foot(1))

# ---------------------------------------------------------------- legales (DATOS PENDIENTES DEL CLIENTE)
TIT = 'José Gregorio García Amador (Cohigre Tanks Canarias)'
PEND = '<mark>[pendiente]</mark>'
legal = {
 'aviso-legal': ('Aviso legal', f'''<p>Titular del sitio: {TIT}. NIF: {PEND}. Domicilio: {PEND}, Tenerife. Teléfono: {TEL}. Email: {MAIL}.</p>
<p>El uso de esta web implica aceptar este aviso. Los contenidos (textos, fotos y logotipos) pertenecen a su titular o a los fabricantes que representa, y no se pueden copiar sin permiso.</p>
<p>La información de la web y los resultados de las calculadoras son orientativos y no sustituyen el proyecto técnico ni el presupuesto.</p>'''),
 'privacidad': ('Política de privacidad', f'''<p><b>Responsable:</b> {TIT}, NIF {PEND}, {MAIL}.</p>
<p><b>Qué datos tratamos y para qué:</b> los que nos das en el formulario de presupuesto o por WhatsApp, teléfono o email (nombre, teléfono, email, empresa y datos de la obra), solo para preparar y enviarte el presupuesto y atender tu consulta.</p>
<p><b>Base legal:</b> tu consentimiento y la aplicación de medidas precontractuales a petición tuya.</p>
<p><b>Conservación:</b> mientras dure la relación y, después, el tiempo que exija la ley.</p>
<p><b>Destinatarios:</b> no cedemos tus datos a terceros salvo obligación legal. El proveedor de alojamiento y base de datos trata los datos por cuenta nuestra.</p>
<p><b>Tus derechos:</b> acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo a {MAIL}. Puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es).</p>'''),
 'cookies': ('Política de cookies', '''<p>Esta web no usa cookies de publicidad ni de análisis. Solo guarda en tu navegador, sin enviarlo a nadie, el borrador del presupuesto para que no lo pierdas.</p>
<p>Si en el futuro se añaden herramientas de medición, se pedirá tu consentimiento antes de activarlas.</p>''')}
for slug, (tit, txt) in legal.items():
    escribe(slug + '/', head(1, f'{tit} | Cohigre Tanks Canarias', f'{tit} de la web de Cohigre Tanks Canarias.', slug + '/') + f'<section class="sec"><div class="in in--estrecho legal"><h1>{tit}</h1>{txt}</div></section>' + foot(1))

# ---------------------------------------------------------------- 404, sitemap, robots
open(os.path.join(OUT, '404.html'), 'w', encoding='utf8').write(head(0, 'Página no encontrada | Cohigre Tanks', 'Esta página no existe.', '404.html') +
     '<section class="sec"><div class="in in--estrecho"><h1>Esta página no existe</h1><p>Puede que la dirección haya cambiado.</p><p><a class="btn" href="./">Ir al inicio</a></p></div></section>' + foot(0))
urls = [''] + [x['slug'] + '/' for x in PROD] + ['calculadoras/', 'presupuesto/', 'obras/', 'empresa/', 'contacto/']
open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
     ''.join(f'  <url><loc>{DOM}{u}</loc><lastmod>{HOY}</lastmod></url>\n' for u in urls) + '</urlset>\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nDisallow: /\n' if DEMO else f'User-agent: *\nAllow: /\nSitemap: {DOM}sitemap.xml\n')
print('OK', len(urls), 'páginas en el sitemap +', len(legal), 'legales · DEMO =', DEMO)
