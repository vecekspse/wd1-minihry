"""Testy hry FlexFix ŠUM. Spuštění: VP=1920x1000 CHROME=/cesta/k/chrome python test_hra.py

Vzorová řešení test nemá opsaná: bere je z třetí nápovědy přímo ve hře.
"""
import os, re
from pathlib import Path
from playwright.sync_api import sync_playwright

KOREN = Path(__file__).resolve().parent.parent
HRA = (KOREN / 'index.html').as_uri()
SNIMKY = Path(__file__).resolve().parent / 'snimky'
SNIMKY.mkdir(exist_ok=True)
W, H = (int(x) for x in os.environ.get('VP', '1920x1000').split('x'))
MISI, PRUHU, FINALE = 15, 7, 15
KE_SNIMKU = (1, 4, 8, 10, 14)

# platná řešení, která se liší od vzoru a musí projít
JINAK = {
    1: {None: 'margin-left: auto;\nmargin-right: auto;\nMAX-WIDTH:720px'},
    5: {'header .container': 'justify-content:space-between', 'footer .container': 'justify-content: space-around;\njustify-content: center;'},
    13: {None: 'align-items: center;'},
}
# (mise, texty, část věty, kterou musí Kuba říct)
CHYBY = [
    (1, {None: 'text-align: center;'}, 'hýbe jen textem'),
    (1, {None: 'padding: 40px;'}, 'přidá místo uvnitř'),
    (1, {None: 'max-width: 720;'}, 'chybí jednotka'),
    (1, {None: 'max-width: 720px\nmargin: 0 auto;'}, 'chybí středník'),
    (1, {None: 'max-widht: 720px;'}, 'Nemyslíš max-width'),
    (2, {None: 'display: inline-block;'}, 'S inline zůstanou'),
    (3, {None: 'margin: 16px;'}, 'odsune celé menu'),
    (3, {None: 'padding: 16px;'}, 'dělá místo kolem menu'),
    (4, {'header': 'display: flex;'}, 'jen přímé děti'),
    (5, {'header .container': 'align-items: center;'}, 'zarovnává napříč'),
    (5, {'header .container': 'text-align: center;'}, 'zarovná jen text'),
    (6, {None: 'justify-content: center;'}, 'Napříč řadou zarovnává'),
    (7, {None: 'display: block;'}, 'Bez flexu'),
    (8, {None: 'text-align: center;'}, 'tlačítko zůstane natažené'),
    (8, {None: 'justify-content: center;'}, 'Vodorovně zarovnává'),
    (9, {None: 'width: 300px;'}, 'pevnou šířku'),
    (10, {'.produkt': 'width: 240px;'}, 'pořád zmenšuje'),
    (11, {None: 'float: right;'}, 'float do flexu nepatří'),
    (11, {None: 'margin-right: auto;'}, 'Okraj vpravo'),
    (11, {None: 'justify-content: flex-end;'}, 'dostat ji musí rodič'),
    (12, {'.produkt': 'position: relative;'}, 'position tu nepotřebuješ'),
    (13, {None: 'height: 100px;'}, 'Výška nepomůže'),
    (14, {'.clanky': 'justify-content: center;'}, 'rodič ještě nemá display: flex'),
]

# náhled se vejde do okna prohlížeče i na šířku
PRESAH = "(() => document.querySelector('#scena').getBoundingClientRect().right - document.querySelector('#ram').getBoundingClientRect().right)()"

# horní okraj náhledu neřeže žádný nadpis napůl
NADPIS = """(() => { const r = document.querySelector('#ram').getBoundingClientRect().top;
  return [...document.querySelector('#web-host').shadowRoot.querySelectorAll('h1,h2,h3')].filter(h => { const b = h.getBoundingClientRect(); return b.top < r - 1 && b.bottom > r + 1; }).map(h => h.textContent); })()"""

vysledky, chyby_konzole = [], []


def over(podminka, popis):
    vysledky.append((bool(podminka), popis))
    print(('  ok   ' if podminka else '  CHYBA ') + popis)


def snimek(p, nazev):
    p.wait_for_timeout(250)
    p.screenshot(path=str(SNIMKY / f'{W}x{H}-{nazev}.png'))


