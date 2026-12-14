"""Testy hry Lyžák. Spuštění: VP=1920x1000 CHROME=/cesta/k/chrome python test_hra.py"""
import os, re
from pathlib import Path
from playwright.sync_api import sync_playwright

KOREN = Path(__file__).resolve().parent.parent
HRA = (KOREN / 'index.html').as_uri()
SNIMKY = Path(__file__).resolve().parent / 'snimky'
SNIMKY.mkdir(exist_ok=True)
W, H = (int(x) for x in os.environ.get('VP', '1920x1000').split('x'))
MISE = list(range(1, 12))
FINALE = 11  # index finále v poli misí
Q1024 = '@media (min-width: 1024px) {\n  min-width: 20%;\n}'

# (mise, texty do míst na psaní, část věty, kterou musí Adam říct)
CHYBY = [
    (1, ['meta name="viewport" content="width=device-width"'], 'špičkami'),
    (1, ['<meta content="width=device-width, initial-scale=1">'], 'name="viewport"'),
    (1, ['<meta name="viewport" content="width=390">'], 'číslem'),
    (1, ['<meta name="viewport" content="initial-scale=1">'], 'width=device-width'),
    (1, ['<meta name="viewport" content="width=device-width, initial-scale=2">'], 'initial-scale=1'),
    (2, ['max-width: 100%;'], 'height: auto'),
    (2, ['height: auto;'], 'max-width: 100%'),
    (2, ['width: 390px;'], 'Pevná šířka'),
    (3, ['width: 900px;'], 'přesně 900 px'),
    (3, ['width: 100%;'], 'na počítači'),
    (4, ['margin: 12px 16px;'], 'margin'),
    (4, ['gap: 16px;'], 'gap'),
    (4, ['font-size: 24px;'], 'Větší písmo'),
    (4, ['padding: 4px 8px;'], 'aspoň 44 px'),
    (5, ['font-size: 16px;', 'font-size: 2.25rem;'], 'V px'),
    (6, ['flex-direction: column;'], 'Sloupec už'),
    (6, ['flex-direction: row-reverse;'], 'Obráceně'),
    (6, ['display: flex;'], 'flex-direction'),
    (6, ['header .container { flex-direction: row; }'], 'Závorky'),
    (6, ['flex-direction row'], 'vlastnost: hodnota'),
    (6, ['flex-direction: row !important;'], '!important'),
    (7, ['font-size: 3.5rem;'], 'Bez dotazu platí'),
    (7, ['@media (max-width: 768px) { font-size: 3.5rem; }'], 'min-width'),
    (7, ['@media min-width: 768px { font-size: 3.5rem; }'], 'kulatých'),
    (7, ['@media (min-width: 768) { font-size: 3.5rem; }'], 'jednotka'),
    (7, ['@media (min-width: 768px) { h1 { font-size: 3.5rem; } }'], 'Selektor už'),
    (7, ['@media (min-width: 768px) { font-size: 3.5rem;'], 'svou'),
    (7, ['@media (min-width: 1024px) { font-size: 3.5rem; }'], 'od 768'),
    (7, ["@media (min-width: 768px) {\n  font-family: 'Archivo Black', sans-serif;\n  font-size: 3.5rem;\n}"], 'jen to, co se mění'),
    (8, ['@media (min-width: 768px) { flex: 1; min-width: 50%; }'], '50 %'),
    (8, ['@media (min-width: 768px) { flex: 1; min-width: 300px; }'], 'v %'),
    (9, ['700'], 'víc než 768'),
    (9, ['1366'], 'nejvýš 1280'),
    (9, ['900'], 'aspoň 220 px'),
    (9, ['1024px'], 'jen číslo'),
    (10, [Q1024, ''], 'pořád nad'),
    (10, [Q1024, Q1024], 'Horní smaž'),
    (10, ['', '@media (min-width: 768px) { min-width: 20%; }'], 'od 1024'),
    (11, ['width: 100%;\nheight: auto;\naspect-ratio: 16 : 9;'], 'lomítkem'),
    (11, ['width: 100%;\nheight: 200px;'], 'Pevná výška'),
    (11, ['width: 100%;\naspect-ratio: 16 / 9;'], 'height: auto'),
    (11, ['width: 100%;\nheight: auto;'], 'aspect-ratio'),
]
# jiná platná řešení
JINAK = {
    1: [['<meta name="viewport" content="width=device-width">'], ["<meta name='viewport' content='width=device-width, initial-scale=1.0'>"]],
    2: [['height: auto;\nmax-width: 100%;']],
    3: [['max-width:900px;']],
    4: [['padding: 10px 12px;'], ['padding: 16px;']],
    5: [['font-size:1rem;', 'font-size:2.25rem;']],
    6: [['flex-direction:row;']],
    7: [['@media (min-width:768px){font-size:3.5rem}']],
    8: [['@media (min-width: 768px) {\n  min-width: 40%;\n  flex: 1;\n}'], ['@media (min-width: 768px) { flex: 1; min-width: 45%; }']],
    9: [['1000'], ['1280']],
    10: [['', '@media (min-width: 1024px) { min-width: 20%; }']],
    11: [['aspect-ratio: 16 / 9;\nwidth: 100%;\nheight: auto;']],
}
# co je ve výřezu v kroku Zkus přeškrtnuté (mise, šířka, po kterém čipu, řádky)
PREPSANE_ZKUS = [
    (6, 768, -1, ['flex-direction: column;']),
    (7, 768, -1, ['font-size: 2.25rem;']),
    (8, 768, -1, ['flex-direction: column;']),
    (10, 1280, 0, ['min-width: 20%;']),
    (10, 1280, -1, ['min-width: 40%;']),
]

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


