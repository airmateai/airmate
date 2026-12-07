"""Web de Josep Toledano · 7-dic-2026 (cambios pedidos por Fabio tras revisarla).
Mismos textos, fotos, colores y tipografías que la versión trabajada con Josep (copia en index.backup-7dic.html);
cambia la organización:
- cabecera más presente; portada sin parallax ni franja, con el logo de la foto visible;
- «Nosotros» compacto (no una pantalla entera para un bloque);
- servicios en tarjetas sin marcos dobles; cada tarjeta lleva a SU página (foto, descripción y botón de reserva);
- Novias y Escaparate con protagonismo propio;
- letra más grande y con más contraste (mucha clientela adulta).
uso: python3 build.py  → index.html, estilo.css y servicios/<slug>/index.html"""
import html, os, shutil, hashlib

WA = '34648818382'
TEL = '648 818 382'
def wa(txt): return f'https://wa.me/{WA}?text=' + txt.replace(' ', '%20')
WA_CITA = wa('Hola, me gustaría reservar cita en Josep Toledano')

# ── servicios (textos de la versión aprobada) ─────────────────────────────
GRUPOS = [
 ('color', 'Rubios & Color', [
  ('balayage', 'Balayage', ['05-03d006a007', '06-4f01b633e4', '07-8607018225', '08-87a7ea9dcd'],
   'Técnica francesa de iluminación a mano alzada para un resultado natural y luminoso, adaptado a tu tono de piel.'),
  ('babylights', 'Babylights', ['09-f2980a89ba', '10-32afe1e37a', '11-29bf630d22'],
   'Mechas ultra finas que imitan los reflejos naturales del sol. El resultado más sutil y sofisticado.'),
  ('rubios-platinos', 'Rubios Platinos', ['12-05303b478f', '13-0c3e1f00f9'],
   'Máxima decoloración con el mayor cuidado del cabello. Especialistas en platinos seguros y duraderos.'),
  ('freehand', 'Freehand', ['14-528ebccb9e', '15-a7962f8ef7'],
   'Color pintado a mano libre sin papel. La técnica más artística y personalizada de la colorimetría moderna.'),
  ('colorimetria', 'Colorimetría', ['16-96d144ced1', '17-f92e469f4c'],
   'Amplia gama de colores con la marca Pulp Riot. Línea semipermanente Liquid para máximo brillo y duración.'),
 ]),
 ('corte', 'Arte del Corte', [
  ('bob', 'Bob Especialista', ['18-e4e0fb2752', '19-b2ac8bf769', '20-f564b2101f', '21-8e5a613461', '22-95f4eb16f9'],
   'Con más de 25 años de trayectoria, Josep Toledano es referente en el bob en todas sus variantes. Formado en las mejores escuelas europeas, colabora habitualmente en pasarelas y editoriales de moda.'),
  ('melenas-midi', 'Melenas Midi', ['23-e562ef6006', '11-29bf630d22'],
   'El corte tendencia de la temporada. Longitudes intermedias con capas estratégicas para maximizar el movimiento.'),
  ('mullet', 'Mullet', ['24-90754edf91', '25-c3fb968a81'],
   'La apuesta más atrevida y contemporánea. Corte con personalidad para quienes marcan tendencia.'),
  ('butterfly', 'Butterfly', ['26-3ee88914db'],
   'Corte moderno de capas abiertas que enmarcan el rostro y aportan volumen y movimiento natural al cabello.'),
  ('curly-method', 'Curly Method', ['27-3025480480', '28-834fe4510f', '29-4624677551'],
   'Técnica especializada en rizado natural. Respetamos y realzamos tu textura con los productos adecuados.'),
  ('pixie', 'Pixie', ['30-6b8971a929', '31-5ae92c695a', '32-4f7d4cf2bf', '33-5ce42235f2'],
   'Corte corto estructurado con carácter. Atemporal, elegante y de fácil mantenimiento.'),
 ]),
 ('spa', 'Spa Capilar', [
  ('epres', 'Epres', ['34-83c419b402', '35-bfbf9c7346'],
   'Tratamiento regenerador de última generación. Reconstruye y fortalece la fibra capilar desde el interior para un cabello sano y lleno de vida.'),
  ('hidratacion-profunda', 'Hidratación Profunda', ['36-224e93982e', '37-5922764661'],
   'Nutrición intensiva con vitaminas y activos botánicos para cabellos secos, frágiles o con falta de luminosidad.'),
 ]),
 ('hombre', 'Corte Hombre', [
  ('corte-masculino', 'Corte Masculino', ['41-2748edf4ec', '42-f8d8aab1a8', '43-eac4004c52', '44-aae23b1098'],
   'Cortes con personalidad y precisión. Desde el clásico ejecutivo hasta el más contemporáneo y atrevido — siempre con la firma de Josep.'),
 ]),
]
NOVIAS = ('novias', 'Novias', ['38-ae32567b2b', '39-ca89acdfeb', '40-6af9c08ddd'],
  'Josep Toledano lleva más de dos décadas siendo el estilista de referencia para novias en Canarias. Cada peinado nupcial — y maquillaje — es un proyecto único: desde la primera prueba hasta el gran día, Josep y su equipo están a tu lado para que cada detalle sea perfecto.')