def panel(p, ktery):
    b = p.locator(f'.prepinac-panelu button[data-panel="{ktery}"]')
    if b.is_visible():
        b.click()


def zavri_okno(p):
    if p.locator('.zaves').count():
        p.keyboard.press('Escape')


def skoc(p, mise):
    """mise 1–15, 16 je finále"""
    zavri_okno(p)
    p.click(f'#mapa button[data-i="{mise - 1}"]')


def do_oprav(p, tip=0):
    panel(p, 'prace')
    p.click(f'.volba[data-volba="{tip}"]')
    p.click('#na-zkus')
    p.click('#na-oprav')


def rozloz(text):
    """z textu nápovědy udělá {selektor: deklarace}; None = jediné místo na psaní"""
    if '{' in text:
        return {s.strip(): '\n'.join(x.strip() for x in t.strip().split('\n')) for s, t in re.findall(r'([^{}\n]+)\{([^}]*)\}', text)}
    bloky, sel = {}, None
    for radek in text.split('\n'):
        if radek.endswith(':'):
            sel = radek[:-1]
        elif radek:
            bloky.setdefault(sel, []).append(radek)
    return {s: '\n'.join(r) for s, r in bloky.items()}


def napis(p, bloky):
    panel(p, 'prace')
    for sel, text in bloky.items():
        p.fill('#ta0' if sel is None else f'#editor textarea[data-sel="{sel}"]', text)


def vsechny_napovedy(p):
    stupne = []
    for _ in range(3):
        p.evaluate('document.activeElement && document.activeElement.blur()')
        p.click('#napoveda')
        panel(p, 'chat')
        stupne.append(p.locator('#chat .bublina').count())
        panel(p, 'prace')
    panel(p, 'chat')
    reseni = p.locator('#chat .bublina pre').last.inner_text()
    return stupne, reseni


def videt(p, sel):
    """prvek je celý vidět v okně a nic ho nezakrývá"""
    return p.locator(sel).evaluate('el => { const r = el.getBoundingClientRect(); return r.height > 0 && r.top >= 0 && r.bottom <= innerHeight; }')


def faze(p):
    return p.get_attribute('.hra-mrizka', 'data-faze')


def sedi_vse(p):
    return 'vse' in (p.get_attribute('#stav', 'class') or '')


def presahy(p, mise):
    nejvic = p.evaluate(PRESAH)
    if p.locator('#sirka').is_visible():
        for s in ('mobil', 'pc'):
            p.click(f'#sirka button[data-sirka="{s}"]')
            p.wait_for_timeout(80)
            nejvic = max(nejvic, p.evaluate(PRESAH))
    return nejvic <= 1


