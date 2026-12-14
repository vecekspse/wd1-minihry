"""Testy hry Trefa. Spuštění: VP=1920x1000 CHROME=/cesta/k/chrome python test_hra.py"""
import os, re
from pathlib import Path
from playwright.sync_api import sync_playwright

KOREN = Path(__file__).resolve().parent.parent
HRA = (KOREN / 'index.html').as_uri()
SNIMKY = Path(__file__).resolve().parent / 'snimky'
SNIMKY.mkdir(exist_ok=True)
W, H = (int(x) for x in os.environ.get('VP', '1920x1000').split('x'))
HRATELNE = list(range(1, 15))
I_FINALE = 14

# platné selektory, které se od vzoru liší
JINAK = {
    1: ['section h2', 'main h2', '  h2  '],
    2: ['a.tlacitko', '.uvod .tlacitko'],
    3: ['header nav a', 'nav > a'],
    4: ['.zapas.zive', 'article.zive', '.rozpis .zive'],
    5: ['a.tlacitko:hover', '.uvod .tlacitko:hover'],
    6: ['.poradi > li:first-child', 'ol li:first-child'],
    7: ['.poradi li:nth-child(2n)', 'li:nth-child(even)'],
    8: ['article:not(.zive)', '.rozpis .zapas:not(.zive)'],
    9: ['[href$=".pdf"]', 'a[href$="pdf"]'],
    10: ['.zapas.zive h3::after', '.zive h3:after'],
    11: [['ol > li:first-child', '.poradi > :nth-child(even)']],
    12: ['.rozpis .zive', 'article.zapas.zive', '.zive.zapas'],
    13: ['footer a.tlacitko', 'footer .container .tlacitko'],
}
# (mise, selektor, část věty, kterou musí Klára říct)
CHYBY = [
    (1, '.h2', 'Tečka vybírá třídu'),
    (1, '<h2>', 'bez špiček'),
    (1, 'h2, h3', 'jiné nadpisy'),
    (1, 'h2 {', 'Závorky'),
    (1, 'h2.', 'nedává smysl'),
    (1, 'font-size: 44px;', 'jen selektor'),
    (1, 'nadpis', 'na stránce není'),
    (4, '.zapas', 'všechny zápasy'),
    (4, '.zapas zive', 'dvě třídy'),
    (4, '.zapas-zive', 'dvě třídy'),
    (4, 'zive', 'Třída se píše s tečkou'),
    (4, '.zivy', 'sedět přesně'),
    (4, '.Zive', 'sedět přesně'),
    (4, 'article', 'Vedle:'),
    (12, '.zapas .zive', 'Mezera znamená'),
    (12, '.zive', 'pravidlo prohrává'),
    (2, 'a', 'všechny odkazy'),
    (2, 'tlacitko', 's tečkou'),
    (3, 'nav', 'celé menu'),
    (3, 'a nav', 'Obráceně'),
    (5, '.tlacitko :hover', 'bez mezery'),
    (5, '.tlacitko', 'pořád'),
    (5, ':hover', 'Samotné'),
    (6, '.poradi:first-child', 'první položku'),
    (6, '.poradi li', 'pět tříd'),
    (7, '.poradi li:nth-child(2)', 'jen jednu'),
    (7, '.poradi li:nth-child(odd)', 'sudé'),
    (8, '.zapas:not .zive', 'do závorek'),
    (8, '.zapas', 'i živý'),
    (8, ':not(.zive)', 'všechno na stránce'),
    (9, 'a href=".pdf"', 'hranatých'),
    (9, 'a[href=".pdf"]', 'celou adresu'),
    (9, 'a[href]', 'všechny odkazy'),
    (9, '.pdf', 'není třída'),
    (10, '.zive::after', 'celé karty'),
    (10, 'h3::after', 'všechny zápasy'),
    (10, '.zive h3 ::after', 'Bez mezery'),
    (11, ['.poradi li:first-child', '.poradi > li:nth-child(even)'], 'Mezera vybere'),
    (13, 'footer a', 'Třída je silnější'),
    (13, '.tlacitko', 'v úvodu'),
]
# mise 14: (deklarace, část věty)
CHYBY_DEKL = [
    ('color: inherit !important;', '!important'),
    ('background-color: #FFFFFF;', 'barva písma'),
    ('color #FFFFFF', 'vlastnost: hodnota'),
]
# co v misi přibude nebo se změní v příběhu (selektor pravidla)
PRIDANO = {3: {'a'}, 11: {'.poradi ul'}, 13: {'footer a'}, 14: {'footer'}}
UBRANO = {3: set(), 13: set(), 14: {'footer|background-color: #E3E8EF;'}}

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
    zavri_okno(p)
    p.click(f'#mapa button[data-i="{mise - 1}"]')


