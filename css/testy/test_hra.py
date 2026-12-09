"""Testy hry Bublina. Spuštění: VP=1920x1000 CHROME=/cesta/k/chrome python test_hra.py"""
import os, re
from pathlib import Path
from playwright.sync_api import sync_playwright

KOREN = Path(__file__).resolve().parent.parent
HRA = (KOREN / 'index.html').as_uri()
SNIMKY = Path(__file__).resolve().parent / 'snimky'
SNIMKY.mkdir(exist_ok=True)
W, H = (int(x) for x in os.environ.get('VP', '1920x1000').split('x'))
FINALE, BONUS = 19, 20

IMP1 = "@import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@400;700&display=swap');"
IMP_NUNITO = "@import url('https://fonts.googleapis.com/css2?family=Nunito&display=swap');"
GRAD = 'linear-gradient(rgba(53, 33, 79, 0.7), rgba(53, 33, 79, 0.7))'

# platné zápisy, které se od vzoru liší; None = nechat předvyplněné
JINAK = {
    1: ['TEXT-ALIGN:center;\nfont-size:56px'],
    2: ['@import url("https://fonts.googleapis.com/css2?family=Fredoka:wght@300..700&display=swap");', 'font-family:"Fredoka",sans-serif'],
    3: [IMP1 + '\n' + IMP_NUNITO, "font-family:'Nunito', sans-serif"],
    4: ['line-height:1.60;\nfont-size:18px'],
    5: ["<link href='./styl.css' rel='stylesheet' />"],
    6: ['color: rgb(53, 33, 79)'],
    7: ['background: rgb(188, 164, 247);'],
    8: ['color: #35214f; text-decoration-line: none; font-weight: bold;'],
    9: ['background: rgb(255 255 255 / 60%);', 'background: #35214F;\ncolor: white;'],
    10: ['--lilek:#35214f', 'color: var( --lilek );', 'color: var(--lilek, #000000)', 'color:var(--lilek)', 'background: var(--lilek);'],
    11: ['padding: 0px;\nmargin: 0px'],
    12: ['padding-top: 24px;\npadding-bottom: 24px;', 'padding-left: 24px;\npadding-right: 24px;', 'padding: 12px 24px 12px 24px;\ndisplay: inline-block;'],
    13: ['margin-left: auto;\nmargin-right: auto;\nmax-width: 720px;'],
    14: ['border: solid var(--lilek) 2px;\nborder-radius: 16px 16px;\npadding: 16px;\nmargin: 0 0 24px;'],
    15: ['BOX-SIZING:border-box'],
    16: ['object-fit:cover; height:200px; width:100%'],
    17: ['background-image: url("./obrazky/stanek.jpg");'],
    18: ['background-position: 50% 50%; background-size: cover'],
    19: [f'background-image:\n  {GRAD},\n  url(obrazky/stanek.jpg);\ncolor: white;', 'color:#fff'],
    BONUS: ['background: white', 'box-shadow: #BCA4F7 6px 6px;'],
}
# (mise, texty, část věty, kterou musí Šimon říct)
CHYBY = [
    (1, ['font-weight: 700;'], 'mění tloušťku'),
    (1, ['font-size: 56;'], 'chybí jednotka'),
    (1, ['font-size: 56px\ntext-align: center;'], 'chybí středník'),
    (1, ['font-sise: 56px;'], 'Nemyslíš font-size'),
    (1, ['font-size: 56px;\ntext-align: center;\ncolor: red;'], 'zadání nechce'),
    (2, ['', "font-family: 'Fredoka', sans-serif;"], 'ještě není načtená'),
    (2, [IMP1[:-1], ''], 'chybí středník'),
    (2, [IMP1, "font-family: 'Fredoka';"], 'náhradní písmo'),
    (2, ['<style>\n' + IMP1 + '\n</style>', ''], 'do styl.css nepatří'),
    (2, ["url('https://fonts.googleapis.com/css2?family=Fredoka');", ''], 'i se slovem'),
    (2, ["@import url('https://example.com/pismo.css');", ''], 'fonts.googleapis.com'),
    (3, [None, "font-family: 'Nunito', sans-serif;"], 'Nunito ještě není'),
    (3, [IMP_NUNITO, "font-family: 'Nunito', sans-serif;"], 'o Fredoku'),
    (4, ['font-size: 18px;\nline-height: 1.6px;'], 'slepilo'),
    (5, ['link rel="stylesheet" href="styl.css"'], 'lomené závorky'),
    (5, ['<link href="styl.css">'], 'Chybí rel'),
    (5, ['<link rel="stylesheet" href="style.css">'], 'bez e na konci'),
    (5, ['<link rel="stylesheet" src="styl.css">'], 'src mají obrázky'),
    (5, ['<style></style>'], 'přímo ve stránce'),
    (5, ['<link rel="stylesheet" href="styl.css"'], 'ukonči znakem'),
    (6, ['background-color: #35214F;'], 'obarví pozadí'),
    (6, ['font-color: #35214F;'], 'neexistuje'),
    (7, ['color: #BCA4F7;'], 'obarví písmo'),
    (7, ['background-color: BCA4F7;'], 'patří #'),
    (7, ['background-color: #BCA4G7;'], 'šest znaků'),
    (8, ['font-style: normal;'], 'kurzívu'),
    (9, ['background-color: rgba(255, 255, 255, 60);', None], 'od 0 do 1'),
    (9, ['opacity: 0.6;', None], 'zprůhlední i text'),
    (10, ['-lilek: #35214F;', None, None, None, None], 'dvěma pomlčkami'),
    (10, ['--lilek: #35214F;', 'color: --lilek;', None, None, None], 'přes var()'),
    (10, ['--lilek: #35214F;', 'color: var(lilek);', None, None, None], 'celé jméno'),
    (10, ['--barva: #35214F;', None, None, None, None], 'Proměnnou pojmenuj'),
    (10, ['--lilek: #35214F;', 'color: var(--lilek);', 'color: var(--lilek);', 'color: var(--lilek);', None], 'mango týdnu'),
    (11, ['margin: 0;'], 'Chybí padding'),
    (12, ['margin: 24px 0;', '', ''], 'mezera venku'),
    (12, ['padding: 24px;', '', ''], 'Jedno číslo'),
    (12, ['padding: 24px 0;', 'padding: 0 24px;', 'padding: 12px 24px;'], 'inline-block'),
    (13, ['text-align: center;'], 'hýbe jen textem'),
    (13, ['width: 720px;\nmargin: 0 auto;'], 'nevešlo'),
    (14, ['border: 2px var(--lilek);'], 'bez stylu čáry'),
    (14, ['margin: 16px;'], 'ze všech stran'),
    (15, ['box-sizing: content-box;'], 'výchozí stav'),
    (15, ['overflow: hidden;'], 'jen schová'),
    (16, ['width: 100%;\nheight: 200px;'], 'zdeformuje'),
    (16, ['width: 100%;\nheight: 200px;\nobject-fit: contain;'], 'prázdné okraje'),
    (17, ["background-image: 'obrazky/stanek.jpg';"], 'obal do url()'),
    (17, ["background-image: url('obrazky/stanky.jpg');"], 'tu není'),
    (17, ["background: url('obrazky/stanek.jpg');"], 'smaže i barvu'),
    (18, ['background-repeat: no-repeat;'], 'jen přestane opakovat'),
    (18, ['background-size: contain;'], 'nechá fotku celou'),
    (19, [f"background-image: url('obrazky/stanek.jpg'), {GRAD};", ''], 'První vrstva'),
    (19, [f'background-image: {GRAD};', ''], 'Fotka zmizela'),
    (19, ['opacity: 0.5;', ''], 'vybledne i text'),
    (19, [f"background-image: {GRAD}, url('obrazky/stanek.jpg');\ncolor: #FFFFFF;", ''], 'i do .uvod h1'),
    (BONUS, ['background-color: #FFFFFF;', 'box-shadow: 6px 6px 0;'], 'Stín bez barvy'),
]
# řádky, které na začátku mise přibudou jako hotové (Adéla, Matěj), a ty, které nahradí
PRIDANO = {8: {'body|background-color: #FBF6EF;'}, 9: {'.logo'}, 12: {'.tlacitko'}, 13: {'.akce'}, 15: {'.objednat'}, 19: {'.akce', '.tlacitko'}}
NAHRAZENO = {19: {'.tlacitko|background-color: var(--lilek);', '.tlacitko|color: #FFFFFF;'}}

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
    """mise 1-19, FINALE = 'F', BONUS = 20"""
    zavri_okno(p)
    i = {'F': FINALE, BONUS: BONUS}.get(mise, None)
    p.click(f'#mapa button[data-i="{i if i is not None else mise - 1}"]')