# frases extra por servicio, sacadas de la propia web (nada inventado)
EXTRA = {
 'color': 'Trabajamos el color con Pulp Riot, líder mundial en pigmentos, y cuidamos el cabello con MR Smith, línea botánica libre de sulfatos y parabenos.',
 'corte': 'Cada corte empieza con un diagnóstico personalizado: tu tipo de cabello, tu rostro y tu día a día. Tu transformación, diseñada a medida.',
 'spa': 'Productos ecológicos MR Smith, libres de sulfatos y parabenos, con packaging 100 % reciclable.',
 'hombre': '«El cabello de un hombre también cuenta su historia.» Cortes adaptados al estilo de vida de cada cliente, del clásico ejecutivo al editorial.',
 'novias': 'Desde la primera prueba hasta el gran día: peinado y maquillaje pensados para ti, tu vestido y tu boda.',
}
BOB_CITA = '«Cada bob es una obra de precisión. Clásico, asimétrico, francés o texturizado — el corte que nos define.»'

def img(n): return f'img/{n}.jpg'
def esc(s): return html.escape(s, quote=True)

VER = hashlib.md5(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'estilo.css'),'rb').read()).hexdigest()[:8]
HEAD = '''<!DOCTYPE html>
<html lang="es">
<head><meta name="robots" content="noindex">
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400&family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{base}estilo.css?v={ver}">
</head>
<body{bodycls}>
'''

def header(base, home=True):
    h = '' if home else base
    return f'''<header id="header">
  <a href="{base or './'}" class="logo"><img src="{base}img/logo-josep.png" alt="Josep Toledano · Peluquería Estudio"></a>
  <nav id="nav">
    <a href="{h}#nosotros">Nosotros</a><a href="{h}#servicios">Servicios</a><a href="{h}#novias" class="oro">Novias</a>
    <a href="{h}#escaparate">Escaparate</a><a href="{h}#contacto">Horario y contacto</a>
    <a href="{WA_CITA}" target="_blank" rel="noopener" class="btn">Reservar cita</a>
  </nav>
  <button class="burger" aria-label="Menú" onclick="document.getElementById('nav').classList.toggle('open')"><span></span><span></span><span></span></button>
</header>
'''

def footer(base, home=True):
    h = '' if home else base
    return f'''<footer>
  <div class="foot">
    <div><img src="{base}img/logo-josep.png" alt="Josep Toledano" class="foot-logo"><p>Peluquería Estudio · Santa Cruz de Tenerife</p></div>
    <div><h5>Visítanos</h5><p>Calle Villalba Hervás, 21<br>38002 Santa Cruz de Tenerife</p><p><a href="tel:+34648818382">{TEL}</a><br><a href="mailto:joseppeluqueros21@gmail.com">joseppeluqueros21@gmail.com</a></p></div>
    <div><h5>Horario</h5><p>Mar–Jue 10:00–18:00<br>Vie 10:00–19:00 · Sáb 10:00–14:00<br>Lunes y domingo cerrado</p></div>
    <div><h5>Síguenos</h5><p><a href="https://www.instagram.com/joseptoledano" target="_blank" rel="noopener">Instagram @joseptoledano</a><br><a href="https://www.facebook.com/joseptoledano" target="_blank" rel="noopener">Facebook</a></p></div>
  </div>
  <p class="foot-bottom">© 2026 Josep Toledano Peluquería · ★★★★★ 4,8 en Google (133 reseñas)</p>
</footer>
<a id="bar" href="{WA_CITA}" target="_blank" rel="noopener">Reservar cita por WhatsApp</a>
<script>
document.querySelectorAll('#nav a').forEach(a=>a.addEventListener('click',()=>document.getElementById('nav').classList.remove('open')));
addEventListener('scroll',()=>{{document.getElementById('header').classList.toggle('scrolled',scrollY>30);document.getElementById('bar').classList.toggle('on',scrollY>500)}},{{passive:true}});
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}}),{{threshold:.12}});
document.querySelectorAll('.rv').forEach(e=>io.observe(e));
</script>
</body></html>
'''