def do_oprav(p, tip=0):
    panel(p, 'prace')
    p.click(f'.volba[data-volba="{tip}"]')
    p.click('#na-zkus')
    p.click('#na-oprav')


def napis(p, texty, dekl=None):
    panel(p, 'prace')
    for i, t in enumerate(texty):
        if t is not None:
            p.fill(f'#ta{i}', t)
    for i, d in enumerate(dekl or []):
        if d is not None:
            p.fill(f'#td{i}', d)


def shadow_styl(p, id, vlastnost):
    return p.evaluate(f"getComputedStyle(document.querySelector('#web-host').shadowRoot.querySelector('[data-t=\"{id}\"]')).{vlastnost}")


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


def lupa(p):
    return (p.locator('#lupa-misto').inner_text() + p.locator('#lupa-dole').inner_text()).replace('\xa0', ' ')


KLIK_NA = """id => { const el = document.querySelector('#web-host').shadowRoot.querySelector(`[data-t="${id}"]`);
  el.dispatchEvent(new MouseEvent('click', { bubbles: true, composed: true, cancelable: true })); }"""
NEUREZANY = "(() => { const s = document.querySelector('#scena').getBoundingClientRect(), r = document.querySelector('#ram').getBoundingClientRect(); return s.right <= r.right + 1 && s.left >= r.left - 1; })()"
BEZ_POSUNU = 'document.documentElement.scrollWidth <= window.innerWidth'

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME') or None)
    p = b.new_page(viewport={'width': W, 'height': H}, reduced_motion='reduce')
    p.on('pageerror', lambda e: chyby_konzole.append(str(e)))
    p.on('console', lambda m: chyby_konzole.append(m.text) if m.type == 'error' and 'ERR_FAILED' not in m.text else None)
    p.route(re.compile(r'^https?://'), lambda r: r.abort())
    p.goto(HRA)
    snimek(p, 'start')
    over(p.evaluate(BEZ_POSUNU), 'úvod se neposouvá do stran')

    print('Průchod hratelnými misemi')
    p.click('#start-hrat')
    for k, mise in enumerate(HRATELNE):
        over(f'Mise {mise:02d}' in p.inner_text('#mise-lista'), f'běží mise {mise}')
        snimek(p, f'{mise:02d}-1-zacatek')
        over(not p.locator('.editor').is_visible(), f'mise {mise}: v kroku Tipni si není kód vidět')
        over(p.locator('.vyrez').count() == 0, f'mise {mise}: v kroku Tipni si není výřez HTML')
        if W > 1180:
            over(videt(p, '.volba >> nth=-1'), f'mise {mise}: všechny volby ankety jsou vidět bez posouvání')
        elif W > 899:
            over(videt(p, '#prace .otazka'), f'mise {mise}: otázka ankety je vidět bez posouvání')
        panel(p, 'prace')
        ok = p.evaluate(f'__trefa.MISE[{mise - 1}].anketa.ok')
        p.click(f'.volba[data-volba="{(ok + 1) % 3}"]')
        p.wait_for_timeout(700)
        if W > 899:
            over(videt(p, '#na-zkus'), f'mise {mise}: po tipu je vidět tlačítko dál')
        snimek(p, f'{mise:02d}-2-po-tipu')
        p.click('#na-zkus')
        over(not p.locator('.editor').is_visible(), f'mise {mise}: v kroku Zkus není kód vidět')
        if W > 899:
            over(videt(p, '#prace .cip >> nth=0'), f'mise {mise}: ve Zkus jsou hned vidět čipy')
        p.locator('#prace .cip').first.click()
        over(p.locator('#vrstva .trefa, #vrstva .navic').count() > 0, f'mise {mise}: zaměřovač ukáže, koho čip trefil')
        over(p.locator('#prace .vyrez .role').count() > 0, f'mise {mise}: výřez HTML ve Zkus ukáže, koho čip trefil')
        p.locator('#prace .cip').last.click()
        if W > 1180:
            over(videt(p, '#na-oprav'), f'mise {mise}: ve Zkus je vidět tlačítko dál')
        snimek(p, f'{mise:02d}-3-zkus')
        p.click('#na-oprav')
        p.wait_for_timeout(900)
        over(faze(p) == 'oprav' and not sedi_vse(p), f'mise {mise}: bez řešení se liší od cíle ({p.inner_text("#stav")})')
        over(p.evaluate(NEUREZANY), f'mise {mise}: náhled není uříznutý ze strany')
        over(p.locator('.blok-edit .vyrez').is_visible(), f'mise {mise}: v kroku Oprav je výřez HTML nad selektorem')
        snimek(p, f'{mise:02d}-4-oprav')
        for _ in range(3):
            panel(p, 'prace')
            p.click('#napoveda')
        panel(p, 'chat')
        napoveda = p.locator('#chat .bublina pre').inner_text()
        res = p.evaluate(f'__trefa.reseni({mise - 1})')
        dek = p.evaluate(f'__trefa.reseniDekl({mise - 1})')
        over(p.locator('#napoveda').is_disabled() and all(t in napoveda for t in res + [d for d in dek if d]), f'mise {mise}: třetí nápověda ukáže celé řešení')
        napis(p, res, dek)
        try:
            p.wait_for_selector('.zaves', timeout=4000)
        except Exception:
            pass
        over(faze(p) == 'hotovo' and sedi_vse(p), f'mise {mise}: řešení projde ({p.inner_text("#stav")}) {rekl(p) if faze(p) != "hotovo" else ""}')
        over(p.locator('.okno .karta').count() == 1, f'mise {mise}: po splnění přijde karta do taháku')
        snimek(p, f'{mise:02d}-5-karta')
        zavri_okno(p)
        snimek(p, f'{mise:02d}-6-hotovo')
        panel(p, 'chat')
        if k == len(HRATELNE) - 1:
            over(p.inner_text('#k-dalsi') == 'Na finále', 'po misi 14 vede tlačítko na finále')
        p.click('#k-dalsi')
    over(p.inner_text('#tahak-pocet') == '14', f'v taháku je 14 karet ({p.inner_text("#tahak-pocet")})')
    over(p.locator('.perla.mam').count() == 4, 'za čtyři kapitoly jsou čtyři medaile')

    print('Finále')
    over('Finále' in p.inner_text('#mise-lista') and faze(p) == 'oprav', 'po misi 14 začne finále')
    snimek(p, 'F-1-zacatek')
    panel(p, 'prace')
    over(p.locator('.blok-edit').count() == 1 and p.locator('.ceka').count() >= 10, 'v prvním pruhu je jedno místo na psaní, ostatní pruhy čekají')
    napis(p, ['a'])
    p.wait_for_timeout(300)
    over(p.locator('#vrstva .duch').count() == 0, 'před kontrolou nejsou obrysy cíle')
    p.click('#zkontrolovat')
    p.wait_for_timeout(300)
    over(p.locator('#vrstva .duch').count() == 3, 'po neúspěšné kontrole se ukážou obrysy cíle')
    snimek(p, 'F-2-kontrola')
    for _ in range(3):
        panel(p, 'prace')
        p.click('#napoveda')
    panel(p, 'chat')
    over('nav a' in p.locator('#chat .bublina pre').inner_text(), 'třetí nápověda ve finále ukáže selektor pruhu')
    pruhy = p.evaluate(f'__trefa.reseni({I_FINALE})')
    for k, pruh in enumerate(pruhy):
        napis(p, pruh)
        p.wait_for_timeout(500)
        if k < len(pruhy) - 1:
            over(f'Pruh {k + 2} z 5' in p.inner_text('#mise-lista'), f'pruh {k + 1} projde a otevře se další')
            if k == 1:
                panel(p, 'prace')
                snimek(p, 'F-3-pruh3')
    try:
        p.wait_for_selector('.zaves', timeout=4000)
    except Exception:
        pass
    over('Turnaj začíná' in p.inner_text('.okno h2') if p.locator('.okno h2').count() else False, 'po posledním pruhu přijde okno s výsledkem')
    css = p.inner_text('#vysledne-css') if p.locator('#vysledne-css').count() else ''
    over('footer .tlacitko {' in css and 'a[href$=".pdf"] {' in css, 'výsledné CSS obsahuje doplněné selektory')
    snimek(p, 'F-4-konec')
    zavri_okno(p)
    over(p.locator('.perla.mam').count() == 5, 'po finále je i pohár')
    over(p.evaluate("JSON.parse(localStorage.getItem('trefa-v1')).hvezdy.F") == 2, 'finále se třemi nápovědami dá dvě hvězdy')
    p.click('#tahak-btn'); snimek(p, 'tahak'); zavri_okno(p)

    print('Zaměřovač, strom HTML a lupa')
    skoc(p, 4); do_oprav(p)
    napis(p, ['.zapas'])
    p.wait_for_timeout(300)
    over(p.locator('#vrstva .navic').count() == 2 and p.locator('#vrstva .trefa').count() == 1, 'mise 4: `.zapas` trefí živý zápas a dva vedle')
    over('vedle 2' in p.inner_text('#stav'), f'stav ukáže počet vedle ({p.inner_text("#stav")})')
    vy = p.locator('.blok-edit .vyrez')
    over(vy.locator('.trefa-tree').count() == 1 and vy.locator('.navic-tree').count() == 2 and vy.locator('.v-cil').count() == 1,
         'výřez HTML: `.zapas` má jednu trefu, dvě vedle a jeden cíl')
    p.check('#tezsi')
    over(vy.locator('.v-cil').count() == 0, 'výřez HTML v těžší verzi cíl neukáže')
    p.uncheck('#tezsi')
    p.click('.zalozka[data-pohled="html"]')
    over(p.locator('#html-view .trefa-tree').count() == 3, 'strom HTML označí tři trefené karty')
    snimek(p, '04-7-strom')
    p.click('.zalozka[data-pohled="css"]')
    p.evaluate('document.activeElement.blur()')
    p.check('#tezsi')
    over(p.locator('#vrstva .duch').count() == 0, 'těžší verze je bez obrysů cíle')
    p.uncheck('#tezsi')
    over(p.locator('#vrstva .duch').count() == 1, 'běžná verze obrys cíle má')
    over(p.locator('#lupa-btn').is_hidden(), 'v misi 4 lupa není')

    skoc(p, 5); do_oprav(p)
    napis(p, ['.tlacitko:hover'])
    p.wait_for_timeout(700)
    zavri_okno(p)
    p.evaluate('document.activeElement.blur()')
    over(p.locator('#mysi-prepinac').is_visible(), 'v misi 5 je přepínač Myš nad tlačítkem')
    s_mysi = shadow_styl(p, 'u-tl', 'backgroundColor')
    p.uncheck('#nad-mysi'); p.wait_for_timeout(200)
    bez_mysi = shadow_styl(p, 'u-tl', 'backgroundColor')
    over(s_mysi == 'rgb(245, 224, 90)' and bez_mysi == 'rgb(20, 33, 61)', f'přepínač myši mění tlačítko ({s_mysi} / {bez_mysi})')
    p.check('#nad-mysi')
    skoc(p, 6)
    over(p.locator('#mysi-prepinac').is_hidden(), 'v misi 6 přepínač myši není')

    skoc(p, 14)
    panel(p, 'prace')
    p.click('.volba[data-volba="1"]'); p.click('#na-zkus')
    p.evaluate(KLIK_NA, 'f-a')
    t = lupa(p)
    over('prohlížeč' in t and 'vyhrává' in t, f'lupa v misi 14 ukáže barvu od prohlížeče ({t[:120]!r})')
    p.click('.cip[data-v="2"]')
    t = lupa(p)
    over(t.index('footer a') < t.index('prohlížeč') and 'inherit' in t, f's `color: inherit` vyhraje pravidlo ze styl.css ({t[:160]!r})')
    snimek(p, '14-7-lupa')
    p.keyboard.press('Escape')
    p.click('#na-oprav')
    for dekl, veta in CHYBY_DEKL:
        napis(p, ['footer a'], [dekl])
        p.wait_for_timeout(1000)
        r = rekl(p) if faze(p) != 'hotovo' else '(mise prošla)'
        over(veta in r and faze(p) != 'hotovo', f'mise 14: {dekl!r} → {r}')
    napis(p, ['footer a'], ['color: #FFFFFF;'])
    p.wait_for_timeout(400)
    over(faze(p) == 'hotovo', 'mise 14 uzná i `color: #FFFFFF;`')
    p.wait_for_selector('.zaves', timeout=5000)
    zavri_okno(p)

    skoc(p, 12)
    panel(p, 'prace')
    p.click('.volba[data-volba="1"]'); p.click('#na-zkus')
    p.evaluate(KLIK_NA, 'z2')
    t = lupa(p)
    over('.zapas' in t and 'je v souboru níž' in t and 'je v souboru výš' in t, f'lupa: `.zapas` vyhrává, protože je níž ({t[:120]!r})')
    r = p.evaluate("(() => { const r = document.querySelector('.lupa').getBoundingClientRect(); return [r.top, r.bottom, innerHeight]; })()")
    over(r[0] >= 0 and r[1] <= r[2], f'lupa je celá vidět bez posouvání ({r})')
    snimek(p, '12-7-lupa')
    p.click('.cip[data-v="2"]')
    t = lupa(p)
    over(t.index('.zapas.zive') < t.index('.zapas ·') and 'je silnější' in t and '1 třída proti 2 třídy' in t.replace('třídám', 'třídy'), f'lupa: `.zapas.zive` vyhrává silou ({t[:160]!r})')
    p.keyboard.press('Escape')
    over(lupa(p) == '', 'lupa se zavře Escapem')
    p.click('#lupa-btn')
    over('Pozadí' in lupa(p), 'lupa jde otevřít i tlačítkem')
    p.click('#lupa-zavri')

    print('Jiné platné zápisy')
    for mise, texty in JINAK.items():
        for t in texty:
            skoc(p, mise); do_oprav(p); napis(p, t if isinstance(t, list) else [t])
            p.wait_for_timeout(300)
            hot = faze(p) == 'hotovo'
            over(hot, f'mise {mise} uzná i `{t}` {"" if hot else rekl(p) + " " + p.inner_text("#stav")}')

    print('Chyby a pasti')
    for mise, text, veta in CHYBY:
        skoc(p, mise); do_oprav(p); napis(p, text if isinstance(text, list) else [text])
        p.wait_for_timeout(1000)
        r = rekl(p) if faze(p) != 'hotovo' else '(mise prošla)'
        over(veta in r and faze(p) != 'hotovo', f'mise {mise}: {text!r} → {r}')
    skoc(p, 4); do_oprav(p)
    p.locator('#ta0').press_sequentially('.zi')
    over(p.locator('.naseptavac button').first.inner_text() == '.zive', 'v kapitole Zaměř editor po tečce nabídne třídy')
    p.locator('.naseptavac button').first.click()
    p.wait_for_timeout(300)
    over(faze(p) == 'hotovo', 'návrh z našeptávače jde vložit')

    print('Uložení a začít znovu')
    p.reload()
    over(p.locator('#hra').is_visible() and p.inner_text('#tahak-pocet') == '14', 'postup se po obnovení zachová')
    skoc(p, 1); do_oprav(p); napis(p, ['x'])
    p.click('#znovu-btn'); snimek(p, 'znovu'); p.click('#o-mise-znovu')
    over(faze(p) == 'tipni' and p.inner_text('#tahak-pocet') == '14', 'Začít znovu jen misi')
    p.click('#znovu-btn'); p.keyboard.press('Escape')
    over(p.evaluate('document.activeElement.id') == 'znovu-btn', 'okno se zavře Escapem a vrátí fokus')

    print('Návaznosti')
    stavy = p.evaluate("""(() => { const out = [];
      const radky = (ps, sel) => ps.flatMap(r => { const s = sel(r); return s ? r.decls.map(d => s + '|' + d) : []; });
      for (let m = 1; m <= 14; m++) { const ps = __trefa.pravidlaMise(m);
        out.push([radky(ps, r => r.edit ? r.start : r.sel), radky(ps, r => r.sel)]); }
      return out; })()""")
    for m in range(2, 15):
        zac, kon = set(stavy[m - 1][0]), set(stavy[m - 2][1])
        chybi = kon - zac - UBRANO.get(m, set())
        navic = {x for x in zac - kon if x.split('|')[0] not in PRIDANO.get(m, set())}
        over(not chybi and not navic, f'mise {m} začíná tam, kde skončila {m - 1} ' + ('' if not (chybi or navic) else f'chybí {chybi} navíc {navic}'))
    rozdily = p.evaluate("""(() => { const out = [];
      for (let m = 1; m <= 14; m++) { const ps = __trefa.pravidlaMise(m);
        const css = sel => ps.map(r => (sel(r) || '') + '{' + r.decls.join('') + '}').join('');
        out.push(css(r => r.edit ? r.start : r.sel) !== css(r => r.sel)); }
      return out; })()""")
    over(all(rozdily), f'v každé misi se výchozí kód liší od cíle {rozdily}')

    print('Okraje')
    p.click('#znovu-btn')
    p.click('#o-cela-hra')
    over(p.locator('#start').is_visible(), 'Začít znovu celou hru vrátí úvod')
    p.click('#start-hrat')
    over(p.inner_text('#tahak-pocet') == '0', 'a smaže postup')
    skoc(p, 1); do_oprav(p)
    napis(p, ['h2{} body { display: none } <img src=x onerror="window.__utok=1">'])
    p.wait_for_timeout(600)
    over(p.evaluate('window.__utok === undefined'), 'žákův text nespustí skript')
    over(p.locator('#web-host').evaluate("h => getComputedStyle(h.shadowRoot.querySelector('.web')).display") != 'none', 'žákův text nevloží vlastní pravidlo')
    over(p.evaluate(BEZ_POSUNU), 'stránka se neposouvá do stran')
    p.set_viewport_size({'width': 360, 'height': 740})
    for mise in [1, 5, 11, 14, I_FINALE + 1]:
        skoc(p, mise)
        over(p.evaluate(BEZ_POSUNU), f'na 360 px se mise {mise} neposouvá do stran')
        snimek(p, f'360-{mise}')
    p.close()

    print('Live Server')
    zdroj = (KOREN / 'index.html').read_text(encoding='utf-8')
    vlozeno = re.sub('</body>', lambda m: '<script>window.__live=1</script>' + m.group(0), zdroj, flags=re.I)
    ls = b.new_page(viewport={'width': W, 'height': H})
    ls.on('pageerror', lambda e: chyby_konzole.append('live server: ' + str(e)))
    ls.route(re.compile(r'^https?://'), lambda r: r.fulfill(content_type='text/html', body=vlozeno) if r.request.url == 'http://trefa.test/' else r.abort())
    ls.goto('http://trefa.test/')
    over(ls.evaluate('!!window.__trefa && window.__live === 1') and ls.locator('#start').is_visible(), 'hra se spustí i s vloženým skriptem Live Serveru')
    over(not re.search(r'</(body|head|svg)>', zdroj[zdroj.index('<script>'):zdroj.rindex('</script>')], re.I), 've skriptu není neošetřená zavírací značka')
    b.close()

over(not chyby_konzole, 'konzole bez chyb ' + str(chyby_konzole[:5]))
spatne = [t for ok, t in vysledky if not ok]
print(f'\n{W}x{H}: {len(vysledky) - len(spatne)} z {len(vysledky)} prošlo')
raise SystemExit(1 if spatne else 0)
