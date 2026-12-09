"""Testy hry Útulek Pelech.

Spuštění:  VP=1920x1000 python test_hra.py
Proměnné:  VP     velikost okna (výchozí 1920x1000)
           CHROME cesta k Chromu, když ho Playwright nenajde sám
           SNIMKY složka na snímky (výchozí testy/snimky)
"""
import difflib, json, os, re
from pathlib import Path
from playwright.sync_api import sync_playwright

TADY = Path(__file__).resolve().parent
HRA = (TADY.parent / 'index.html').as_uri()
W, H = map(int, os.environ.get('VP', '1920x1000').split('x'))
SNIMKY = Path(os.environ.get('SNIMKY', TADY / 'snimky'))
SNIMKY.mkdir(exist_ok=True)
W3C = json.load(open(TADY / 'k1_validator_w3c.json', encoding='utf-8'))
CHYBY = json.load(open(TADY / 'chyby_zaku_w3c.json', encoding='utf-8'))

chyby_konzole = []
vysledky = []


def over(podminka, popis):
    vysledky.append((bool(podminka), popis))
    print(('  ok   ' if podminka else '  CHYBA ') + popis)


def snimek(p, nazev):
    p.wait_for_timeout(300)
    p.screenshot(path=SNIMKY / f'{W}x{H}-{nazev}.png')


def panel(p, ktery):
    tl = p.locator(f'.prepinac-panelu button[data-panel="{ktery}"]')
    if tl.is_visible():
        tl.click()


def zavri_okno(p):
    if p.locator('.zaves').count():
        p.keyboard.press('Escape')


def skoc(p, ident):
    zavri_okno(p)
    p.click(f'#mapa button[data-id="{ident}"]')


def napis(p, sloty):
    panel(p, 'prace')
    for klic, text in sloty.items():
        p.fill(f'#ta-{klic}', text)


def do_oprav(p, tip=0):
    panel(p, 'prace')
    p.click(f'.volba[data-volba="{tip}"]')
    p.click('#na-zkus')
    p.click('#na-oprav')


def videt(p, sel):
    """prvek je celý vidět v okně"""
    return p.locator(sel).evaluate('el => { const r = el.getBoundingClientRect(); return r.height > 0 && r.top >= 0 && r.bottom <= innerHeight + 1; }')


def filip(p):
    p.wait_for_timeout(900)
    if p.locator('.filip-v-kodu').count():
        return p.inner_text('.filip-v-kodu').replace('\xa0', ' ')
    return p.evaluate("document.querySelector('#filip-live')?.innerText || ''").replace('\xa0', ' ')


def obraz_nahledu(p):
    p.wait_for_timeout(250)
    return p.locator('#web-host').screenshot()


def vzor(p, ident):
    return p.evaluate("id => { const m = __utulek.MISE[id] || __utulek.KOLA[id]; return __utulek.vzor(m); }", ident)


def hlasky(p):
    return p.evaluate("""[...document.querySelectorAll('.hlasky li')].map(li =>
        [li.classList.contains('varovani') ? 'warning' : 'error', +li.querySelector('button').dataset.radek, li.querySelector('.hl-en').textContent])""")


