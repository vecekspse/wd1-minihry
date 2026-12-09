"""Ověří hlášky kol K2 a K3 proti validator.w3.org.

Hra má vlastní zjednodušenou kontrolu. Tenhle skript pošle rozbité kódy z kol veřejnému validátoru
(jen vymyšlený text ze hry) a porovná jeho odpověď s hláškami ve hře.
Posílá jeden požadavek za 12 sekund a při první odmítnuté odpovědi (například HTTP 429) skončí.

Spuštění:  python over_w3c.py
Proměnná CHROME může ukázat na Chrome, když ho Playwright nenajde sám.
"""
import json, os, time, urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright

HRA = (Path(__file__).resolve().parent.parent / 'index.html').as_uri()

with sync_playwright() as pw:
    kw = {'executable_path': os.environ['CHROME']} if os.environ.get('CHROME') else {}
    b = pw.chromium.launch(**kw)
    p = b.new_page()
    p.goto(HRA)
    pripady = p.evaluate("""() => {
      const U = __utulek, out = {};
      for (const id of ['K1', 'K2', 'K3']) {
        const m = U.KOLA[id], start = U.vychozi(m);
        const doc = U.dokument(m, start);
        out[id] = { doc, hra: U.validuj(doc).map(x => [x.typ, x.radek, x.en]) };
      }
      return out;
    }""")
    b.close()

rozdily = 0
for ident, v in pripady.items():
    req = urllib.request.Request('https://validator.w3.org/nu/?out=json', data=v['doc'].encode(),
                                 headers={'Content-Type': 'text/html; charset=utf-8', 'User-Agent': 'html-check'})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=30))
    except urllib.error.HTTPError as e:
        print(f'{ident}: validátor odmítl požadavek (HTTP {e.code}), zkus to později.')
        raise SystemExit(2)
    w3c = [['warning' if m['type'] == 'info' else m['type'], m.get('lastLine'), m['message']] for m in d['messages'] if m['type'] == 'error' or m.get('subType') == 'warning']
    if w3c == v['hra']:
        print(f'{ident}: shoda ({len(w3c)} hlášek)')
    else:
        rozdily += 1
        print(f'{ident}: ROZDÍL')
        print('  W3C:', *w3c, sep='\n    ')
        print('  hra:', *v['hra'], sep='\n    ')
    time.sleep(12)
raise SystemExit(1 if rozdily else 0)