def card(slug, nombre, fotos, desc, base='', destacado=False):
    cls = 'card dest' if destacado else 'card'
    extra = f'<p class="cita">{BOB_CITA}</p>' if destacado else ''
    return f'''<a class="{cls} rv" href="{base}servicios/{slug}/">
  <div class="card-img"><img src="{base}{img(fotos[0])}" alt="{esc(nombre)} · Josep Toledano" loading="lazy"></div>
  <div class="card-body"><h3>{esc(nombre)}</h3><p>{esc(desc)}</p>{extra}<span class="ver">Ver servicio →</span></div>
</a>'''

def home():
    out = [HEAD.format(ver=VER, title='Josep Toledano | Peluquería Estudio – Santa Cruz de Tenerife', base='', bodycls=' class="home"'), header('')]
    out.append(f'''<section id="inicio">
  <img src="img/03-0c22c65fd6.png" alt="Josep Toledano · Peluquería Estudio">
</section>
<div class="hero-cta">
  <div class="btns"><a href="{WA_CITA}" target="_blank" rel="noopener" class="btn">Reservar cita</a><a href="#servicios" class="btn-line">Ver servicios</a></div>
  <p class="rating"><span>★★★★★</span> 4,8 en Google · 133 reseñas</p>
</div>

<section id="nosotros" class="wrap">
  <div class="nos rv">
    <div class="nos-fotos"><img src="img/04-76b2ad0c88.jpg" alt="Rubio de Josep Toledano" loading="lazy"><img src="img/01-a669984c2e.jpg" alt="El salón de Josep Toledano" loading="lazy"></div>
    <div class="nos-txt">
      <p class="label">Quiénes somos</p>
      <h2>El arte del cabello <em>perfecto</em></h2>
      <p>En Josep Toledano ofrecemos servicios personalizados contando con las últimas tendencias en color y cortes. Nuestro salón, ubicado en el corazón de Santa Cruz de Tenerife, es reconocido por su ambiente acogedor y sus resultados excepcionales.</p>
      <p>Con más de una década de trayectoria, somos referencia en colorimetría de alta gama, técnicas de rubios y tratamientos capilares de última generación para toda Canarias.</p>
    </div>
  </div>
  <div class="pilares rv">
    <div><span>01</span><h4>Colorimetría de autor</h4><p>Expertos en balayage, babylights y rubios platinos con Pulp Riot, líder mundial en pigmentos.</p></div>
    <div><span>02</span><h4>Productos ecológicos</h4><p>MR Smith: línea botánica libre de sulfatos y parabenos, con packaging 100 % reciclable.</p></div>
    <div><span>03</span><h4>Atención exclusiva</h4><p>Cada cliente recibe un diagnóstico personalizado. Tu transformación, diseñada a medida.</p></div>
  </div>
</section>

<section id="servicios" class="wrap">
  <div class="intro rv"><p class="label">Lo que hacemos</p><h2>Nuestros <em>servicios</em></h2>
  <p>Pulsa en cada servicio para ver fotos, en qué consiste y reservar tu cita.</p></div>
''')
    G = {g: (gn, its) for g, gn, its in GRUPOS}
    def grupo(gid, extra=''):
        gn, its = G[gid]
        s = f'<div class="grupo" id="g-{gid}"><h3 class="grupo-t rv">{esc(gn)}</h3><div class="grid grid-{gid}">'
        s += ''.join(card(sl, n, f, d, destacado=(sl == 'bob')) for sl, n, f, d in its) + extra + '</div></div>'
        return s
    def franja(sl, n, f, d, etiqueta, frase, base=''):
        return (f'<a class="franja rv" href="servicios/{sl}/"><div class="franja-img"><img src="{img(f[0])}" alt="{esc(n)} · Josep Toledano" loading="lazy"></div>'
                f'<div class="franja-txt"><p class="label">{etiqueta}</p><h3>{esc(n)}</h3><p>{esc(d)}</p><p class="cita">{frase}</p><span class="ver">Ver servicio →</span></div></a>')
    out.append(grupo('color'))
    gn, its = G['corte']; bob = its[0]
    out.append(f'<div class="grupo" id="g-corte"><h3 class="grupo-t rv">{esc(gn)}</h3>' + franja(*bob, 'Especialidad de la casa', BOB_CITA)
               + '<div class="grid grid-corte">' + ''.join(card(sl, n, f, d) for sl, n, f, d in its[1:]) + '</div></div>')
    out.append(grupo('spa'))
    gn, its = G['hombre']
    out.append(f'<div class="grupo" id="g-hombre"><h3 class="grupo-t rv">{esc(gn)}</h3>' + franja(*its[0], 'Corte masculino', '«El cabello de un hombre también cuenta su historia.»') + '</div>')
    out.append('</section>')
    n = NOVIAS
    out.append(f'''
<section id="novias">
  <div class="wrap">
    <div class="nov rv">
      <div class="nov-fotos"><img src="{img(n[2][0])}" alt="Josep Toledano peinando a una novia" loading="lazy"><img src="{img(n[2][1])}" alt="Novia de Josep Toledano" loading="lazy"><img src="{img(n[2][2])}" alt="Recogido de novia" loading="lazy"></div>
      <div class="nov-txt">
        <p class="label">Servicio exclusivo</p>
        <h2><em>Novias</em></h2>
        <p class="sub">El día más importante merece el mejor peinado</p>
        <p>{esc(n[3])}</p>
        <div class="stats"><div><b>+200</b><span>Novias</span></div><div><b>+25</b><span>Años</span></div><div><b>100 %</b><span>Personalizado</span></div></div>
        <div class="btns"><a class="btn" href="{wa('Hola, me gustaría informarme sobre el servicio de novias')}" target="_blank" rel="noopener">Consultar disponibilidad</a><a class="btn-line" href="servicios/novias/">Ver el servicio</a></div>
      </div>
    </div>
  </div>
</section>

<section id="escaparate"><div class="wrap esc">
  <div class="esc-img rv"><img src="img/45-2f1f89b48b.jpg" alt="Escaparate de Josep Toledano" loading="lazy"></div>
  <div class="esc-txt rv">
    <p class="label">Identidad visual</p>
    <h2>El <em>escaparate</em></h2>
    <p class="lead">Para Josep, el escaparate no es decoración — es un manifiesto.</p>
    <p>Viajero incansable, se inspira en Tokio, París o Nueva York para crear una propuesta visual que cambia cada temporada. Josep diseña cada nueva composición tras sus viajes por el mundo: neones, plantas tropicales, libros de arte, fotografías de moda — cada elemento cuenta una historia.</p>
    <p class="ciudades">Tokio · París · Nueva York</p>
    <p class="nota">Un escaparate que nunca se repite. Pásate por Villalba Hervás, 21 y descubre el de esta temporada.</p>
  </div>
</div></section>

<section id="galeria"><div class="wrap gal">
  <figure><img src="img/46-0d73abe139.jpg" alt="" loading="lazy"><figcaption><b>Color &amp; estilo</b>La personalidad hecha cabello</figcaption></figure>
  <figure><img src="img/47-e29671a349.jpg" alt="" loading="lazy"><figcaption><b>Textura natural</b>Belleza en su estado más puro</figcaption></figure>
  <figure><img src="img/48-5f7191e549.jpg" alt="" loading="lazy"><figcaption><b>Editorial</b>Arte, moda y actitud</figcaption></figure>
</div></section>

<section id="contacto" class="wrap">
  <div class="cont rv">
    <div>
      <p class="label">Tu próxima cita</p>
      <h2>Reserva tu cita <em>ahora</em></h2>
      <p>Escríbenos por WhatsApp o llámanos y encontramos el hueco perfecto para ti. Se recomienda reservar cita previa.</p>
      <div class="btns"><a class="btn" href="{WA_CITA}" target="_blank" rel="noopener">Reservar por WhatsApp</a><a class="btn-line" href="tel:+34648818382">Llamar al {TEL}</a></div>
      <p class="dir"><b>Calle Villalba Hervás, 21</b> · 38002 Santa Cruz de Tenerife · <a href="https://www.google.com/maps/place/Josep+Toledano/@28.4679127,-16.2504295,17z" target="_blank" rel="noopener">Abrir en Google Maps</a></p>
    </div>
    <div class="horario">
      <h3>Horario</h3>
      <dl><dt>Lunes</dt><dd class="c">Cerrado</dd><dt>Martes</dt><dd>10:00 – 18:00</dd><dt>Miércoles</dt><dd>10:00 – 18:00</dd><dt>Jueves</dt><dd>10:00 – 18:00</dd><dt>Viernes</dt><dd>10:00 – 19:00</dd><dt>Sábado</dt><dd>10:00 – 14:00</dd><dt>Domingo</dt><dd class="c">Cerrado</dd></dl>
    </div>
  </div>
</section>
''')
    out.append(footer(''))
    return ''.join(out)

