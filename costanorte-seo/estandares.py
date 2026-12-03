#!/usr/bin/env python3
"""Costa Norte · último paso de dominio.py: deja la web del dominio cumpliendo los estándares.

  - /privacidad/ (RGPD) y /cookies/ reescrita con lo que la web usa de verdad;
  - aviso de cookies (7 idiomas) que solo carga Google Tag Manager (GTM-W3PD9VX) si se acepta;
  - fuentes servidas desde la propia web (sin Google Fonts);
  - textos alternativos en las fotos, etiquetas para compartir (og:*), títulos y descripciones a medida.
Se ejecuta solo desde dominio.py:  estandares.aplicar(OUT, DOM)
"""
import os, re, shutil, html, glob
from bs4 import BeautifulSoup

AQUI = os.path.dirname(os.path.abspath(__file__))
GTM = 'GTM-W3PD9VX'
EMPRESA = dict(nombre='EMBARCACION NORTE S.L.', cif='B39762695',
               dir='Avda. Francisco Giner de los Ríos, 46, 39540 San Vicente de la Barquera (Cantabria)',
               tel='942 712 504', email='costanorte-escueladesurf@hotmail.com')
FOTO = {'es': 'foto', 'en': 'photo', 'fr': 'photo', 'de': 'Foto', 'nl': 'foto', 'it': 'foto', 'ar': 'صورة'}
LOCALE = {'es': 'es_ES', 'en': 'en_GB', 'fr': 'fr_FR', 'de': 'de_DE', 'nl': 'nl_NL', 'it': 'it_IT', 'ar': 'ar_AR'}
PRIV = {'Privacidad', 'Privacy', 'Confidentialité', 'Datenschutz', 'الخصوصية'}

CONSENT_JS = r"""(function(){
var K='cn_consent',GTM='%GTM%';
var T={es:['Usamos cookies propias para que la web funcione y, si aceptas, cookies de Google para medir las visitas y nuestros anuncios.','Aceptar','Rechazar','Más información'],
en:['We use our own cookies to run the site and, if you accept, Google cookies to measure visits and our ads.','Accept','Reject','More information'],
fr:['Nous utilisons nos propres cookies pour faire fonctionner le site et, si vous acceptez, des cookies Google pour mesurer les visites et nos annonces.','Accepter','Refuser','En savoir plus'],
de:['Wir nutzen eigene Cookies für den Betrieb der Website und, wenn Sie zustimmen, Google-Cookies zur Messung von Besuchen und Anzeigen.','Akzeptieren','Ablehnen','Mehr erfahren'],
nl:['We gebruiken eigen cookies om de site te laten werken en, als je akkoord gaat, Google-cookies om bezoeken en advertenties te meten.','Accepteren','Weigeren','Meer informatie'],
it:['Usiamo cookie nostri per far funzionare il sito e, se accetti, cookie di Google per misurare le visite e i nostri annunci.','Accetta','Rifiuta','Maggiori informazioni'],
ar:['نستخدم ملفات تعريف الارتباط الخاصة بنا لتشغيل الموقع، وإذا وافقت، ملفات Google لقياس الزيارات وإعلاناتنا.','قبول','رفض','مزيد من المعلومات']};
function gtm(){if(window.__cnGtm)return;window.__cnGtm=1;window.dataLayer=window.dataLayer||[];
window.dataLayer.push({'gtm.start':Date.now(),event:'gtm.js'});var s=document.createElement('script');s.async=1;
s.src='https://www.googletagmanager.com/gtm.js?id='+GTM;document.head.appendChild(s);}
function quitar(){var b=document.getElementById('cn-cookies');if(b)b.remove();}
function banner(){quitar();var l=(document.documentElement.lang||'es').slice(0,2),t=T[l]||T.es;
var b=document.createElement('div');b.id='cn-cookies';b.setAttribute('role','dialog');b.setAttribute('aria-label','Cookies');
b.innerHTML='<p></p><div><button type="button" data-v="no"></button><button type="button" data-v="si"></button></div>';
var p=b.querySelector('p');p.textContent=t[0]+' ';var a=document.createElement('a');a.href='/cookies/';a.textContent=t[3];p.appendChild(a);
var bt=b.querySelectorAll('button');bt[0].textContent=t[2];bt[1].textContent=t[1];
b.addEventListener('click',function(e){var v=e.target.getAttribute('data-v');if(!v)return;
try{localStorage.setItem(K,v)}catch(_){}quitar();if(v==='si')gtm();});
document.body.appendChild(b);}
window.cnCookies=banner;
var v=null;try{v=localStorage.getItem(K)}catch(_){}
if(v==='si')gtm();else if(v!=='no'){if(document.body)banner();else document.addEventListener('DOMContentLoaded',banner);}
})();
""".replace('%GTM%', GTM)