def pockej_okno(p):
    try:
        p.wait_for_selector('.zaves', timeout=2500)
    except Exception:
        pass


def zavri_okno(p):
    if p.locator('.zaves').count():
        p.keyboard.press('Escape')


def skoc(p, i):
    """i je index v poli misí: mise n má index n - 1, finále 11"""
    zavri_okno(p)
    p.click(f'#mapa button[data-i="{i}"]')


def do_oprav(p, tip=0):
    panel(p, 'prace')
    p.click(f'.volba[data-volba="{tip}"]')
    p.click('#na-zkus')
    p.click('#na-oprav')


def napis(p, i, texty, klice=None):
    panel(p, 'prace')
    klice = klice or p.evaluate(f'__lyzak.klice({i})')
    for k, t in zip(klice, texty):
        p.fill(f'#ta-{k}', t)


def videt(p, sel):
    """prvek je celý vidět v okně"""
    return p.locator(sel).first.evaluate('el => { const r = el.getBoundingClientRect(); return r.height > 0 && r.top >= 0 && r.bottom <= innerHeight + 1; }')


def faze(p):
    return p.get_attribute('.hra-mrizka', 'data-faze')


def sedi_vse(p):
    s = p.inner_text('#stav').split()
    return len(s) == 4 and s[1] == s[3]


def rekl(p):
    k = p.locator('.radce-v-kodu')
    return k.inner_text().replace('\xa0', ' ') if k.count() else '(bez rádce)'


def sirky(p):
    return p.inner_text('#stav-sirky').replace('\xa0', ' ')


def sirka_webu(p):
    return p.evaluate("document.querySelector('#web').offsetWidth")


def prepni_sirku(p, w):
    p.click(f'.sirka button[data-sirka="{w}"]')
    p.wait_for_timeout(150)


def prepsane(p, kde):
    return [t.strip() for t in p.locator(f'{kde} .prepsano:visible .kod-text').all_inner_texts()]


def misto(p):
    return p.locator('.blok-edit:visible textarea, .cislo-misto:visible input').first