def projdi(p, ident):
    """Jedna mise nebo kolo: tip, zkus, oprav, referenční řešení, test „odeber řešení“."""
    print(f'Mise {ident}')
    skoc(p, ident)
    kolo = isinstance(ident, str)
    n = str(ident)
    snimek(p, f'{n}-1-zacatek')
    if kolo:
        pred = obraz_nahledu(p)
        napis(p, vzor(p, ident))
        p.click('#zvalidovat')
        p.wait_for_selector('.zaves', timeout=3000)
        over(True, f'{n}: referenční oprava projde')
        zavri_okno(p)
        p.wait_for_timeout(200)
        over(p.inner_text('#stav') == 'Bez chyb', f'{n}: stav „Bez chyb“')
        snimek(p, f'{n}-5-hotovo')
        return
    over(not p.locator('.editor').is_visible(), f'{n}: v kroku Tipni si není kód vidět')
    if W > 1180:
        over(videt(p, '.volba >> nth=-1'), f'{n}: všechny volby ankety jsou vidět bez posouvání')
    elif W > 899:
        over(videt(p, '#prace .otazka'), f'{n}: otázka ankety je vidět bez posouvání')
    p.click('.volba[data-volba="1"]')
    p.wait_for_timeout(700)
    if W > 899:
        over(videt(p, '#na-zkus'), f'{n}: po tipu je vidět tlačítko dál')
    snimek(p, f'{n}-2-po-tipu')
    p.click('#na-zkus')
    over(not p.locator('.editor').is_visible(), f'{n}: v kroku Zkus není celý kód vidět')
    if W > 899:
        over(videt(p, '#prace .cip >> nth=0'), f'{n}: ve Zkus jsou hned vidět čipy')
    pred_zkus = obraz_nahledu(p)
    kod_pred = p.inner_text('.zkus-kod')
    for r in range(p.locator('.radek').count()):
        posledni = p.locator(f'.cip[data-r="{r}"]').count() - 1
        p.click(f'.cip[data-r="{r}"][data-v="{posledni}"]')
    if W > 1180:
        over(videt(p, '#na-oprav'), f'{n}: ve Zkus je vidět tlačítko dál')
    snimek(p, f'{n}-3-zkus')
    over(obraz_nahledu(p) != pred_zkus, f'{n}: v kroku Zkus se náhled mění')
    over(p.inner_text('.zkus-kod') != kod_pred, f'{n}: v kroku Zkus se mění i výřez kódu')
    p.click('#na-oprav')
    pred = obraz_nahledu(p)
    snimek(p, f'{n}-4-oprav')
    napis(p, vzor(p, ident))
    p.wait_for_selector('.zaves', timeout=3000)
    over(True, f'{n}: referenční řešení projde')
    zavri_okno(p)
    p.wait_for_timeout(200)
    over(obraz_nahledu(p) != pred, f'{n}: odeber řešení, náhled se viditelně liší')
    over(re.fullmatch(r'Sedí (\d+) z \1', p.inner_text('#stav')), f'{n}: stav {p.inner_text("#stav")}')
    snimek(p, f'{n}-5-hotovo')


# co mají hlásit kola K2 a K3 (hlášky K2 a K3 zatím nejsou ověřené proti W3C: viz over_w3c.py)
K2_HLASKY = [['error', 13, 'An “img” element must have an “alt” attribute, except under certain conditions. For details, consult guidance on providing text alternatives for images.'],
             ['error', 18, 'Attribute “scr” not allowed on element “img” at this point.'],
             ['error', 18, 'Element “img” is missing required attribute “src”.'],
             ['error', 26, 'Element “p” not allowed as child of element “ul” in this context. (Suppressing further errors from this subtree.)']]
K3_HLASKY = [['error', 64, 'Stray end tag “div”.'],
             ['error', 67, 'A document must not include more than one visible “main” element.'],
             ['warning', 69, 'Section lacks heading. Consider using “h2”-“h6” elements to add identifying headings to all sections.']]

