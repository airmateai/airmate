#!/usr/bin/env python3
"""Costa Norte · genera la web lista para su dominio (www.escueladesurfcostanorte.com) en ~/Desktop/Negocio-Airmate/costanorte-dominio.

Qué hace:
  - copia costanorte/ (todas las páginas e idiomas) y la reserva de clases (costa-norte-reservas.html);
  - cambia https://airmate.es/costanorte/ por el dominio, quita el noindex y añade canonical donde falte;
  - crea robots.txt, sitemap.xml, CNAME y .nojekyll (GitHub Pages);
  - crea páginas de redirección en las direcciones de la web vieja (WordPress) para no perder lo que ya posiciona;
  - crea /aviso-legal/ y /cookies/ con los textos legales de su web actual (titular EMBARCACION NORTE S.L.).
La webcam se queda en el servidor actual (escueladesurfcostanorte.com sin www), porque la cámara va por http.
Uso: python3 dominio.py   (necesita la carpeta scratchpad con old_aviso-legal.html y old_cookies.html, o las copias en legal/)
"""
import os, re, shutil, html, datetime

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.join(AQUI, '..')
WEB = os.path.join(REPO, 'costanorte')
OUT = os.path.expanduser('~/Desktop/Negocio-Airmate/costanorte-dominio')
DOM = 'https://www.escueladesurfcostanorte.com/'
VIEJO = 'https://airmate.es/costanorte/'

# dirección vieja de WordPress → dirección nueva
REDIRECCIONES = {
    'surf-camp/': 'surf-camps/', 'reservar-surf-camp/': 'apartamentos/?surfcamp=1#buscar',
    
    'reservar-clases-de-surf/': 'costa-norte-reservas.html', 'reservar-clases-de-sup/': 'costa-norte-reservas.html',
    'reservar-clases-stand-up-paddle/': 'costa-norte-reservas.html',
    'alojamientos/': 'apartamentos/', 'historia/': '#historia', 'contacto/': '#visita',
    'surf-shop/': '#tienda', 'alquiler-de-material/': '#tienda', 'surf-team/': '#team', 'surf-team-2/': '#team',
    'gracias/': '', 'blog/': '',
    'webcam-sanvicente-barquera/': 'https://escueladesurfcostanorte.com/webcam-sanvicente-barquera/',
}

def stub(destino):
    url = destino if destino.startswith('http') else DOM + destino
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Costa Norte</title>
<link rel="canonical" href="{html.escape(url)}"><meta name="robots" content="noindex, follow">
<meta http-equiv="refresh" content="0; url={html.escape(url)}"></head>
<body><p><a href="{html.escape(url)}">Costa Norte Surf Center</a></p><script>location.replace({url!r})</script></body></html>
'''

def legal(titulo, cuerpo):
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo} · Costa Norte</title><link rel="icon" href="../img/logo-negro.png">
<style>body{{font:16px/1.6 system-ui,sans-serif;max-width:760px;margin:40px auto;padding:0 20px;color:#14232b}}a{{color:#007783}}</style></head>
<body><p><a href="../">← Costa Norte</a></p><h1>{titulo}</h1>{cuerpo}</body></html>
'''

def texto_legal(ruta):
    t = open(ruta, encoding='utf8', errors='ignore').read()
    m = re.search(r'<(main|article)[^>]*>(.*?)</\1>', t, re.S)
    t = m.group(2) if m else t
    t = re.sub(r'<script.*?</script>|<style.*?</style>|<form.*?</form>', '', t, flags=re.S)
    t = re.sub(r'</?(div|span|section|figure|img|a)[^>]*>', '', t)
    t = re.sub(r'\s(class|style|id|data-[a-z-]+)="[^"]*"', '', t)
    return t.replace('escueladesurfcostarnorte', 'escueladesurfcostanorte')

if os.path.exists(OUT):
    for n in os.listdir(OUT):
        if n == '.git': continue
        p = os.path.join(OUT, n); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
else:
    os.makedirs(OUT)
for n in os.listdir(WEB):
    s = os.path.join(WEB, n); d = os.path.join(OUT, n)
    shutil.copytree(s, d) if os.path.isdir(s) else shutil.copy2(s, d)
for n in ['costa-norte-reservas.html', 'costa-norte-logo.png']:
    shutil.copy2(os.path.join(REPO, n), os.path.join(OUT, n))

paginas = []
for raiz, _, fich in os.walk(OUT):
    for f in fich:
        if not f.endswith(('.html', '.js', '.css', '.json')): continue
        p = os.path.join(raiz, f); t = open(p, encoding='utf8').read()
        t2 = t.replace(VIEJO, DOM)
        t2 = t2.replace('https://www.escueladesurfcostanorte.com/aviso-legal/', '/aviso-legal/').replace('https://www.escueladesurfcostanorte.com/cookies/', '/cookies/')
        if f.endswith('.html'):
            t2 = re.sub(r'\s*<meta[^>]*noindex, nofollow[^>]*>', '', t2)
            rel = os.path.relpath(p, OUT).replace(os.sep, '/')
            url = DOM + (rel[:-10] if rel.endswith('index.html') else rel)
            if '<link rel="canonical"' not in t2 and 'checkin' not in rel:
                t2 = t2.replace('</title>', f'</title>\n<link rel="canonical" href="{url}">', 1)
            if 'checkin' in rel:
                t2 = t2.replace('<head>', '<head>\n<meta name="robots" content="noindex">', 1)
            else:
                paginas.append(url)
        if t2 != t: open(p, 'w', encoding='utf8').write(t2)

for viejo, nuevo in REDIRECCIONES.items():
    d = os.path.join(OUT, viejo); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(stub(nuevo))

SCR = '/private/tmp/claude-501/-Users-fabiobuenogalarza/94edee31-73c0-46e0-8bf1-0791e527a2e3/scratchpad/berria/'
LEG = os.path.join(AQUI, 'legal'); os.makedirs(LEG, exist_ok=True)
for slug, tit in [('aviso-legal', 'Aviso legal'), ('cookies', 'Política de cookies')]:
    src = os.path.join(LEG, f'old_{slug}.html')
    if not os.path.exists(src) and os.path.exists(SCR + f'old_{slug}.html'): shutil.copy2(SCR + f'old_{slug}.html', src)
    d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(legal(tit, texto_legal(src)))
    paginas.append(DOM + slug + '/')

import estandares
res = estandares.aplicar(OUT, DOM)
paginas.append(DOM + 'privacidad/')
print('estándares:', res)

hoy = datetime.date.today().isoformat()
open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{u}</loc><lastmod>{hoy}</lastmod></url>\n' for u in sorted(set(paginas))) + '</urlset>\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /checkin/\nSitemap: {DOM}sitemap.xml\n')
open(os.path.join(OUT, 'CNAME'), 'w').write('www.escueladesurfcostanorte.com\n')
open(os.path.join(OUT, '.nojekyll'), 'w').write('')
print(len(set(paginas)), 'páginas en el sitemap ·', len(REDIRECCIONES), 'redirecciones ·', OUT)