with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME') or None)
    p = b.new_page(viewport={'width': W, 'height': H}, reduced_motion='reduce')
    p.on('pageerror', lambda e: chyby_konzole.append(str(e)))
    p.on('console', lambda m: chyby_konzole.append(m.text) if m.type == 'error' and 'ERR_FAILED' not in m.text else None)
    p.route(re.compile(r'^https?://'), lambda r: r.abort())
    p.goto(HRA)
    snimek(p, 'start')

    print('Průchod celou hrou')
    p.click('#start-hrat')
    reseni = {}
    for mise in range(1, MISI + 1):
        over(f'Mise {mise:02d}' in p.inner_text('#mise-lista'), f'běží mise {mise}')
        over(presahy(p, mise), f'mise {mise}: náhled není vpravo uříznutý')
        if mise in KE_SNIMKU:
            snimek(p, f'{mise:02d}-1-zacatek')
        over(not p.locator('.editor').is_visible(), f'mise {mise}: v kroku Tipni si není kód vidět')
        if W > 1180:
            over(videt(p, '.volba >> nth=-1'), f'mise {mise}: všechny volby ankety jsou vidět bez posouvání')
        elif W > 899:
            over(videt(p, '#prace .otazka'), f'mise {mise}: otázka ankety je vidět bez posouvání')
        panel(p, 'prace')
        p.click('.volba[data-volba="0"]')
        p.wait_for_timeout(700)
        if W > 899:
            over(videt(p, '#na-zkus'), f'mise {mise}: po tipu je vidět tlačítko dál')
        if mise in KE_SNIMKU:
            snimek(p, f'{mise:02d}-2-po-tipu')
        p.click('#na-zkus')
        over(not p.locator('.editor').is_visible(), f'mise {mise}: v kroku Zkus není kód vidět')
        if W > 899:
            over(videt(p, '#prace .cip >> nth=0'), f'mise {mise}: ve Zkus jsou hned vidět čipy')
        for r in range(p.locator('#prace .radek').count()):
            p.locator('#prace .radek').nth(r).locator('.cip').last.click()
        if W > 1180:
            over(videt(p, '#na-oprav'), f'mise {mise}: ve Zkus je vidět tlačítko dál')
        if mise in KE_SNIMKU:
            snimek(p, f'{mise:02d}-3-zkus')
        p.click('#na-oprav')
        p.wait_for_timeout(150)
        over(not p.evaluate(NADPIS), f'mise {mise}: náhled neřeže nadpis {p.evaluate(NADPIS)}')
        over(faze(p) == 'oprav' and not sedi_vse(p), f'mise {mise}: bez řešení se liší od cíle ({p.inner_text("#stav")})')
        if mise in KE_SNIMKU:
            snimek(p, f'{mise:02d}-4-oprav')
        stupne, text = vsechny_napovedy(p)
        over(stupne[0] < stupne[1] < stupne[2] and p.locator('#napoveda').is_disabled(), f'mise {mise}: nápovědy jdou po třech stupních')
        reseni[mise] = rozloz(text)
        napis(p, reseni[mise])
        p.wait_for_timeout(250)
        prosla = faze(p) == 'hotovo'
        over(prosla, f'mise {mise}: řešení z nápovědy projde ({p.inner_text("#stav")})')
        if not prosla:
            skoc(p, mise + 1)
            continue
        p.wait_for_selector('.zaves')
        if mise in KE_SNIMKU:
            snimek(p, f'{mise:02d}-5-karta')
        p.click('#o-dalsi')

    print('Finále')
    over('Finále' in p.inner_text('#mise-lista'), 'po misi 15 přijde finále')
    snimek(p, 'finale-1-zacatek')
    for pruh in range(1, PRUHU + 1):
        over(f'Pruh {pruh} ze {PRUHU}' in p.inner_text('#mise-lista'), f'běží pruh {pruh}')
        over(presahy(p, FINALE + 1), f'pruh {pruh}: náhled není vpravo uříznutý')
        p.wait_for_timeout(150)
        over(not p.evaluate(NADPIS), f'pruh {pruh}: náhled neřeže nadpis {p.evaluate(NADPIS)}')
        panel(p, 'prace')
        p.evaluate('document.activeElement && document.activeElement.blur()')
        p.click('#zkontrolovat')
        p.wait_for_timeout(150)
        over(f'Pruh {pruh} ze {PRUHU}' in p.inner_text('#mise-lista'), f'pruh {pruh}: bez řešení neprojde')
        if pruh == 3:
            snimek(p, 'finale-2-obrysy')
        _, text = vsechny_napovedy(p)
        napis(p, rozloz(text))
        p.wait_for_timeout(300)
        hotovy = faze(p) == 'hotovo' if pruh == PRUHU else f'Pruh {pruh + 1} ze' in p.inner_text('#mise-lista')
        over(hotovy, f'pruh {pruh}: řešení z nápovědy projde')
        if not hotovy:
            break
    p.wait_for_selector('.zaves')
    snimek(p, 'finale-3-okno')
    over('Brány jsou otevřené' in p.inner_text('.okno') and 'flex' in p.inner_text('#vysledne-css'), 'okno finále ukáže výsledné styl.css')
    zavri_okno(p)
    over(p.inner_text('#tahak-pocet') == str(MISI), f'v taháku je {MISI} karet ({p.inner_text("#tahak-pocet")})')
    p.click('#tahak-btn'); snimek(p, 'tahak'); zavri_okno(p)

    print('Jiné platné zápisy')
    for mise, jine in JINAK.items():
        skoc(p, mise); do_oprav(p); napis(p, {**reseni[mise], **jine})
        p.wait_for_timeout(300)
        over(faze(p) == 'hotovo', f'mise {mise} uzná i jiný zápis')
        p.wait_for_timeout(300)

    print('Chyby a pasti')
    for mise, texty, veta in CHYBY:
        skoc(p, mise); do_oprav(p); napis(p, texty)
        p.wait_for_timeout(1000)
        rekl = p.inner_text('.kuba-v-kodu').replace(' ', ' ') if p.locator('.kuba-v-kodu').count() else '(mise prošla)'
        over(veta in rekl and faze(p) != 'hotovo', f'mise {mise}: {list(texty.values())[0]!r} → {rekl}')

    print('Těžší verze')
    skoc(p, 2); p.check('#tezsi'); do_oprav(p); p.wait_for_timeout(150)
    over(p.locator('#vrstva .duch').count() == 0, 'těžší verze nemá obrysy cíle')
    p.uncheck('#tezsi'); p.wait_for_timeout(150)
    over(p.locator('#vrstva .duch').count() > 0, 'lehčí verze obrysy má')

    print('Uložení a začít znovu')
    p.reload()
    over(p.locator('#hra').is_visible() and p.inner_text('#tahak-pocet') == str(MISI), 'postup se po obnovení zachová')
    skoc(p, 3); do_oprav(p); napis(p, {None: 'x'})
    p.click('#znovu-btn'); p.click('#o-mise-znovu')
    over(faze(p) == 'tipni' and p.inner_text('#tahak-pocet') == str(MISI), 'Začít znovu jen misi')
    skoc(p, FINALE + 1); napis(p, {'.container': 'x'})
    p.click('#znovu-btn'); p.click('#o-mise-znovu')
    panel(p, 'prace')
    over(p.input_value('#editor textarea[data-sel=".container"]') == '' and f'Pruh 1 ze {PRUHU}' in p.inner_text('#mise-lista'), 'Začít znovu jen finále')
    p.click('#znovu-btn'); p.keyboard.press('Escape')
    over(p.evaluate('document.activeElement.id') == 'znovu-btn', 'okno se zavře Escapem a vrátí fokus')
    p.click('#znovu-btn'); p.click('#o-cela-hra')
    over(p.locator('#start').is_visible(), 'Začít znovu celou hru vrátí úvod')
    p.click('#start-hrat')
    over(p.inner_text('#tahak-pocet') == '0' and 'Mise 01' in p.inner_text('#mise-lista'), 'a smaže postup')

    print('Okraje')
    skoc(p, 1); do_oprav(p)
    napis(p, {None: '} body { display: none } <img src=x onerror="window.__utok=1">'})
    p.wait_for_timeout(400)
    over(p.evaluate('window.__utok === undefined'), 'žákův text nespustí skript')
    over(p.evaluate('document.documentElement.scrollWidth <= window.innerWidth'), 'stránka se neposouvá do stran')
    p.set_viewport_size({'width': 360, 'height': 740})
    p.wait_for_timeout(300)
    snimek(p, 'sirka360')
    over(p.evaluate('document.documentElement.scrollWidth <= window.innerWidth'), 'na 360 px se neposouvá do stran')
    over(p.evaluate(PRESAH) <= 1, 'na 360 px není náhled uříznutý')
    p.close()

    print('Live Server')
    zdroj = (KOREN / 'index.html').read_text(encoding='utf-8')
    vlozeno = re.sub('</body>', lambda m: '<script>window.__live=1</script>' + m.group(0), zdroj, flags=re.I)
    ls = b.new_page(viewport={'width': W, 'height': H})
    ls.on('pageerror', lambda e: chyby_konzole.append('live server: ' + str(e)))
    ls.route(re.compile(r'^https?://'), lambda r: r.fulfill(content_type='text/html', body=vlozeno) if r.request.url == 'http://sum.test/' else r.abort())
    ls.goto('http://sum.test/')
    over(ls.evaluate('window.__live === 1') and ls.locator('#start-hrat').is_visible(), 'hra se spustí i s vloženým skriptem Live Serveru')
    b.close()

over(not chyby_konzole, 'konzole bez chyb ' + str(chyby_konzole[:5]))
spatne = [t for ok, t in vysledky if not ok]
print(f'\n{W}x{H}: {len(vysledky) - len(spatne)} z {len(vysledky)} prošlo')
raise SystemExit(1 if spatne else 0)