CONSENT_CSS = """#cn-cookies{position:fixed;left:16px;right:16px;bottom:16px;z-index:9999;max-width:560px;margin:0 auto;background:#14232b;color:#fff;
border-radius:12px;padding:16px 18px;font:14px/1.5 system-ui,sans-serif;box-shadow:0 8px 30px rgba(0,0,0,.25)}
#cn-cookies p{margin:0 0 12px}#cn-cookies a{color:#8fd6dc}
#cn-cookies div{display:flex;gap:10px;justify-content:flex-end;flex-wrap:wrap}
#cn-cookies button{font:600 14px system-ui,sans-serif;border-radius:8px;padding:9px 16px;cursor:pointer;border:1px solid #fff;background:transparent;color:#fff}
#cn-cookies button[data-v=si]{background:#fff;color:#14232b}
"""


def pagina_legal(titulo, desc, cuerpo):
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo} · Costa Norte</title><meta name="description" content="{html.escape(desc)}"><link rel="icon" href="/img/logo-negro.png">
<style>body{{font:16px/1.6 system-ui,sans-serif;max-width:760px;margin:40px auto;padding:0 20px;color:#14232b}}a{{color:#007783}}h2{{font-size:1.15rem;margin-top:2em}}
button{{font:600 15px system-ui,sans-serif;padding:10px 16px;border-radius:8px;border:1px solid #14232b;background:#fff;cursor:pointer}}</style></head>
<body><p><a href="/">← Costa Norte</a></p><h1>{titulo}</h1>{cuerpo}</body></html>
'''


def privacidad():
    e = EMPRESA
    return pagina_legal('Política de privacidad', 'Cómo trata Costa Norte (Embarcacion Norte S.L.) tus datos personales y cómo ejercer tus derechos.', f'''
<h2>Quién es el responsable de tus datos</h2>
<p>{e["nombre"]} · CIF {e["cif"]}<br>{e["dir"]}<br>Teléfono {e["tel"]} · <a href="mailto:{e["email"]}">{e["email"]}</a></p>
<h2>Qué datos tratamos</h2>
<p>Los que nos das al reservar una clase, un surf camp o un apartamento, al pedir presupuesto o al escribirnos: nombre, email, teléfono, fechas, número de personas, comentarios y, si pagas por transferencia, el justificante de pago.</p>
<h2>Para qué los usamos y con qué base legal</h2>
<ul>
<li><b>Gestionar tu reserva o tu consulta</b> y avisarte de cambios (por ejemplo, si el mar obliga a mover una clase). Base legal: el contrato o las medidas previas que nos pides.</li>
<li><b>Cumplir obligaciones legales</b>, como la facturación o el registro de viajeros en los alojamientos. Base legal: obligación legal.</li>
<li><b>Medir las visitas y nuestros anuncios</b> con herramientas de Google, solo si aceptas las cookies. Base legal: tu consentimiento, que puedes retirar cuando quieras.</li>
</ul>
<p>No vendemos tus datos ni tomamos decisiones automatizadas sobre ti.</p>
<h2>Cuánto tiempo los guardamos</h2>
<p>Mientras dure la reserva o la relación con nosotros y, después, el tiempo que exija la ley (por ejemplo, la normativa fiscal o de registro de viajeros). Si solo nos escribiste para preguntar, los borramos cuando ya no hacen falta para responderte.</p>
<h2>Quién más los puede tratar</h2>
<p>Proveedores que nos prestan un servicio y solo pueden usar los datos para eso: el alojamiento de la web, la base de datos de reservas, el envío de emails y, si aceptas las cookies, Google. Algunos están fuera de la Unión Europea; en ese caso la transferencia se hace con las garantías que exige el RGPD (cláusulas contractuales tipo o el Marco de Privacidad de Datos UE-EE. UU.). También los comunicamos a las administraciones cuando la ley lo exige.</p>
<h2>Tus derechos</h2>
<p>Puedes pedir acceso, rectificación, supresión, oposición, limitación del tratamiento y portabilidad de tus datos, y retirar tu consentimiento, escribiendo a <a href="mailto:{e["email"]}">{e["email"]}</a>. Si crees que no hemos tratado bien tus datos, puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es">www.aepd.es</a>).</p>
<p><a href="/aviso-legal/">Aviso legal</a> · <a href="/cookies/">Política de cookies</a></p>''')


def cookies():
    return pagina_legal('Política de cookies', 'Qué cookies usa la web de Costa Norte y cómo aceptarlas, rechazarlas o cambiar tu elección.', f'''
<p>Las cookies y tecnologías parecidas (como el almacenamiento local del navegador) guardan pequeños datos en tu dispositivo. Esta web usa estas:</p>
<h2>Necesarias (siempre activas)</h2>
<p>Guardan tu elección de cookies y datos de la reserva que estás haciendo (fechas, apartamento elegido) para que el proceso funcione. No sirven para seguirte y no necesitan tu consentimiento.</p>
<h2>Analítica y publicidad (solo si aceptas)</h2>
<p>Google Tag Manager carga Google Analytics y Google Ads para saber cuántas personas visitan la web, de dónde vienen y si nuestros anuncios funcionan (por ejemplo, si alguien reserva o nos llama después de ver uno). Las pone Google LLC; puedes ver cómo trata los datos en <a href="https://policies.google.com/technologies/cookies?hl=es">su política de cookies</a>. Si no las aceptas, no se cargan.</p>
<h2>Vídeos</h2>
<p>Los vídeos de YouTube solo se cargan cuando pulsas «reproducir», y lo hacen en el modo de privacidad mejorada de YouTube (youtube-nocookie.com).</p>
<h2>Cambiar tu elección</h2>
<p><button type="button" onclick="window.cnCookies&&window.cnCookies()">Configurar cookies</button></p>
<p>También puedes borrar o bloquear las cookies desde la configuración de tu navegador.</p>
<p><a href="/aviso-legal/">Aviso legal</a> · <a href="/privacidad/">Política de privacidad</a></p>''')


def recorta(t, n):
    if len(t) <= n: return t
    c = t[:n - 1].rsplit(' ', 1)[0].rstrip(' ,.;:·—-')
    return c + '…'


def aplicar(OUT, DOM):
    # fuentes propias, script y estilos del aviso
    shutil.copytree(os.path.join(AQUI, 'fuentes'), os.path.join(OUT, 'fuentes'), dirs_exist_ok=True)
    open(os.path.join(OUT, 'js', 'consent.js'), 'w').write(CONSENT_JS)
    open(os.path.join(OUT, 'consent.css'), 'w').write(CONSENT_CSS)
    for slug, contenido in [('privacidad', privacidad()), ('cookies', cookies())]:
        d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w').write(contenido)

    n = dict(paginas=0, alt=0, og=0, titulos=0, desc=0)
    for p in glob.glob(os.path.join(OUT, '**', '*.html'), recursive=True):
        t = open(p, encoding='utf8').read()
        if 'http-equiv="refresh"' in t: continue
        rel = os.path.relpath(p, OUT).replace(os.sep, '/')
        s = BeautifulSoup(t, 'html.parser')
        if not s.head: continue
        n['paginas'] += 1
        lang = ((s.html.get('lang') if s.html else None) or 'es')[:2]

        # fuentes de Google → propias
        for l in s.find_all('link', href=True):
            h = l['href']
            if 'fonts.googleapis.com/css' in h: l['href'] = '/fuentes/fuentes.css'
            elif l.get('rel') and 'preconnect' in l['rel'] and ('fonts.g' in h): l.decompose()
        vistas = set()
        for l in s.find_all('link', href='/fuentes/fuentes.css'):
            if '1' in vistas: l.decompose()
            vistas.add('1')

        # privacidad
        for a in s.find_all('a', href='/aviso-legal/'):
            if a.get_text(strip=True) in PRIV: a['href'] = '/privacidad/'

        # aviso de cookies (no en el check-in interno)
        if 'checkin' not in rel and not s.find('script', src='/js/consent.js'):
            s.head.append(s.new_tag('link', rel='stylesheet', href='/consent.css'))
            s.head.append(s.new_tag('script', src='/js/consent.js', defer=None))

        # textos alternativos
        h1 = s.find('h1'); h1t = h1.get_text(' ', strip=True) if h1 else 'Costa Norte'
        cuenta = {}
        for im in s.find_all('img'):
            if im.get('alt'): continue
            src = im.get('src', '')
            if 'logo' in src: im['alt'] = 'Costa Norte'; n['alt'] += 1; continue
            if 'airmate' in src: im['alt'] = 'Airmate'; n['alt'] += 1; continue
            if '/apt/' not in src and 'img/' not in src: continue
            if any(x.get('aria-hidden') == 'true' for x in im.parents if hasattr(x, 'get')): continue
            nombre = None
            for x in im.parents:
                if hasattr(x, 'get') and x.get('data-nombre'): nombre = x['data-nombre']; break
                if getattr(x, 'name', None) in ('article', 'li', 'a'):
                    hh = x.find(['h2', 'h3', 'h4'])
                    if hh: nombre = hh.get_text(' ', strip=True); break
            nombre = nombre or h1t
            cuenta[nombre] = cuenta.get(nombre, 0) + 1
            im['alt'] = f'{nombre} · {FOTO.get(lang, "foto")} {cuenta[nombre]}'
            n['alt'] += 1

        # título y descripción
        if s.title and s.title.string:
            ti = s.title.string.strip()
            if len(ti) > 65 and ti.endswith(' | Costa Norte'):
                ti = ti[:-len(' | Costa Norte')]; s.title.string = ti; n['titulos'] += 1
            if len(ti) > 65 and ', San Vicente de la Barquera' in ti:
                s.title.string = ti.replace(', San Vicente de la Barquera', ''); n['titulos'] += 1
        d = s.find('meta', attrs={'name': 'description'})
        if d and len(d.get('content', '')) > 160:
            d['content'] = recorta(d['content'], 158); n['desc'] += 1

        # etiquetas para compartir
        if 'checkin' not in rel and not s.find('meta', property='og:image'):
            url = DOM + (rel[:-10] if rel.endswith('index.html') else rel)
            img = None
            v = s.find('video', poster=True)
            if v: img = v['poster']
            else:
                for im in s.find_all('img', src=True):
                    if 'logo' not in im['src'] and 'airmate' not in im['src'] and 'marcas' not in im['src']:
                        img = im['src']; break
            img = img or 'img/hero-video.jpg'
            if not img.startswith('http'):
                img = DOM + os.path.normpath(os.path.join(os.path.dirname(rel), img)).replace(os.sep, '/').lstrip('./')
            tags = [('og:type', 'website'), ('og:site_name', 'Costa Norte'), ('og:url', url),
                    ('og:title', s.title.string.strip() if s.title and s.title.string else 'Costa Norte'),
                    ('og:description', d['content'] if d else ''), ('og:image', img), ('og:locale', LOCALE.get(lang, 'es_ES'))]
            for k, val in tags:
                if val and not s.find('meta', property=k): s.head.append(s.new_tag('meta', property=k, content=val))
            if not s.find('meta', attrs={'name': 'twitter:card'}):
                s.head.append(s.new_tag('meta', attrs={'name': 'twitter:card', 'content': 'summary_large_image'}))
            n['og'] += 1

        # cache_busting: versión por contenido en los .css/.js propios, para que nadie vea la versión vieja
        for tag, at in (('link', 'href'), ('script', 'src')):
            for el in s.find_all(tag):
                u = el.get(at, '')
                if not u or u.startswith(('http', '//')) or not u.split('?')[0].endswith(('.css', '.js')): continue
                f = os.path.normpath(os.path.join(OUT, os.path.dirname(rel), u.split('?')[0])) if not u.startswith('/') else os.path.join(OUT, u.split('?')[0].lstrip('/'))
                if os.path.exists(f):
                    import hashlib
                    el[at] = u.split('?')[0] + '?v=' + hashlib.md5(open(f, 'rb').read()).hexdigest()[:8]
        open(p, 'w', encoding='utf8').write(str(s))
    return n