# typické chyby žáků: (mise, sloty, část hlášky, kterou musí Filip říct)
PASTI = [
    (1, {'a': '<h1>Útulek Pelech'}, 'Chybí zavírací'),
    (1, {'a': '<h1>Útulek Pelech<h1>'}, 'lomítko'),
    (1, {'a': '<h2>Útulek Pelech</h2>'}, 'Hlavní nadpis'),
    (1, {'a': '<h1>Útulek</h1>'}, 'Text nech'),
    (1, {'a': '<h1>Útulek Pelech</h2>'}, 'nemá co zavřít'),
    (1, {'a': '<hl>Útulek Pelech</hl>'}, 'Nemyslíš'),
    (1, {'a': '< h1>Útulek Pelech</h1>'}, 'mezera'),
    (2, {'a': '<h2>Naši psi</h2>\n<h2>Bruno</h2>'}, 'o úroveň níž'),
    (2, {'a': '<h3>Naši psi</h3>\n<h2>Bruno</h2>'}, 'mají menší číslo'),
    (2, {'a': '<h2>Naši psi</h2>\n<h4>Bruno</h4>'}, 'nepřeskakují'),
    (2, {'a': '<h1>Naši psi</h1>\n<h2>Bruno</h2>'}, 'už na stránce je'),
    (3, {'a': '<p>Bruno je pětiletý kříženec.\nMiluje dlouhé procházky a piškoty.\nHledá klidný domov se zahradou.</p>'}, 'tři odstavce'),
    (3, {'a': '<p>Bruno je pětiletý kříženec.<br>\nMiluje dlouhé procházky a piškoty.<br>\nHledá klidný domov se zahradou.'}, 'br jen zalomí'),
    (4, {'a': '<p><b>Psy přes plot nikdy nekrmte.</b></p>'}, 'jen mění vzhled'),
    (4, {'a': '<p><em>Psy přes plot <strong>nikdy</strong> nekrmte.</em></p>'}, 'Celá věta je důležitá'),
    (4, {'a': '<p><em>Psy přes plot nikdy nekrmte.</em></p>'}, 'To je strong'),
    (4, {'a': '<p><strong>Psy přes plot <em>nikdy</strong></em> nekrmte.</p>'}, 'opačném pořadí'),
    (5, {'a': '<h3>Bruno <span>Rezervace</span></h3>'}, 'Bez class'),
    (5, {'a': '<h3>Bruno <span class="znacka">Rezervace</span></h3>'}, 'zná jmenovku'),
    (5, {'a': '<h3>Bruno <span id="stitek">Rezervace</span></h3>'}, 'jako class'),
    (6, {'a': '<img src="obrazky/bruno.jpg" alt="">'}, 'Bez alt'),
    (6, {'a': '<img src="obrazky/brno.jpg" alt="pes">'}, 'Cesta k souboru'),
    (6, {'a': '<img href="obrazky/bruno.jpg" alt="pes">'}, 'src, href je pro odkaz'),
    (6, {'a': '<img src="obrazky/bruno.jpg" alt="pes"></img>'}, 'nemá obsah'),
    (7, {'a': '<p><a>Jak adoptovat</a></p>'}, 'nikam nevede'),
    (7, {'a': '<p><a src="adopce.html">Jak adoptovat</a></p>'}, 'src je pro obrázek'),
    (7, {'a': '<p><a href="adopce">Jak adoptovat</a></p>'}, 'adopce.html'),
    (8, {'a': '<ol>\n<li>pevné boty</li>\n<li>občanku</li>\n<li>pláštěnku</li>\n</ol>'}, 'stačí odrážky'),
    (8, {'a': '<ul>\npevné boty\nobčanku\npláštěnku\n</ul>'}, 'patří do li'),
    (8, {'a': '<li>pevné boty</li>\n<li>občanku</li>\n<li>pláštěnku</li>'}, 'potřebují obal'),
    (9, {'a': '<ol>\n<li>1. Vyber si psa.</li>\n<li>2. Přijď ho venčit.</li>\n<li>3. Vyplň žádost.</li>\n<li>4. Odvez si ho domů.</li>\n</ol>'}, 'Čísla doplní'),
    (9, {'a': '<ul>\n<li>Vyber si psa.</li>\n<li>Přijď ho venčit.</li>\n<li>Vyplň žádost.</li>\n<li>Odvez si ho domů.</li>\n</ul>'}, 'Číslované kroky jsou'),
    (10, {'a': '<table>\n<td>Den</td><td>Čas</td>\n<td>středa</td><td>14–17</td>\n<td>sobota</td><td>9–12</td>\n</table>'}, 'patří do řádku'),
    (10, {'a': '<table>\n<tr><td>Den</td><td>Čas</td></tr>\n<tr><td>středa</td><td>14–17</td></tr>\n<tr><td>sobota</td><td>9–12</td></tr>\n</table>'}, 'Nadpisy sloupců jsou'),
    (11, {'a': '<head>', 'c': '</head>'}, 'hlavička souboru'),
    (11, {'a': '<header>\n<nav>', 'c': '</nav>\n</header>'}, 'Logo do něj nepatří'),
    (11, {'a': '<header></header>', 'b': '<nav>', 'c': '</nav>'}, 'patří dovnitř'),
    (12, {'a': '<main>', 'b': '</main>\n<main>'}, 'jen jeden'),
    (12, {'a': '<main>\n<div>', 'b': '</div>\n<div>', 'c': '</div>\n<div>', 'd': '</div>\n<div>', 'e': '</div>\n</main>'}, 'Obal bez významu je'),
    (13, {k: ('<div>' if k.endswith('1') else '</div>') for k in 'a1 a2 b1 b2 c1 c2 d1 d2 e1 e2'.split()}, 'Bez class'),
    (13, {k: ('<div class="Container">' if k.endswith('1') else '</div>') for k in 'a1 a2 b1 b2 c1 c2 d1 d2 e1 e2'.split()}, 'malými písmeny'),
    (14, {'a1': '<article>', 'c2': '</article>'}, 'vlastní'),
    (15, {'a': '<footer>', 'b': '</footer>'}, 'drží obsah'),
]