def pagina(slug, nombre, fotos, desc, grupo, gnombre, otros):
    base = '../../'
    txt_wa = wa('Hola, me gustaría informarme sobre el servicio de novias') if slug == 'novias' else wa(f'Hola, me gustaría reservar {nombre} en Josep Toledano')
    extra = EXTRA.get(grupo, '')
    cita = f'<p class="cita">{BOB_CITA}</p>' if slug == 'bob' else ''
    thumbs = ''.join(f'<button onclick="document.getElementById(\'principal\').src=this.dataset.src" data-src="{base}{img(f)}"><img src="{base}{img(f)}" alt="" loading="lazy"></button>' for f in fotos) if len(fotos) > 1 else ''
    otros_html = ''.join(f'<a href="{base}servicios/{s}/"><img src="{base}{img(fs[0])}" alt="" loading="lazy"><span>{esc(n)}</span></a>' for s, n, fs, _ in otros)
    return (HEAD.format(ver=VER, title=f'{nombre} | Josep Toledano – Peluquería en Santa Cruz de Tenerife', base=base, bodycls=' class="svc-page"') + header(base, home=False) + f'''
<main class="wrap svc">
  <p class="migas"><a href="{base}">Inicio</a> · <a href="{base}#servicios">Servicios</a> · {esc(gnombre)}</p>
  <div class="svc-grid">
    <div class="svc-fotos">
      <img id="principal" src="{base}{img(fotos[0])}" alt="{esc(nombre)} · Josep Toledano">
      <div class="thumbs">{thumbs}</div>
    </div>
    <div class="svc-txt">
      <p class="label">{esc(gnombre)}</p>
      <h1>{esc(nombre)}</h1>
      <p class="lead">{esc(desc)}</p>
      {cita}
      <p>{esc(extra)}</p>
      <div class="reserva">
        <a class="btn" href="{txt_wa}" target="_blank" rel="noopener">{'Consultar disponibilidad' if slug == 'novias' else 'Reservar cita'}</a>
        <p>o llámanos al <a href="tel:+34648818382">{TEL}</a></p>
        <p class="nota">Calle Villalba Hervás, 21 · Santa Cruz de Tenerife<br>Mar–Jue 10:00–18:00 · Vie 10:00–19:00 · Sáb 10:00–14:00</p>
      </div>
    </div>
  </div>
  <div class="otros"><h2>{'Otros <em>servicios</em>' if slug == 'novias' else 'Otros servicios de <em>' + esc(gnombre.lower()) + '</em>'}</h2><div class="otros-grid">{otros_html}</div>
  <p class="todos"><a class="btn-line" href="{base}#servicios">Ver todos los servicios</a></p></div>
</main>
''' + footer(base, home=False))

def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    if not os.path.exists('index.backup-7dic.html') and os.path.exists('index.html'):
        shutil.copy('index.html', 'index.backup-7dic.html')
    open('index.html', 'w').write(home())
    if os.path.exists('servicios'): shutil.rmtree('servicios')
    todos = [(g, gn, it) for g, gn, its in GRUPOS for it in its]
    for g, gn, (slug, nombre, fotos, desc) in todos:
        otros = [it for gg, _, it in todos if gg == g and it[0] != slug] or [it for gg, _, it in todos if gg != g][:4]
        os.makedirs(f'servicios/{slug}', exist_ok=True)
        open(f'servicios/{slug}/index.html', 'w').write(pagina(slug, nombre, fotos, desc, g, gn, otros[:4]))
    s, n, f, d = NOVIAS
    os.makedirs('servicios/novias', exist_ok=True)
    otros = [it for gg, _, it in todos if gg in ('corte', 'color')][:4]
    open('servicios/novias/index.html', 'w').write(pagina(s, n, f, d, 'novias', 'Novias', otros))
    print('ok', len(todos) + 1, 'páginas de servicio')

if __name__ == '__main__':
    main()
