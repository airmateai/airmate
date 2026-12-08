#!/usr/bin/env python3
"""Costa Norte · genera la web lista para su dominio (www.escueladesurfcostanorte.com) en ~/Desktop/Negocio-Airmate/costanorte-dominio.

Qué hace:
  - copia costanorte/ (todas las páginas e idiomas) y la reserva de clases (costa-norte-reservas.html);
  - cambia https://airmate.es/costanorte/ por el dominio, quita el noindex y añade canonical donde falte;
  - crea robots.txt, sitemap.xml, CNAME y .nojekyll (GitHub Pages);
  - crea páginas de redirección en las direcciones de la web vieja (WordPress) para no perder lo que ya posiciona;
  - crea /aviso-legal/ y /cookies/ con los textos legales de su web actual (titular EMBARCACION NORTE S.L.).
La webcam vieja (cámara http) está caída: su URL redirige a la portada.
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
    # posts y categorías del WordPress viejo (indexados en www) → web nueva
    'quieres-ganar-una-tabla-de-surf-up-surfboard/': '',
    'rip-curl-gromsearch-vuelve-san-vicente/': '',
    'gran-espectaculo-rip-curl-gromsearch/': '',
    'unete-al-club-costa-norte/': '#team',
    'sorteo-gana-un-traje-de-surf-rip-curl-e7/': '',
    'gana-skate-una-mochila-miller/': '',
    '5-cosas-no-te-puedes-perder-sanvi/': '',
    'feliz-navidad/': '',
    'tom-curren-ataca-nuevo/': '',
    'ven-surfear-puente-diciembre/': 'surf-camps/',
    'norrys-surfboards/': '#tienda',
    'ropa-costa-norte/': '#tienda',
    'clinic-surfing-aitor-francesena/': '',
    'gana-una-tabla-de-surf/': '',
    'oferta-surfcamp/': 'surf-camps/',
    '10-ideas-regalar-estas-navidades/': '',
    'black-friday-costa-norte/': '',
    '5-cosas-visitar-san-vicente-la-barquera/': '',
    'otono-mola-en-costa-norte/': '',
    'las-mejores-promesas-del-surf-europeo-competiran-online-rip-curl-gromsearch-2020/': '',
    'llegan-las-rebajas-costa-norte/': '',
    'gana-una-tabla-surf-una-camiseta-costa-norte/': '',
    'rip-curl-e7-disenado-campeones-del-mundo/': '',
    'protocolo-seguridad-covid19-costa-norte/': '',
    'abierto-por-desescalada/': '',
    'podemos-coger-coche-surfear/': '',
    'training-en-casa-con-mick-fanning/': '',
    'surfers-para-pasar-la-cuarentena/': '',
    'recetas-caseras-cocktails-surferos/': '',
    'tres-surfers-suances-atrapados-el-salvador-coronavirus/': '',
    'shaka-remedio-del-coronavirus/': '',
    '10-peliculones-surfing-epicos-ver-online/': '',
    'concurso-rip-curl-next-tide/': '',
    'ideas-ultima-hora-regalar-navidad/': '',
    'blog-surf-costanorte/': '',
    'ofertas/': 'surf-camps/',
    'gromsearch/': '',
    'webcam-sanvicente-barquera/': '',  # cámara caída; antes apuntaba al WP viejo y hacía bucle
    # 7-dic: 404 que salían en Search Console
    'clases-sup-santander/': 'clases-de-sup/',
    'clases-sup/': 'clases-de-sup/',
    'surfcamp-san-vicente-de-la-barquera/': 'surf-camps/',
    'surfbar/': '',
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
INDEXNOW = 'fdeb7df69b8609b0ba7a08ee2846b766'  # clave IndexNow (Bing, ChatGPT): avisar con indexnow.py
open(os.path.join(OUT, INDEXNOW + '.txt'), 'w').write(INDEXNOW)
shutil.copy(os.path.join(AQUI, 'llms.txt'), os.path.join(OUT, 'llms.txt'))  # resumen para IAs (ChatGPT, Gemini, Perplexity)
open(os.path.join(OUT, '.nojekyll'), 'w').write('')
open(os.path.join(OUT, 'google2478f2a3afcea1ec.html'), 'w').write('google-site-verification: google2478f2a3afcea1ec.html')  # Search Console (airmateai) — NO borrar
open(os.path.join(OUT, '404.html'), 'w').write(stub(''))  # cualquier URL vieja desconocida → portada
print(len(set(paginas)), 'páginas en el sitemap ·', len(REDIRECCIONES), 'redirecciones ·', OUT)