# platná řešení, která se liší od vzoru a musí projít
JINA = [
    (1, {'a': '  <H1> Útulek Pelech </H1>  '}, 'velká písmena a mezery'),
    (3, {'a': '<p>Bruno je pětiletý kříženec.</p><p>Miluje dlouhé procházky a piškoty.</p><p>Hledá klidný domov se zahradou.</p>'}, 'vše na jednom řádku'),
    (4, {'a': '<p><strong>Psy přes plot <em>nikdy</em> nekrmte</strong>.</p>'}, 'tečka za strong'),
    (5, {'a': "<h3>Bruno <span class='stitek'>Rezervace</span></h3>"}, 'jednoduché uvozovky'),
    (6, {'a': '<img alt="Pes Bruno na procházce" src="obrazky/bruno.jpg">'}, 'jiný popis a pořadí atributů'),
    (8, {'a': '<ul><li>pevné boty</li><li>občanku</li><li>pláštěnku</li></ul>'}, 'seznam na jednom řádku'),
    (10, {'a': '<table><tr><th>Den</th><th>Čas</th></tr><tr><td>středa</td><td>14–17</td></tr><tr><td>sobota</td><td>9–12</td></tr></table>'}, 'tabulka na jednom řádku'),
]

with sync_playwright() as pw:
    kw = {'executable_path': os.environ['CHROME']} if os.environ.get('CHROME') else {}
    b = pw.chromium.launch(**kw)
    kontext = b.new_context(viewport={'width': W, 'height': H}, has_touch=W < 1200)
    kontext.route(re.compile(r'^https?://'), lambda r: r.abort())
    p = kontext.new_page()
    p.on('console', lambda m: chyby_konzole.append(m.text) if m.type == 'error' and 'ERR_FAILED' not in m.text else None)
    p.on('pageerror', lambda e: chyby_konzole.append(str(e)))
    p.goto(HRA)
    snimek(p, '0-uvod')
    p.click('#start-hrat')

    print('Průchod všemi misemi')
    ids = p.evaluate('__utulek.HOTOVE_V_HRE')
    over(ids == [1, 2, 3, 4, 5, 'K1', 6, 7, 8, 9, 10, 'K2', 11, 12, 13, 14, 15, 'K3', 'F'], f'pořadí hry: {ids}')
    for ident in ids[:-1]:
        projdi(p, ident)

    print('Navaznosti: obsah řešení je v další položce zachován')
    vysl = p.evaluate("""() => {
      const U = __utulek, out = [];
      const popis = body => [...body.querySelectorAll('*')].filter(e => ['H1','H2','H3','H4','H5','H6','P','LI','TH','TD','IMG'].includes(e.tagName)).map(e => e.tagName + ':' + (e.tagName === 'IMG' ? e.getAttribute('src') : e.textContent.replace(/\\s+/g, '').replace(/[.]/g, '')));
      const seznam = U.PORADI.map(id => U.MISE[id] || U.KOLA[id]);
      for (let i = 0; i < seznam.length - 1; i++) {
        const a = seznam[i], c = seznam[i + 1];
        const A = popis(U.bezpecneBody(U.dokument(a, U.vzor(a)))), C = popis(U.bezpecneBody(U.dokument(c, U.vychozi(c))));
        let j = 0; const chybi = [];
        A.forEach(x => { const k = C.indexOf(x, j); if (k < 0) chybi.push(x); else j = k + 1; });
        out.push([a.id, c.id, chybi]);
      }
      return out;
    }""")
    # povolené změny: v misi 5 přibývá slovo „Rezervace“, v K2 je schválně rozbitý seznam
    povolene = {(4, 5): ['H3:Bruno'], (10, 'K2'): ['LI:občanku']}
    for a, c, chybi in vysl:
        over(chybi == povolene.get((a, c), []), f'navazuje {a} → {c}' + (f' (chybí {chybi})' if chybi else ''))

    print('Navaznosti: žádná značka ani text se cestou neztratí')
    stranky = p.evaluate("""() => {
      const U = __utulek;
      const zploch = html => { const ven = []; const jdi = u => {
          if (u.nodeType === 3) { const t = u.textContent.replace(/\\s+/g, ' ').trim(); if (t) ven.push(t); return; }
          const a = [...u.attributes].map(x => ` ${x.name}="${x.value}"`).sort().join('');
          ven.push(`<${u.localName}${a}>`); u.childNodes.forEach(jdi); ven.push(`</${u.localName}>`); };
        U.bezpecneBody(html).childNodes.forEach(jdi); return ven; };
      const out = U.PORADI.map(id => { const m = U.MISE[id] || U.KOLA[id]; return [id, !!m.kolo, zploch(U.dokument(m, U.vzor(m))), zploch(U.dokument(m, U.vychozi(m)))]; });
      U.FINALE.kod = U.kodFinale(6);
      out.push(['F', false, zploch(U.dokument(U.FINALE, {})), null]);
      return out;
    }""")

    def ztracene(a, b):
        """Značky, které jsou na stránce a, ale na stránce b chybí; a text, který se z b vytratil."""
        ven = []
        for druh, i1, i2, _, _ in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes():
            if druh in ('delete', 'replace'):
                ven += [x for x in a[i1:i2] if x.startswith('<')]
        text = lambda s: ''.join(x for x in s if not x.startswith('<')).replace(' ', '')
        zbytek = iter(text(b))
        if not all(znak in zbytek for znak in text(a)):
            ven.append('text')
        return ven

    for (ia, _, hotova, _), (ib, kolo, dalsi_hotova, dalsi_zacatek) in zip(stranky, stranky[1:]):
        chybi = ztracene(hotova, dalsi_hotova)
        over(not chybi, f'hotová {ia} je celá v hotové {ib}' + (f' (chybí {chybi[:4]})' if chybi else ''))
        if not kolo and dalsi_zacatek is not None:  # v kolech jsou na začátku schválně chyby
            chybi = ztracene(hotova, dalsi_zacatek)
            over(not chybi, f'mise {ib} začíná tam, kde skončila {ia}' + (f' (chybí {chybi[:4]})' if chybi else ''))
    over(stranky[-2][2] == stranky[-1][2], 'finále skládá přesně stejný web, jaký je po K3')

    print('Kód ve hře je čistý (žádné cizí znaky, platné HTML)')
    cisty = p.evaluate("""() => {
      const U = __utulek, vysl = [];
      const doc = m => U.dokument(m, U.vzor(m));
      [...U.PORADI.map(id => U.MISE[id] || U.KOLA[id])].forEach(m => {
        const html = doc(m), chyby = U.validuj(html);
        vysl.push([m.id, chyby.length, /,\\s*<|>\\s*,|\\[object|undefined/.test(html)]);
      });
      U.FINALE.kod = U.kodFinale(6);
      const html = U.dokument(U.FINALE, {});
      vysl.push(['F', U.validuj(html).length, /,\\s*<|>\\s*,|\\[object|undefined/.test(html)]);
      for (const k of [0, 5]) { U.FINALE.kod = U.kodFinale(k); const h = U.dokument(U.FINALE, U.vzor(U.FINALE)); const cizi = /,\\s*<|>\\s*,|\\[object|undefined/.test(h); vysl.push(['F' + (k + 1), k === 5 ? U.validuj(h).length : 0, cizi]); }
      return vysl;
    }""")
    for ident, n, cizi in cisty:
        over(n == 0 and not cizi, f'{ident}: řešení je platné HTML bez cizích znaků ({n} hlášek)')

    print('Kola: hlášky při rozbitém kódu')
    skoc(p, 'K1'); p.click('#zvalidovat')
    over(hlasky(p) == [['error', r, e] for r, e in W3C['-']['hlasky']], f'K1: hlášky na začátku jako W3C ({len(hlasky(p))})')
    snimek(p, 'K1-2-hlasky')
    p.locator('.hlasky button').first.click()
    over(p.evaluate("(() => { const t = document.querySelector('#ta-a'); return t.value.slice(t.selectionStart, t.selectionEnd) })()").startswith('<p><strong>'), 'K1: klik na hlášku vybere správný řádek')
    skoc(p, 'K2'); p.click('#zvalidovat')
    over(hlasky(p) == K2_HLASKY, f'K2: hlášky {hlasky(p)}')
    snimek(p, 'K2-2-hlasky')
    skoc(p, 'K3'); p.click('#zvalidovat')
    over(hlasky(p) == K3_HLASKY, f'K3: hlášky {hlasky(p)}')
    over('1 varování' in p.inner_text('#stav') and '2 chyby' in p.inner_text('#stav'), f'K3: stav „{p.inner_text("#stav")}“')
    snimek(p, 'K3-2-hlasky')
    panel(p, 'prace')
    snimek(p, 'K3-3-kod')

    print('Kola: platné opravy a špatné opravy')
    dobre = W3C['012']['telo']
    for klic, v in W3C.items():
        if klic in ('-', '012'):
            continue
        skoc(p, 'K1'); napis(p, {'a': v['telo']}); p.click('#zvalidovat')
        over(hlasky(p) == [['error', r, e] for r, e in v['hlasky']], f'K1: opraveno {klic}, hlášky jako W3C')
    for nazev, v in CHYBY.items():
        if not v['hlasky']:
            continue
        skoc(p, 'K1'); napis(p, {'a': v['telo']}); p.click('#zvalidovat')
        over(hlasky(p) == [['error', r, e] for r, e in v['hlasky']], f'K1: {nazev} jako W3C')
    k2 = vzor(p, 'K2')['a']
    k3 = vzor(p, 'K3')['a']
    zle = [('K1', dobre.replace('<em>nikdy</em>', 'nikdy'), 'Na řádku 9 chybí značka'),
           ('K1', dobre.replace('<h3>', '<p>').replace('</h3>', '</p>'), 'Na řádku 11 má být'),
           ('K1', dobre.replace(' class="stitek"', ''), 'Na řádku 11 chybí značka'),
           ('K1', dobre.replace('<strong>dlouhé <em>procházky</em></strong>', 'dlouhé <em>procházky</em>'), 'Na řádku 13 chybí značka'),
           ('K1', dobre + '\n<p>Navíc.</p>', 'přibylo'),
           ('K1', '<h1>Útulek Pelech</h1>', 'Na řádku 9'),
           ('K2', k2.replace('<img src="obrazky/bruno.jpg" alt="Hnědý pes Bruno">', '<img src="obrazky/bruno.jpg" alt="">'), 'chybí popis fotky'),
           ('K2', k2.replace('<li>občanku</li>', ''), 'Na řádku'),
           ('K3', k3.replace('<section>', '<div>', 1).replace('</section>', '</div>', 1), 'Zmizela značka'),
           ('K3', k3.replace('<main>\n', '', 1).replace('</main>', '', 1), 'Zmizela značka')]
    for ident, telo, cast in zle:
        skoc(p, ident); napis(p, {'a': telo}); p.click('#zvalidovat')
        text = filip(p)
        over(not p.locator('.zaves').count() and cast in text, f'{ident}: bez chyb, ale špatně → {cast}')
        if cast not in text:
            print('      ', text, hlasky(p)[:2])
    jina_k = [('K1', CHYBY['reseni_uzivatele']['telo'], 'strong jen na části vět'), ('K1', CHYBY['bez_koncoveho_p']['telo'], 'bez posledního </p>'),
              ('K1', CHYBY['velka_pismena']['telo'], 'velká písmena'), ('K1', dobre.replace('nekrmte.</strong>', 'nekrmte</strong>.'), 'tečka za </strong>'),
              ('K2', k2.replace('<img src="obrazky/bruno.jpg" alt="Hnědý pes Bruno">', '<img alt="Pes" src="obrazky/bruno.jpg">'), 'jiný popis a pořadí atributů'),
              ('K3', k3.replace('<section>', '<section>', 1), 'vzorové řešení znovu')]
    for ident, telo, nazev in jina_k:
        skoc(p, ident); napis(p, {'a': telo}); p.click('#zvalidovat')
        try:
            p.wait_for_selector('.zaves', timeout=2000)
            over(True, f'{ident}: projde platná oprava, {nazev}')
        except Exception:
            over(False, f'{ident}: projde platná oprava, {nazev}: {filip(p)}')
        zavri_okno(p)

    print('Pasti')
    for ident, sloty, cast in PASTI:
        skoc(p, ident); do_oprav(p)
        napis(p, sloty)
        text = filip(p)
        over(cast in text, f'mise {ident}: „{list(sloty.values())[0][:34]!r}“ → {cast}')
        if cast not in text:
            print('      ', text)
    print('Platná řešení, která se liší od vzoru')
    for ident, sloty, nazev in JINA:
        skoc(p, ident); do_oprav(p)
        napis(p, sloty)
        try:
            p.wait_for_selector('.zaves', timeout=2500)
            over(True, f'mise {ident}: projde {nazev}')
        except Exception:
            over(False, f'mise {ident}: projde {nazev}: {filip(p)} | {p.inner_text("#stav")}')
        zavri_okno(p)

    print('Nápovědy po stupních')
    skoc(p, 8); do_oprav(p)
    popisky = []
    for _ in range(3):
        popisky.append(p.inner_text('#napoveda').split(' (')[0])
        p.click('#napoveda')
    over(popisky == ['Nápověda', 'Nápověda', 'Ukaž řešení'] and p.is_disabled('#napoveda'), f'nápovědy jdou po třech stupních {popisky}')
    napis(p, vzor(p, 8)); p.wait_for_selector('.zaves')
    over(p.get_attribute('.okno .hv-velke', 'aria-label') == '1 ze 3 hvězd', 'tři nápovědy dají jednu hvězdu'); zavri_okno(p)
    skoc(p, 13); do_oprav(p)
    p.click('#napoveda'); p.click('#napoveda'); p.click('#napoveda')
    over(p.locator('.bublina pre').count() == 1 and p.inner_text('.bublina pre').count('<div class="container">') >= 5, 'mise 13: řešení ve třetí nápovědě je úplné')

    print('Postupné psaní: žádná zavádějící rada')
    zavadejici = ('Jsou to tři', 'lomítko', 'Hlavní nadpis', 'Logo do něj', 'patří dovnitř', 'bez seznamu', 'hlavička souboru', 'Text nech', 'Bez class', 'Obal bez významu', 'jen jeden', 'drží obsah')
    for ident, kroky in [
        (1, [{'a': '<h1>Útulek Pelech'}]),
        (3, [{'a': '<p>Bruno je pětiletý kříženec.</p>\nMiluje dlouhé procházky a piškoty.\nHledá klidný domov se zahradou.'},
             {'a': '<p>Bruno je pětiletý kříženec.</p>\n<p>Miluje dlouhé procházky a piškoty.</p>\nHledá klidný domov se zahradou.'}]),
        (11, [{'a': '<header>'}, {'b': '<nav>'}, {'c': '</nav>'}]),
        (12, [{'a': '<main>\n<section>'}, {'b': '</section>\n<section>'}]),
        (13, [{'a1': '<div class="container">'}, {'a2': '</div>'}, {'b1': '<div class="container">'}]),
        (14, [{'a1': '<article>'}, {'a2': '</article>'}, {'b1': '<article>'}]),
        (15, [{'a': '<footer>\n<div class="container">'}, {'b': '</div>\n</footer>'}])]:
        skoc(p, ident); do_oprav(p)
        for krok in kroky:
            napis(p, krok)
            text = filip(p)
            over(not any(z in text for z in zavadejici), f'mise {ident} po {list(krok.values())[0].splitlines()[-1]!r}: {(text.splitlines() or [""])[-1]}')

    print('Náhled se posune k místu, kde se pracuje')
    for ident in (8, 9, 10, 13, 15):  # u mise 13 je cíl hned nahoře, proto se neposouvá
        skoc(p, ident); do_oprav(p)
        p.wait_for_timeout(300)
        r = p.evaluate("""() => { const ram = document.querySelector('#ram'); const duch = document.querySelector('#vrstva .duch'); if (!duch) return null;
          const a = ram.getBoundingClientRect(), d = duch.getBoundingClientRect(); return [ram.scrollTop, d.top >= a.top - 2 && d.top <= a.bottom - 20]; }""")
        over(r and (r[0] > 0 or ident == 13) and r[1], f'mise {ident}: obrys cíle je v okně náhledu (posun {r})')

    print('Finále')
    skoc(p, 'F')
    snimek(p, 'F-1-zacatek')
    over(p.inner_text('#stav').startswith('Sedí 0 z'), f'finále: {p.inner_text("#stav")}')
    napis(p, {'a': '<header>'})
    p.click('#zkontrolovat')
    p.wait_for_timeout(300)
    over(p.locator('#vrstva .duch').count() > 0, 'finále: obrysy se ukážou po první neúspěšné kontrole')
    snimek(p, 'F-2-obrysy')
    p.check('#tezsi')
    skoc(p, 'F'); napis(p, {'a': '<header>'}); p.click('#zkontrolovat')
    over(p.locator('#vrstva .duch').count() == 0, 'finále: v těžší verzi obrysy nejsou')
    p.uncheck('#tezsi')
    skoc(p, 'F')
    for k in range(6):
        res = p.evaluate(f'__utulek.FINALE.pruhy[{k}].reseni.join("\\n")')
        if k == 1:
            for _ in range(2):
                p.click('#napoveda')
        napis(p, {'a': res})
        p.wait_for_timeout(300)
        if k == 2:
            snimek(p, 'F-3-pruh3')
    p.wait_for_selector('.zaves', timeout=4000)
    over('bez chyb a bez varování' in p.inner_text('.okno'), 'finále: kontrola ve hře bez chyb')
    over(p.locator('.okno a[href^="https://validator.w3.org"]').count() == 1, 'finále: odkaz na validator.w3.org')
    over(p.evaluate('JSON.parse(localStorage.getItem("utulek-pelech-v1")).hvezdy.F') == 2, 'finále: dvě nápovědy dají 2 hvězdy')
    snimek(p, 'F-4-konec')
    zavri_okno(p)
    snimek(p, 'F-5-hotovo')
    over(p.evaluate("[...document.querySelectorAll('#znamky .znamka')].every(x => x.classList.contains('mam'))"), 'všechny čtyři známky jsou získané')

    print('Uložení a Začít znovu')
    p.reload()
    over(p.locator('#hra').is_visible() and p.inner_text('#tahak-pocet') == '18', f'postup se po obnovení zachová ({p.inner_text("#tahak-pocet")})')
    skoc(p, 3); do_oprav(p); napis(p, {'a': 'x'})
    p.click('#znovu-btn'); p.click('#o-mise-znovu')
    over(p.get_attribute('.hra-mrizka', 'data-faze') == 'tipni' and p.inner_text('#tahak-pocet') == '18', 'Začít znovu jen misi')
    skoc(p, 'F'); napis(p, {'a': 'x'})
    p.click('#znovu-btn'); p.click('#o-mise-znovu')
    over(p.inner_text('#stav').startswith('Sedí 0 z') and 'Pruh 1 ze 6' in p.inner_text('#mise-lista'), 'Začít znovu jen finále')
    p.click('#tahak-btn'); snimek(p, 'tahak'); zavri_okno(p)
    over(p.evaluate("document.activeElement.id") == 'tahak-btn', 'okno se zavře Escapem a vrátí fokus')
    p.click('#znovu-btn'); p.click('#o-cela-hra')
    over(p.locator('#start').is_visible(), 'Začít znovu celou hru vrátí úvod')
    p.click('#start-hrat')
    over(p.inner_text('#tahak-pocet') == '0', 'a smaže postup')

    print('Bezpečnost a okraje')
    skoc(p, 1); do_oprav(p)
    napis(p, {'a': '<img src="x" onerror="window.__utok=1"><script>window.__utok=2</script><a href="javascript:window.__utok=3">x</a>'})
    p.wait_for_timeout(500)
    over(p.evaluate('window.__utok === undefined'), 'žákův kód nespouští skripty')
    over(p.evaluate('document.documentElement.scrollWidth <= window.innerWidth'), 'stránka se neposouvá do stran')
    p.set_viewport_size({'width': 360, 'height': 740})
    snimek(p, 'sirka360')
    over(p.evaluate('document.documentElement.scrollWidth <= window.innerWidth'), 'na 360 px se neposouvá do stran')
    print('Live Server')
    # rozšíření Live Server vkládá svůj skript před každý výskyt značky, i uvnitř skriptu hry
    zdroj = (Path(__file__).resolve().parent.parent / 'index.html').read_text(encoding='utf-8')
    znacka = next(z for z in ('</body>', '</svg>', '</head>') if re.search(z, zdroj, re.I))
    vlozeno = re.sub(znacka, lambda m: '<script>window.__live=1</script>' + m.group(0), zdroj, flags=re.I)
    ls = b.new_page(viewport={'width': W, 'height': H})
    ls.on('pageerror', lambda e: chyby_konzole.append('live server: ' + str(e)))
    ls.route(re.compile(r'^https?://'), lambda r: r.fulfill(content_type='text/html', body=vlozeno) if r.request.url == 'http://pelech.test/' else r.abort())
    ls.goto('http://pelech.test/')
    over(ls.evaluate('!!window.__utulek && window.__live === 1') and ls.locator('#start').is_visible(), 'hra se spustí i s vloženým skriptem Live Serveru')
    over('const OBRAZKY' not in ls.inner_text('body'), 'kód hry se nevypíše na stránku')
    ls.close()
    b.close()

over(not chyby_konzole, 'konzole bez chyb ' + str(chyby_konzole[:5]))
spatne = [t for ok, t in vysledky if not ok]
print(f'\n{W}x{H}: {len(vysledky) - len(spatne)} z {len(vysledky)} prošlo')
raise SystemExit(1 if spatne else 0)