NEUREZANY = "(() => { const s = document.querySelector('#prohlizec').getBoundingClientRect(); return s.right <= innerWidth + 1 && s.left >= -1; })()"
BEZ_POSUNU = 'document.documentElement.scrollWidth <= window.innerWidth'

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME') or None)
    p = b.new_page(viewport={'width': W, 'height': H}, reduced_motion='reduce')
    p.on('pageerror', lambda e: chyby_konzole.append(str(e)))
    p.on('console', lambda m: chyby_konzole.append(m.text) if m.type == 'error' and 'ERR_FAILED' not in m.text else None)
    p.route(re.compile(r'^https?://'), lambda r: r.abort())
    p.goto(HRA)
    p.wait_for_function('window.__pripraveno', timeout=15000)
    snimek(p, 'start')
    over(p.evaluate(BEZ_POSUNU), 'úvod se neposouvá do stran')

    print('Průchod celou hrou')
    p.click('#start-hrat')
    for mise in MISE:
        i = mise - 1
        over(f'Mise {mise:02d}' in p.inner_text('#mise-lista'), f'běží mise {mise}')
        snimek(p, f'{mise:02d}-1-zacatek')
        over(not p.locator('.editor').is_visible(), f'mise {mise}: v kroku Tipni si není kód vidět')
        if W > 1180:
            over(videt(p, '.volba >> nth=-1'), f'mise {mise}: všechny volby ankety jsou vidět bez posouvání')
        elif W > 899:
            over(videt(p, '#prace .otazka'), f'mise {mise}: otázka ankety je vidět bez posouvání')
        if mise == 1:
            over(sirka_webu(p) == 980, f'mise 1: bez meta viewport vykreslí mobil stránku na 980 px ({sirka_webu(p)})')
            over('980 px' in p.inner_text('#pravitko'), 'mise 1: pravítko ukazuje 980 px')
        panel(p, 'prace')
        ok = p.evaluate(f'__lyzak.MISE[{i}].anketa.ok')
        p.click(f'.volba[data-volba="{(ok + 1) % 3}"]')
        p.wait_for_timeout(700)
        if W > 899:
            over(videt(p, '#na-zkus'), f'mise {mise}: po tipu je vidět tlačítko dál')
        snimek(p, f'{mise:02d}-2-po-tipu')
        p.click('#na-zkus')
        over(not p.locator('.editor').is_visible(), f'mise {mise}: v kroku Zkus není kód vidět')
        if mise == 9:
            if W > 899:
                over(videt(p, '#tahlo'), 'mise 9: ve Zkus je hned vidět táhlo')
            p.fill('#tahlo', '900')
            p.wait_for_timeout(200)
            pozn = p.inner_text('#tahlo-pozn').replace('\xa0', ' ')
            over('málo' in pozn and p.locator('#vrstva .sirka-karty.malo').count() == 1, f'mise 9: na 900 px je nejužší karta pod 220 px ({pozn})')
            p.fill('#tahlo', '1100')
            p.wait_for_timeout(200)
            pozn = p.inner_text('#tahlo-pozn').replace('\xa0', ' ')
            over('stačí' in pozn and sirka_webu(p) == 1100, f'mise 9: na 1100 px karty stačí a náhled má 1100 px ({pozn})')
            over('1100' in p.inner_text('#prace .vyrez-kod'), 'mise 9: výřez ukazuje číslo z táhla')
        else:
            if W > 899:
                over(videt(p, '#prace .cip >> nth=0'), f'mise {mise}: ve Zkus jsou hned vidět čipy')
            p.locator('#prace .cip').first.click()
            p.wait_for_timeout(150)
            prvni = sirky(p)
            for m2, w, cip, radky in PREPSANE_ZKUS:
                if m2 == mise and cip == 0:
                    prepni_sirku(p, w)
                    t = prepsane(p, '#prace')
                    over(t == radky, f'mise {mise}: po prvním čipu je ve výřezu na {w} px přeškrtnuté {radky} ({t})')
            p.locator('#prace .cip').last.click()
            p.wait_for_timeout(150)
            posledni = sirky(p)
            over('✗' in prvni and '✗' not in posledni, f'mise {mise}: ve Zkus první čip nesedí a poslední sedí ({prvni} / {posledni})')
            for m2, w, cip, radky in PREPSANE_ZKUS:
                if m2 == mise and cip == -1:
                    prepni_sirku(p, w)
                    t = prepsane(p, '#prace')
                    over(t == radky, f'mise {mise}: po posledním čipu je ve výřezu na {w} px přeškrtnuté {radky} ({t})')
        if mise == 1:
            over(sirka_webu(p) == 390 and p.locator('#prace .vyrez b').count() == 1, 'mise 1: čip device-width vykreslí stránku na 390 px a výřez hlavy ukáže meta')
        if mise == 5:
            p.click('#pismo-prepinac')
            p.wait_for_timeout(150)
            vyp = sirky(p)
            p.click('#pismo-prepinac')
            over('✗' not in vyp, f'mise 5: rem sedí i bez většího písma ({vyp})')
        if W > 1180:
            over(videt(p, '#na-oprav'), f'mise {mise}: ve Zkus je vidět tlačítko dál')
        snimek(p, f'{mise:02d}-3-zkus')
        p.click('#na-oprav')
        p.wait_for_timeout(900)
        over(faze(p) == 'oprav' and not sedi_vse(p), f'mise {mise}: bez řešení se liší od cíle ({p.inner_text("#stav")} · {sirky(p)})')
        over(p.evaluate(NEUREZANY), f'mise {mise}: náhled není uříznutý ze strany')
        klice = p.evaluate(f'__lyzak.klice({i})')
        if mise == 1:
            over(p.locator('#html-view').is_visible() and p.locator('#html-view .blok-edit').count() == 1, 'mise 1: v kroku Oprav je otevřený index.html s místem v hlavě')
        else:
            n = p.locator('#editor .blok-edit textarea, #editor .cislo-misto input').count()
            over(n == len(klice), f'mise {mise}: ve styl.css jsou místa na psaní jen pro tuhle misi ({n} z {len(klice)})')
        if mise >= 6:
            over(p.locator('#editor .plati').count() >= 1, f'mise {mise}: u dotazů je štítek, jestli teď platí')
        if W > 1180:
            over(videt(p, '#stav'), f'mise {mise}: stav „Sedí X z Y“ je vidět bez posouvání')
            over(misto(p).evaluate('el => { const r = el.getBoundingClientRect(); return r.top >= 0 && r.bottom <= innerHeight + 1; }'), f'mise {mise}: místo na psaní je vidět bez posouvání')
        else:
            p.wait_for_timeout(300)
            over(misto(p).evaluate('el => { const r = el.getBoundingClientRect(), d = document.querySelector(".prepinac-panelu").getBoundingClientRect(); return r.top >= 0 && r.bottom <= (d.top > innerHeight / 2 ? d.top : innerHeight) + 1; }'),
                 f'mise {mise}: místo na psaní je vidět nad přepínačem')
        if mise == 6:
            over('Mobil ✓' in sirky(p) and 'Tablet ✗' in sirky(p), f'mise 6: bez řešení sedí mobil a nesedí tablet ({sirky(p)})')
        if mise == 4:
            over(p.locator('#vrstva .prst').count() == 4, 'mise 4: v náhledu jsou kolečka prstu u všech odkazů')
        snimek(p, f'{mise:02d}-4-oprav')
        for _ in range(3):
            panel(p, 'prace')
            p.click('#napoveda')
        panel(p, 'chat')
        napoveda = p.locator('#chat .bublina pre').inner_text()
        res = p.evaluate(f'__lyzak.reseni({i})')
        over(p.locator('#napoveda').is_disabled() and all(r.strip() in napoveda for t in res for r in t.split('\n')), f'mise {mise}: třetí nápověda ukáže celé řešení')
        napis(p, i, res, klice)
        pockej_okno(p)
        over(faze(p) == 'hotovo' and sedi_vse(p) and '✗' not in sirky(p), f'mise {mise}: řešení projde ({p.inner_text("#stav")} · {sirky(p)}) {rekl(p) if faze(p) != "hotovo" else ""}')
        over(p.locator('.okno .karta').count() == 1, f'mise {mise}: po splnění přijde karta do taháku')
        snimek(p, f'{mise:02d}-5-karta')
        zavri_okno(p)
        snimek(p, f'{mise:02d}-6-hotovo')
        panel(p, 'chat')
        p.click('#k-dalsi')
    over(p.inner_text('#tahak-pocet') == '11', f'v taháku je 11 karet ({p.inner_text("#tahak-pocet")})')

    print('Finále')
    over('Finále' in p.inner_text('#mise-lista') and 'Pruh 1 z 5' in p.inner_text('#mise-lista'), 'po misi 11 běží finále, pruh 1 z 5')
    snimek(p, 'F-1-zacatek')
    res = p.evaluate(f'__lyzak.reseni({FINALE})')
    kl = p.evaluate(f'__lyzak.klice({FINALE})')
    for j, (ks, ts) in enumerate(zip(kl, res)):
        n = p.locator('#editor .blok-edit textarea').count()
        over(n == len(ks), f'finále, pruh {j + 1}: dá se psát jen do míst tohohle pruhu ({n} z {len(ks)})')
        over(not sedi_vse(p), f'finále, pruh {j + 1}: bez řešení nesedí ({p.inner_text("#stav")})')
        p.evaluate("document.querySelector('#zkontrolovat').click()")
        p.wait_for_timeout(200)
        panel(p, 'chat')
        over(p.locator('#vrstva .duch').count() > 0 and p.inner_text('#zive').strip(), f'finále, pruh {j + 1}: po neúspěšné kontrole se ukážou obrysy cíle')
        snimek(p, f'F-{j + 2}-pruh{j + 1}')
        napis(p, FINALE, ts, ks)
        p.wait_for_timeout(400)
        if j < len(kl) - 1:
            over(f'Pruh {j + 2} z 5' in p.inner_text('#mise-lista'), f'finále, pruh {j + 1}: řešení projde a otevře se další pruh {rekl(p)}')
    pockej_okno(p)
    css = p.inner_text('#vysledne-css') if p.locator('#vysledne-css').count() else ''
    over('Všech 5 pruhů' in p.inner_text('#mise-lista') and css, 'finále: po pátém pruhu je web hotový a ukáže se výsledné CSS')
    over(re.search(r'\.karta \{[^}]*@media \(min-width: 768px\) \{[^}]*\}\s*@media \(min-width: 1024px\) \{\s*min-width: 20%;', css) is not None, 'finále: ve výsledném CSS jsou dotazy v .karta vnořené a seřazené od menší šířky')
    snimek(p, 'F-7-vysledek')
    zavri_okno(p)

    print('Šířky, pravítko a dotazy')
    skoc(p, 5); do_oprav(p)
    napis(p, 5, ['flex-direction: row;'])
    pockej_okno(p)
    zavri_okno(p)
    p.evaluate('document.activeElement.blur()')
    panel(p, 'prace')
    for w, smer in [(390, 'column'), (768, 'row'), (1280, 'row')]:
        prepni_sirku(p, w)
        over(p.evaluate("getComputedStyle(document.querySelector('#web').contentDocument.querySelector('header .container')).flexDirection") == smer,
             f'mise 6: na {w} px je hlavička {smer}')
        over(p.evaluate(NEUREZANY), f'mise 6: náhled na {w} px není uříznutý ze strany')
    over('od 768' in p.inner_text('#pravitko'), 'pravítko ukazuje zlom od 768')
    prepni_sirku(p, 390)
    over('neplatí' in p.inner_text('#editor .plati'), f'na mobilu je dotaz označený „teď neplatí“ ({p.inner_text("#editor .plati")})')
    over(prepsane(p, '#editor') == [], 'na mobilu není v hlavičce nic přeškrtnuté')
    prepni_sirku(p, 768)
    over('platí teď' in p.inner_text('#editor .plati'), 'na tabletu je dotaz označený „platí teď“')
    over(prepsane(p, '#editor') == ['flex-direction: column;'], 'na tabletu je sloupec ze základu přeškrtnutý')
    prepni_sirku(p, 1280)
    over('zarizeni' not in p.get_attribute('#prohlizec', 'class'), 'počítač se ukáže v okně prohlížeče, ne v rámečku zařízení')

    skoc(p, 9); do_oprav(p)
    napis(p, 9, p.evaluate('__lyzak.reseni(9)'))
    pockej_okno(p)
    zavri_okno(p)
    panel(p, 'prace')
    t = p.inner_text('#pravitko')
    over('od 768' in t and 'od 1024' in t, f'mise 10: pravítko ukazuje oba zlomy ({t!r})')
    over(p.locator('#editor .plati.ano:visible').count() == 2, 'mise 10: na počítači platí oba dotazy')

    print('Pasti a jiná řešení')
    for mise, texty, veta in CHYBY:
        skoc(p, mise - 1); do_oprav(p)
        napis(p, mise - 1, texty)
        p.wait_for_timeout(1000)
        r = rekl(p) if faze(p) != 'hotovo' else '(mise prošla)'
        over(veta in r and faze(p) != 'hotovo', f'mise {mise}: {texty!r} → {r}')
    for mise, varianty in JINAK.items():
        for t in varianty:
            skoc(p, mise - 1); do_oprav(p)
            napis(p, mise - 1, t)
            pockej_okno(p)
            over(faze(p) == 'hotovo', f'mise {mise} uzná i {t!r} {rekl(p) if faze(p) != "hotovo" else ""}')
            zavri_okno(p)

    print('Našeptávač hodnot')
    skoc(p, 1); do_oprav(p)
    k = p.evaluate('__lyzak.klice(1)')[0]
    p.locator(f'#ta-{k}').fill('')
    p.locator(f'#ta-{k}').press_sequentially('max-width:')
    navrhy = p.locator('.naseptavac:visible button').all_inner_texts()
    over('100%' in navrhy and 'none' in navrhy, f'mise 2: po dvojtečce editor nabídne hodnoty ({navrhy})')
    p.locator('.naseptavac:visible button', has_text='100%').click()
    over(p.input_value(f'#ta-{k}') == 'max-width: 100%;', f'klik na návrh doplní hodnotu se středníkem ({p.input_value(f"#ta-{k}")!r})')
    skoc(p, 5); do_oprav(p)
    p.locator('#ta-' + p.evaluate('__lyzak.klice(5)')[0]).press_sequentially('flex-direction:')
    over(p.locator('.naseptavac:visible button').count() == 0, 'v kapitole Tablet už editor hodnoty nenabízí')

    print('Nápovědy po stupních')
    skoc(p, 5); do_oprav(p)
    panel(p, 'prace'); p.click('#napoveda')
    panel(p, 'chat')
    over('sloupec' in p.inner_text('#chat') and p.locator('#chat .bublina pre').count() == 0, 'první nápověda postrčí, řešení neukáže')
    panel(p, 'prace'); p.click('#napoveda')
    panel(p, 'chat')
    over('flex-direction: row;' in p.inner_text('#chat') and p.locator('#chat .bublina pre').count() == 0, 'druhá nápověda řekne deklaraci')

    print('Začít znovu, uložení postupu')
    p.reload()
    p.wait_for_function('window.__pripraveno', timeout=15000)
    over(p.locator('#hra').is_visible() and p.locator('#mapa button[style*="background"]').count() == 12, 'po obnovení stránky zůstanou hvězdy u 11 misí a finále')
    p.click('#znovu-btn')
    p.click('#o-mise-znovu')
    over(p.locator('#mapa button[style*="background"]').count() == 12, 'Začít znovu jen misi nesmaže postup')
    p.click('#znovu-btn')
    p.click('#o-cela-hra')
    over(p.locator('#start').is_visible() and p.evaluate("JSON.parse(localStorage.getItem('lyzak-v1')).hvezdy") == {}, 'Začít znovu celou hru smaže postup a vrátí úvod')
    p.click('#start-hrat')
    over('Mise 01' in p.inner_text('#mise-lista'), 'po novém začátku běží mise 1')

    if W <= 899:
        print('Mobil: lišta a psaní')
        skoc(p, 5); do_oprav(p)
        panel(p, 'prace')
        p.click('#ta-' + p.evaluate('__lyzak.klice(5)')[0])
        over(p.locator('.sirky-radek').is_hidden(), 'při psaní na mobilu se schová přepínač šířky')
        snimek(p, '06-8-psani')
        p.set_viewport_size({'width': 360, 'height': H})
        p.wait_for_timeout(300)
        over(p.evaluate(BEZ_POSUNU), 'na 360 px se stránka neposouvá do stran')
        snimek(p, '360-lista')

    over(not chyby_konzole, f'konzole bez chyb {chyby_konzole[:3]}')
    b.close()

spatne = [v for v in vysledky if not v[0] and v[1]]
print(f'\n{len(vysledky) - len(spatne)} / {len(vysledky)} v pořádku')
if spatne:
    raise SystemExit(1)