def do_oprav(p, tip=0):
    panel(p, 'prace')
    p.click(f'.volba[data-volba="{tip}"]')
    p.click('#na-zkus')
    p.click('#na-oprav')


def napis(p, texty):
    panel(p, 'prace')
    for i, t in enumerate(texty):
        if t is not None and p.locator(f'#ta{i}').count() and p.locator(f'#ta{i}').is_enabled():
            p.fill(f'#ta{i}', t)


def videt(p, sel):
    """prvek je celý vidět v okně"""
    return p.locator(sel).evaluate('el => { const r = el.getBoundingClientRect(); return r.height > 0 && r.top >= 0 && r.bottom <= innerHeight + 1; }')


def faze(p):
    return p.get_attribute('.hra-mrizka', 'data-faze')


def sedi_vse(p):
    s = p.inner_text('#stav').split()
    return len(s) == 4 and s[1] == s[3]


def rekl(p):
    k = p.locator('.radce-v-kodu')
    return k.inner_text().replace('\xa0', ' ') if k.count() else '(bez rádce)'


NEUREZANY = "(() => { const s = document.querySelector('#scena').getBoundingClientRect(), r = document.querySelector('#ram').getBoundingClientRect(); return s.right <= r.right + 1 && s.left >= r.left - 1; })()"
NADPIS = """(() => { const ram = document.querySelector('#ram'), top = ram.getBoundingClientRect().top;
  return [...document.querySelector('#web-host').shadowRoot.querySelectorAll('h1,h2,h3')].filter(h => { const r = h.getBoundingClientRect(); return r.top < top - 1 && r.bottom > top + 1; }).map(h => h.textContent); })()"""
