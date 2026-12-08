"""Avisa a Bing (y por tanto a ChatGPT/Copilot) vía IndexNow de todas las URLs del sitemap. uso: python3 indexnow.py"""
import json, re, urllib.request
K = 'fdeb7df69b8609b0ba7a08ee2846b766'; H = 'www.escueladesurfcostanorte.com'
sm = urllib.request.urlopen(f'https://{H}/sitemap.xml').read().decode()
urls = re.findall(r'<loc>([^<]+)</loc>', sm)
body = json.dumps({'host': H, 'key': K, 'keyLocation': f'https://{H}/{K}.txt', 'urlList': urls}).encode()
r = urllib.request.urlopen(urllib.request.Request('https://api.indexnow.org/indexnow', body, {'Content-Type': 'application/json; charset=utf-8'}))
print(r.status, len(urls), 'URLs')
