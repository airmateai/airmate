#!/usr/bin/env python3
"""Quita los datos estructurados (en español) de las páginas de surf camp traducidas. Ejecutar después de costanorte-idiomas/build.py."""
import os, re, glob
WEB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'costanorte')
n = 0
for l in ['en', 'fr', 'de', 'it', 'nl', 'ar']:
    for p in glob.glob(os.path.join(WEB, l, 'surf-camps', '*', 'index.html')) + [os.path.join(WEB, l, x, 'index.html') for x in ('clases-de-surf', 'clases-de-sup', 'san-vicente-de-la-barquera')]:
        t = open(p, encoding='utf8').read()
        t2 = re.sub(r'\s*<script type="application/ld\+json">.*?</script>', '', t, flags=re.S)
        if t2 != t: open(p, 'w', encoding='utf8').write(t2); n += 1
print(n, 'páginas limpiadas')