BEZ_POSUNU = 'document.documentElement.scrollWidth <= window.innerWidth'


def obrazek_nahledu(p, popis):
    p.wait_for_timeout(250)
    panel(p, 'prace') if faze(p) in ('oprav', 'finale') else None
    over(p.evaluate(NEUREZANY), f'{popis}: náhled není uříznutý ze strany')
    useknute = p.evaluate(NADPIS)
    over(not useknute, f'{popis}: náhled nezačíná uprostřed nadpisu {useknute}')


with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME') or None)
    p = b.new_page(viewport={'width': W, 'height': H}, reduced_motion='reduce')
    p.on('pageerror', lambda e: chyby_konzole.append(str(e)))
    p.on('console', lambda m: chyby_konzole.append(m.text) if m.type == 'error' and 'ERR_FAILED' not in m.text else None)
    vnejsi = []
    p.route(re.compile(r'^https?://'), lambda r: (vnejsi.append(r.request.url), r.abort()))
    p.goto(HRA)
    snimek(p, 'start')
    over(p.evaluate(BEZ_POSUNU), 'úvod se neposouvá do stran')

    print('Průchod celou hrou')
    p.click('#start-hrat')
    for mise in range(1, 20):
        over(f'Mise {mise:02d}' in p.inner_text('#mise-lista'), f'běží mise {mise}')
        snimek(p, f'{mise:02d}-1-zacatek')
        over(not p.locator('.editor').is_visible(), f'mise {mise}: v kroku Tipni si není kód vidět')
        if W > 1180:
            over(videt(p, '.volba >> nth=-1'), f'mise {mise}: všechny volby ankety jsou vidět bez posouvání')
        elif W > 899:
            over(videt(p, '#prace .otazka'), f'mise {mise}: otázka ankety je vidět bez posouvání')
        panel(p, 'prace')
        ok = p.evaluate(f'__bublina.MISE[{mise - 1}].anketa.ok')
        p.click(f'.volba[data-volba="{(ok + 1) % 3}"]')
        p.wait_for_timeout(300)
        if W > 899:
            over(videt(p, '#na-zkus'), f'mise {mise}: po tipu je vidět tlačítko dál')
        snimek(p, f'{mise:02d}-2-po-tipu')
        p.click('#na-zkus')
        over(not p.locator('.editor').is_visible(), f'mise {mise}: v kroku Zkus není kód vidět')
        if W > 899:
            over(videt(p, '#prace .cip >> nth=0'), f'mise {mise}: ve Zkus jsou hned vidět čipy')
        for r in range(p.locator('#prace .radek').count()):
            p.locator('#prace .radek').nth(r).locator('.cip').last.click()
        if W > 1180:
            over(videt(p, '#na-oprav'), f'mise {mise}: ve Zkus je vidět tlačítko dál')
        snimek(p, f'{mise:02d}-3-zkus')
        p.click('#na-oprav')
        p.wait_for_timeout(900)
        over(faze(p) == 'oprav' and not sedi_vse(p), f'mise {mise}: bez řešení se liší od cíle ({p.inner_text("#stav")})')
        over(p.locator('#sirka').is_visible() == (mise >= 13), f'mise {mise}: přepínač Počítač / Mobil {"je" if mise >= 13 else "není"}')
        obrazek_nahledu(p, f'mise {mise}')
        snimek(p, f'{mise:02d}-4-oprav')
        # řešení opsané ze třetího stupně nápovědy
        for _ in range(3):
            panel(p, 'prace')
            p.click('#napoveda')
        panel(p, 'chat')
        napoveda = p.locator('#chat .bublina pre').inner_text()
        res = p.evaluate(f'__bublina.reseni({mise - 1})')
        over(p.locator('#napoveda').is_disabled() and all(t in napoveda for t in res), f'mise {mise}: třetí nápověda ukáže celé řešení')
        if mise == 12:
            snimek(p, '12-6-napovedy')
        napis(p, res)
        try:
            p.wait_for_selector('.zaves', timeout=4000)
        except Exception:
            pass
        over(faze(p) == 'hotovo' and sedi_vse(p), f'mise {mise}: řešení projde ({p.inner_text("#stav")}) {rekl(p) if faze(p) != "hotovo" else ""}')
        snimek(p, f'{mise:02d}-5-karta')
        zavri_okno(p)
        panel(p, 'prace')
        snimek(p, f'{mise:02d}-7-hotovo')
        panel(p, 'chat')
        p.click('#k-dalsi')
    over(p.locator('#perly .perla.mam').count() == 4, 'za čtyři kapitoly čtyři perly')

    print('Finále')
    over('Finále' in p.inner_text('#mise-lista') and p.locator('#zkontrolovat').is_visible() or W < 1181, 'po misi 19 přijde finále')
    snimek(p, 'F-1-zacatek')
    res = p.evaluate(f'__bublina.reseni({FINALE})')
    over(len(res) == 6 and all(res), 'finále má šest pruhů s řešením')
    for k, pruh in enumerate(res):
        panel(p, 'prace')
        p.wait_for_timeout(300)
        over(not sedi_vse(p) and p.locator('#vrstva .duch').count() == 0, f'pruh {k + 1}: nesedí a obrysy zatím nejsou ({p.inner_text("#stav")})')
        p.evaluate('document.activeElement.blur()')
        p.click('#zkontrolovat')
        panel(p, 'prace')
        over(p.locator('#vrstva .duch').count() > 0, f'pruh {k + 1}: po kontrole se ukážou obrysy')
        obrazek_nahledu(p, f'pruh {k + 1}')
        snimek(p, f'F-pruh{k + 1}-a')
        if p.locator('#sirka button[data-sirka="mobil"]').is_visible() and k in (2, 4):
            p.click('#sirka button[data-sirka="mobil"]')
            panel(p, 'prace')
            obrazek_nahledu(p, f'pruh {k + 1} mobil')
            snimek(p, f'F-pruh{k + 1}-mobil')
            p.click('#sirka button[data-sirka="pc"]')
        napis(p, pruh)
        p.wait_for_timeout(400)
        panel(p, 'chat')
        over(p.locator('.pruhy li.hotovo').count() == k + 1 or p.locator('.zaves').count(), f'pruh {k + 1}: řešení projde {rekl(p)}')
    p.wait_for_selector('.zaves')
    css = p.inner_text('#vysledne-css')
    over(all(x in css for x in ('@import', 'box-sizing: border-box;', '--taro: #BCA4F7;', 'object-fit: cover;', 'linear-gradient', 'rgb(255, 255, 255)')) and 'hover' not in css, 'výsledný styl.css obsahuje všechny pruhy')
    pravidel = p.evaluate("(css => { const s = new CSSStyleSheet(); s.replaceSync(css.replace(/@import[^\\n]*\\n/, '')); return [s.cssRules.length, [...s.cssRules].filter(r => !r.style.length).length]; })", css)
    over(pravidel[0] >= 14 and pravidel[1] == 0, f'výsledný styl.css je platný ({pravidel})')
    (SNIMKY / 'vysledny-styl.css').write_text(css, encoding='utf-8')
    p.fill('#jmeno', 'Testovací jméno')
    over(p.locator('.okno a[href="https://fonts.google.com"][target="_blank"]').count() == 1, 've výsledku je odkaz na fonts.google.com')
    over('60 ze 60' not in p.inner_text('.okno') and 'ze 60' in p.inner_text('.okno'), 'hvězdy se počítají ze 60')
    snimek(p, 'F-vysledek')
    p.click('#o-dalsi')

    print('Bonus')
    over('Bonus' in p.inner_text('#mise-lista') and p.locator('#perly .perla.mam').count() == 5, 'po finále je zlatá perla a bonus')
    snimek(p, 'B-1-zacatek')
    do_oprav(p, 0)
    p.evaluate('document.activeElement.blur()')  # na mobilu se při psaní ovládání schová
    p.wait_for_timeout(500)
    over(not sedi_vse(p) and p.locator('#mysi-prepinac').is_visible(), f'bonus: bez řešení se liší ({p.inner_text("#stav")})')
    snimek(p, 'B-4-oprav')
    napis(p, p.evaluate(f'__bublina.reseni({BONUS})'))
    p.wait_for_selector('.zaves')
    over(faze(p) == 'hotovo' and p.locator('.okno .karta').count() == 2, 'bonus projde a dá dvě karty')
    snimek(p, 'B-5-karta')
    zavri_okno(p)
    over(p.inner_text('#tahak-pocet') == '21', f'v taháku je 21 karet ({p.inner_text("#tahak-pocet")})')
    p.click('#tahak-btn'); snimek(p, 'tahak'); zavri_okno(p)

    print('Uložení a začít znovu')
    p.reload()
    over(p.locator('#hra').is_visible() and p.inner_text('#tahak-pocet') == '21' and p.locator('#perly .perla.mam').count() == 5, 'postup se po obnovení zachová')
    skoc(p, 1); do_oprav(p); napis(p, ['x'])
    p.click('#znovu-btn'); snimek(p, 'znovu'); p.click('#o-mise-znovu')
    over(faze(p) == 'tipni' and p.inner_text('#tahak-pocet') == '21', 'Začít znovu jen misi')
    p.click('#znovu-btn'); p.keyboard.press('Escape')
    over(p.evaluate('document.activeElement.id') == 'znovu-btn', 'okno se zavře Escapem a vrátí fokus')

    print('Jiné platné zápisy')
    for mise, texty in JINAK.items():
        skoc(p, mise); do_oprav(p); napis(p, texty)
        p.wait_for_timeout(300)
        hot = faze(p) == 'hotovo'
        if not hot:
            p.wait_for_timeout(900)
        over(hot, f'mise {mise} uzná i jiný zápis {"" if hot else rekl(p) + " " + p.inner_text("#stav")}')
        p.wait_for_timeout(300)

    print('Chyby a pasti')
    for mise, texty, veta in CHYBY:
        skoc(p, mise); do_oprav(p); napis(p, texty)
        p.wait_for_timeout(1000)
        r = rekl(p) if faze(p) != 'hotovo' else '(mise prošla)'
        over(veta in r and faze(p) != 'hotovo', f'mise {mise}: {texty!r} → {r}')

    print('Těžší verze a přepínače')
    skoc(p, 14); do_oprav(p)
    p.evaluate('document.activeElement.blur()')
    p.check('#tezsi')
    over(p.locator('#vrstva .duch').count() == 0, 'těžší verze je bez obrysů')
    p.uncheck('#tezsi')
    over(p.locator('#vrstva .duch').count() > 0, 'běžná verze obrysy má')
    for mise in (11, 12, 13, 14, 15, 16, 19):
        skoc(p, mise); do_oprav(p)
        p.evaluate('document.activeElement.blur()')
        p.check('#krabice')
        p.wait_for_timeout(250)
        over(p.locator('#legenda li').count() > 1, f'mise {mise}: Ukaž krabice má legendu: {p.inner_text("#legenda").replace(chr(10), ", ")}')
        snimek(p, f'{mise:02d}-8-krabice')
        p.uncheck('#krabice')
    for mise in (13, 15, 16, 18):
        skoc(p, mise); do_oprav(p)
        p.evaluate('document.activeElement.blur()')
        p.click('#sirka button[data-sirka="mobil"]')
        panel(p, 'prace')
        obrazek_nahledu(p, f'mise {mise} mobil')
        snimek(p, f'{mise:02d}-9-mobil')
    skoc(p, 12)
    over(not p.locator('#sirka').is_visible(), 'v misi 12 přepínač šířky zmizí')
    skoc(p, 10); do_oprav(p)
    p.evaluate('document.activeElement.blur()')
    napis(p, ['--lilek: #35214F;', 'color: var(--lilek);', None, None, None])
    barvy = lambda: p.evaluate("(() => { const r = document.querySelector('#web-host').shadowRoot; return ['h1', '.logo'].map(s => getComputedStyle(r.querySelector(s)).color); })()")
    p.evaluate('document.activeElement.blur()')
    s_mangem = barvy(); p.uncheck('#mango'); bez = barvy(); p.check('#mango')
    over(s_mangem[0] != s_mangem[1] and bez[0] == bez[1], f'mango týden přebarví jen místa s proměnnou ({s_mangem} / {bez})')
    snimek(p, '10-8-mango')
    skoc(p, BONUS); do_oprav(p)
    p.evaluate('document.activeElement.blur()')
    napis(p, ['background-color: #FFFFFF;', ''])
    p.evaluate('document.activeElement.blur()')
    pozadi = lambda: p.evaluate("getComputedStyle(document.querySelector('#web-host').shadowRoot.querySelector('.tlacitko')).backgroundColor")
    s = pozadi(); p.uncheck('#nad-mysi'); bez = pozadi(); p.check('#nad-mysi')
    over(s != bez, f'přepínač Myš nad tlačítkem ukáže :hover ({s} / {bez})')

    print('Finále znovu: těžší verze a částečné řešení')
    skoc(p, 'F')
    p.evaluate("document.querySelector('#tezsi').click()")
    panel(p, 'prace')
    p.click('#zkontrolovat')
    panel(p, 'prace')
    over(p.locator('#vrstva .duch').count() == 0, 've finále těžší verze neukáže obrysy ani po kontrole')
    p.evaluate("document.querySelector('#tezsi').click()")
    napis(p, ['margin: 0;\npadding: 0;', res[0][1]])
    p.wait_for_timeout(500)
    panel(p, 'chat')
    over(p.locator('.pruhy li.hotovo').count() == 0, 'neúplný reset pruh nezamkne')

    print('Návaznosti')
    stavy = p.evaluate("""(() => { const out = [];
      for (let m = 1; m <= 20; m++) { const zac = [], kon = [];
        __bublina.pravidlaMise(m).forEach(r => { const radky = a => a.filter(Boolean).join('\\n').split('\\n').filter(Boolean).map(x => r.sel + '|' + x);
          zac.push(...radky([...r.pred, r.start, ...r.po])); kon.push(...radky([...r.pred, ...r.cil, ...r.po])); });
        out.push([zac, kon]); }
      return out; })()""")
    for m in range(2, 21):
        zac, kon = set(stavy[m - 1][0]), set(stavy[m - 2][1])
        chybi = kon - zac - NAHRAZENO.get(m, set())
        navic = {x for x in zac - kon if x not in PRIDANO.get(m, set()) and x.split('|')[0] not in PRIDANO.get(m, set())}
        over(not chybi and not navic, f'mise {m} začíná tam, kde skončila {m - 1} ' + ('' if not (chybi or navic) else f'chybí {chybi} navíc {navic}'))

    print('Okraje')
    p.click('#znovu-btn') if not p.locator('.zaves').count() else None
    p.click('#o-cela-hra')
    over(p.locator('#start').is_visible(), 'Začít znovu celou hru vrátí úvod')
    p.click('#start-hrat')
    over(p.inner_text('#tahak-pocet') == '0' and p.locator('#perly .perla.mam').count() == 0, 'a smaže postup')
    pred = len(vnejsi)
    skoc(p, 1); do_oprav(p)
    napis(p, ['} body { display: none } @import url(https://example.com/x.css); <img src=x onerror="window.__utok=1">'])
    skoc(p, 7); do_oprav(p)
    napis(p, ["background-image: url('https://example.com/stopa.png');"])
    skoc(p, 5); do_oprav(p)
    napis(p, ['<img src="x" onerror="window.__utok=1"><link rel="stylesheet" href="https://example.com/a.css">'])
    p.wait_for_timeout(600)
    over(p.evaluate('window.__utok === undefined'), 'žákův text nespustí skript')
    cizi = [u for u in vnejsi[pred:] if 'example.com' in u]
    over(not cizi, f'žákův kód nenačte nic cizího {cizi}')
    over(p.evaluate(BEZ_POSUNU), 'stránka se neposouvá do stran')
    p.set_viewport_size({'width': 360, 'height': 740})
    for mise in (2, 10, 19, 'F'):
        skoc(p, mise)
        over(p.evaluate(BEZ_POSUNU), f'na 360 px se mise {mise} neposouvá do stran')
        snimek(p, f'360-{mise}')
    p.close()

    print('Live Server')
    zdroj = (KOREN / 'index.html').read_text(encoding='utf-8')
    vlozeno = re.sub('</body>', lambda m: '<script>window.__live=1</script>' + m.group(0), zdroj, flags=re.I)
    ls = b.new_page(viewport={'width': W, 'height': H})
    ls.on('pageerror', lambda e: chyby_konzole.append('live server: ' + str(e)))
    ls.route(re.compile(r'^https?://'), lambda r: r.fulfill(content_type='text/html', body=vlozeno) if r.request.url == 'http://bublina.test/' else r.abort())
    ls.goto('http://bublina.test/')
    over(ls.evaluate('!!window.__bublina && window.__live === 1') and ls.locator('#start').is_visible(), 'hra se spustí i s vloženým skriptem Live Serveru')
    over(not re.search(r'</(body|head|svg)>', zdroj[zdroj.index('<script>'):zdroj.rindex('</script>')], re.I), 've skriptu není neošetřená zavírací značka')
    b.close()

over(not chyby_konzole, 'konzole bez chyb ' + str(chyby_konzole[:5]))
spatne = [t for ok, t in vysledky if not ok]
print(f'\n{W}x{H}: {len(vysledky) - len(spatne)} z {len(vysledky)} prošlo')
raise SystemExit(1 if spatne else 0)
