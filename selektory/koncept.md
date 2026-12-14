# Trefa – koncept webové hry o selektorech a kaskádě

9. 12. 2026 · celá hra hotová (14 misí a finále), čeká na zahrání učitelem

## Shrnutí

Trefa je hra v prohlížeči na čtyři vyučovací hodiny. Studentský parlament chystá Turnaj tříd a web turnaje má hotový vzhled: grafička Sára poslala styl, jen u něj chybí, **komu patří**. Žák za 14 misí píše a opravuje selektory, aby styl trefil správné prvky. Ve finále mu ze souboru zmizí všechny selektory a doplní je znovu.

- **Pro koho:** 1. ročník SŠ, 15 let. Znají HTML (Útulek Pelech), základy CSS (Bublina) a flex (FlexFix).
- **Místo v sérii:** po FlexFixu, před responzivitou a gridem. Bublina selektory jen ukázala ke čtení, tady je žák poprvé píše sám.
- **Délka:** 4 hodiny, v každé asi 25 minut hry a zbytek práce na webu About me.
- **Ve hře není:** `+`, `~`, stylování přes `#id` (jen jedna věta v misi 13), média dotazy.
- **Co žák na konci umí:** vybere prvek značkou, třídou, potomkem, přímým dítětem, atributem, dvěma třídami, stavem, pořadím i zápornou podmínkou a přidá před prvek nebo za něj obsah z CSS. Když pravidlo nefunguje, umí zjistit proč: jestli prvek netrefil, nebo ho přebilo jiné pravidlo.

## Výukové cíle

Hra staví na jedné myšlence: selektor je **zaměřovač**. Míří na prvky v HTML a styl dostanou jen ty, které trefí. Když dva selektory trefí stejný prvek, vyhraje silnější, a při shodě ten níž.

Po hře žák:

1. napíše selektor značkou (`h2`), třídou (`.tlacitko`) a potomkem (`nav a`) a ví, co znamená tečka a mezera,
2. ví, že prvek může mít víc tříd (`class="zapas zive"`), a vybere ho kteroukoli z nich,
3. vybere prvek ve stavu `:hover` a podle pořadí: `:first-child` a `:nth-child(even)` a `(odd)`,
4. vybere „všechny kromě“ přes `:not()`,
5. vybere prvek podle atributu: `a[href$=".pdf"]` (končí na) a ví o `^=` (začíná na),
6. přidá obsah z CSS přes `::before` a `::after` a ví, že bez `content` se nic neukáže,
7. rozliší potomka (`.poradi li`, kdekoli uvnitř) a přímé dítě (`.poradi > li`),
8. rozliší `.zapas .zive` (uvnitř) a `.zapas.zive` (obě třídy na jednom prvku),
9. ví, že při stejné síle vyhraje pravidlo níž v souboru,
10. porovná sílu selektorů: víc tříd vyhrává, při stejném počtu tříd rozhodnou značky,
11. ví, že barva a písmo se dědí, ale odkaz má vlastní barvu od prohlížeče, a použije `color: inherit`,
12. najde ve vývojářských nástrojích (F12) přeškrtnuté pravidlo a opraví ho bez `!important`.

## Typické chybné představy

| Představa žáka | Co hra odpoví |
| --- | --- |
| Značka se píše s tečkou (`.h2`) | „Tečka vybírá třídu. Značka se píše bez tečky.“ |
| Třída se píše bez tečky (`tlacitko`) | „Bez tečky hledá prohlížeč značku `<tlacitko>`. Třída se píše s tečkou.“ |
| Ve stylu se píše značka se špičkami (`<h2>`) | „Ve stylu se píše jen jméno značky, bez špiček.“ |
| Na velikosti písmen a háčcích v názvu třídy nezáleží | „Jméno třídy musí sedět přesně, i velká písmena a háčky.“ |
| `a` vybere jen ten odkaz, na který myslím | zaměřovač ukáže červeně se štítkem „vedle“, co je vybrané navíc: „Tohle vybere všechny odkazy. Tlačítko má třídu, vyber ho podle ní.“ |
| Selektor `nav` obarví i odkazy v menu | „`nav` vybere celé menu. Odkazy v něm vybereš `nav a`.“ |
| `class="zapas zive"` je jedna třída | „To jsou dvě třídy. Mezera v `class` je odděluje.“ |
| Na mezeře v selektoru nezáleží | „Mezera znamená ‚uvnitř‘. `.zapas.zive` bez mezery je jeden prvek s oběma třídami.“ |
| Stav se píše s mezerou (`.tlacitko :hover`) | „Stav patří přímo k prvku, bez mezery: `.tlacitko:hover`.“ |
| `:first-child` patří seznamu (`.poradi:first-child`) | „Tohle hledá seznam, který je první. Ty hledáš první položku: `.poradi li:first-child`.“ |
| `:nth-child(2)` je každý druhý | „Číslo vybere jen jednu položku. Každou druhou vybere `even`.“ |
| `:not` se píše bez závorek (`.zapas:not .zive`) | „Co vynechat, patří do závorek: `.zapas:not(.zive)`.“ |
| Atribut se píše jako v HTML (`a href=".pdf"`) | „Atribut patří do hranatých závorek: `a[href$=".pdf"]`.“ |
| `=` stačí i na konec adresy (`a[href=".pdf"]`) | „`=` chce celou adresu. Konec adresy vybere `$=`.“ |
| `::after` ukáže text sám | „Bez `content` se nic nepřidá.“ (v kroku Zkus) |
| `::after` přidá obsah za celou kartu, i když chci za nadpis | „Teď se štítek přidá na konec celé karty. Chceš ho za nadpis: `.zive h3::after`.“ |
| Potomek a dítě je totéž | „Mezera vybere `li` kdekoli uvnitř, i ve vnořeném seznamu. Jen přímé děti vybere `>`.“ |
| Vyhraje pravidlo, které je v souboru dřív | Tipni si v misi 12 a lupa v náhledu |
| Delší selektor je silnější (`footer a` přebije `.tlacitko`) | „Třída je silnější než dvě značky. Přidej třídu: `footer .tlacitko`.“ |
| `!important` vyřeší všechno | „Zabere, ale pak už to nepřebije nic. Zesil selektor.“ |
| Odkaz zdědí barvu po rodiči | „Odkaz má vlastní modrou od prohlížeče. Vyber přímo ho a dej mu `color: inherit`.“ |

## Příběh a svět

Žák je nový člen studentského parlamentu. Za 14 dní je **Turnaj tříd** (florbal, volejbal a stolní tenis) a web turnaje musí ukazovat pořadí a rozpis zápasů.

- **Dominik** – předseda parlamentu. Píše krátce a hlídá termín.
- **Vojta** – vede pořadí a rozpis. Pořád něco přepisuje a občas tím něco rozbije.
- **Sára** – grafička. Posílá hotový styl a neví, komu ho dát.
- **Klára** – ze třetího ročníku, dělá weby. Vysvětluje a dává nápovědy.

- Příběh se vypráví jen ve skupinovém chatu parlamentu.
- **Rozdělení práce:** Sára dodá **co** (deklarace), žák napíše **komu** (selektor). Tak je to celou hru.
- **Odměny:** za každou kapitolu medaile, po finále pohár.
- **Tón:** normální čeština, žádný slang ani emoji. Soupeření tříd je přátelské.

## Web na začátku

Jedna stránka `index.html`. HTML žák nepíše. Prvky, které přibydou v příběhu, doplní hra a postava o tom napíše.

```html
<header>
  <div class="container">
    <a class="logo" href="index.html">Turnaj tříd</a>
    <nav>
      <a href="index.html">Výsledky</a>
      <a href="rozpis.html">Rozpis</a>
      <a href="fotky.html">Fotky</a>
    </nav>
  </div>
</header>
<main>
  <section class="uvod">
    <div class="container">
      <h1>Turnaj tříd</h1>
      <p>Pátek 21. května, tělocvična a hřiště</p>
      <a class="tlacitko" href="#rozpis">Kdy hraje tvoje třída</a>
    </div>
  </section>
  <section class="vysledky">
    <div class="container">
      <h2>Průběžné pořadí</h2>
      <ol class="poradi">
        <li>2.B <span>14 bodů</span></li>
        <!-- další čtyři třídy -->
      </ol>
    </div>
  </section>
  <section class="rozpis" id="rozpis">
    <div class="container">
      <h2>Rozpis zápasů</h2>
      <p>Pravidla: <a href="florbal.pdf">florbal</a>, <a href="volejbal.pdf">volejbal</a>, <a href="tenis.pdf">stolní tenis</a></p>
      <article class="zapas">
        <h3>Volejbal</h3>
        <p>1.B – 3.A · 9:00 · 2 : 0</p>
      </article>
      <article class="zapas zive">
        <h3>Florbal</h3>
        <p>1.A – 2.C · právě se hraje</p>
      </article>
      <article class="zapas">
        <h3>Stolní tenis</h3>
        <p>2.B – 1.C · 11:30</p>
      </article>
    </div>
  </section>
</main>
<footer>
  <div class="container">
    <p>Pořádá studentský parlament</p>
    <a href="kontakt.html">Napiš nám</a>
  </div>
</footer>
```

- `styl.css` je od začátku skoro celý: reset, proměnné v `:root`, písmo, `.container`, flex v hlavičce a v patičce, karty zápasů. To všechno žák zná a je to zamčené.
- Hlavička je tmavá a úvod azurový. Patička je do mise 14 světle šedá.
- **Kód obsahuje jen pravidla platná v dané misi.** Pravidlo, ke kterému žák píše selektor, se objeví až v jeho misi.

## Kroky mise

**Tipni si → Zkus → Oprav**, potom karta do taháku, stejně jako v ostatních hrách.

1. **Tipni si:** anketa se třemi obrázky výsledku, hlasují i postavy.
2. **Zkus:** čipy mění **selektor**, deklarace zůstávají. Zaměřovač v náhledu hned ukáže, koho selektor trefil. Poznámka pod čipem řekne, co vybírá, třeba „Všechny odkazy na stránce, i logo a menu.“ Pod čipy je **výřez HTML** (viz níž).
3. **Oprav:** žák píše selektor do zvýrazněného místa před `{`. Hned nad ním je stejný výřez HTML. Deklarace od Sáry jsou vidět a jsou zamčené. Jen v misi 14 píše celé pravidlo: selektor do jednoho pole, deklaraci do druhého.

Karta v taháku obsahuje: selektor, koho vybírá, český překlad, ukázku, „Kde to potkáš“ a „Na svém webu“.

### Ukázka: mise 12

- **Zpráva (Vojta):** „Uklidil jsem styl a pravidlo `.zapas` přesunul dolů. Nic jsem nesmazal, a přesto živý zápas přestal svítit.“
- **Tipni si:** „Obě pravidla mají jednu třídu. `.zive` je v souboru nahoře, `.zapas` dole. Jaké pozadí bude mít živý zápas?“
  - A) žluté, protože `.zive` je přesnější,
  - B) bílé, protože vyhraje pravidlo níž,
  - C) žádné, protože se pravidla vyruší.

  Správně B. Hlasy: Vojta A, Sára A, Dominik B.
- **Vysvětlení (Klára):** „Béčko. Když jsou dvě pravidla stejně silná, vyhraje to, které je v souboru níž.“
- **Zkus** (selektor pravidla se žlutým pozadím):
  - `.zive`: „Stejná síla jako `.zapas`. Prohraje, protože je výš.“
  - `.zapas .zive`: „Hledá `.zive` uvnitř `.zapas`. Takový prvek tu není.“
  - `.zapas.zive`: „Prvek s oběma třídami. Dvě třídy vyhrají nad jednou.“
- **Oprav:** „Zesil selektor, aby vybral jen živý zápas a vyhrál.“
- **Nápovědy:** 1) „Selektor musí být silnější než `.zapas`.“ 2) „Dvě třídy jednoho prvku se píšou k sobě bez mezery.“ 3) hotové řešení `.zapas.zive`.
- **Past:** `.zapas .zive`: „Mezera znamená ‚uvnitř‘. Hledáš jeden prvek s oběma třídami, piš je k sobě.“
- **Karta:** `.zapas.zive`, „prvek, který má obě třídy“. Kde to potkáš: varianty karet (vyprodáno, novinka, sleva). Na svém webu: „Otevři F12, klikni na prvek, který nevypadá, jak chceš, a najdi přeškrtnuté pravidlo.“

## Mise

Kapitoly: **Zaměř** (1–4), **Přesně** (5–8), **Na míru** (9–11), **Kdo vyhraje** (12–14) a finále.

### Hodina 1: Zaměř

| # | Den a zpráva v chatu | Co se učí a koho vybírá | Kde to potkáš | Hotovo, když |
| --- | --- | --- | --- | --- |
| 1 | 14 · Sára: „Nadpisy sekcí vypadají jako v sešitě. Styl pro ně mám, chybí mu jen selektor.“ | selektor značkou: `h2` | nadpisy článků | oba `h2` mají Sářin styl, `h1` a `h3` se nezměnily |
| 2 | 13 · Dominik: „Odkaz ‚Kdy hraje tvoje třída‘ nikdo nevidí. Má to být tlačítko.“ | selektor třídou: `.tlacitko`; tečka = třída | tlačítka | jen odkaz s `class="tlacitko"` je tlačítko, menu ani ostatní odkazy ne |
| 3 | 12 · Vojta: „Chtěl jsem bílé menu. Teď jsou bílé i odkazy na pravidla a na světlém pozadí nejsou vidět.“ | potomek: `a` přepsat na `nav a`; mezera = uvnitř | menu | odkazy v menu jsou bílé, odkazy na pravidla a v patičce jsou zase vidět |
| 4 | 11 · Dominik: „Florbal 1.A proti 2.C se právě hraje. Ten zápas musí svítit.“ | víc tříd na jednom prvku: `class="zapas zive"`, vybrat `.zive` | „právě živě“, vybraná položka | žlutý je jen živý zápas |

### Hodina 2: Přesně

| # | Den a zpráva v chatu | Co se učí a koho vybírá | Kde to potkáš | Hotovo, když |
| --- | --- | --- | --- | --- |
| 5 | 10 · Vojta: „Najedu na tlačítko myší a nic. Vypadá jako obrázek, ne jako tlačítko.“ | stav: `.tlacitko:hover` | tlačítka a odkazy skoro všude | pod myší je tlačítko žluté, bez myši zůstane tmavé |
| 6 | 9 · Dominik: „Kdo vede, se musí poznat na první pohled.“ | pořadí: `.poradi li:first-child` | žebříčky, první článek | první třída v pořadí je žlutá a tučná, ostatní ne |
| 7 | 8 · Vojta: „Když čtu body, ujede mi oko o řádek vedle.“ | `.poradi li:nth-child(even)`; v kroku Zkus i `odd` a číslo | tabulky, ceníky, rozvrhy | každý druhý řádek je podbarvený, první zůstal žlutý |
| 8 | 7 · Sára: „Ostatní zápasy ať jsou šedé. Živý musí být vidět přes celou tělocvičnu.“ | „všechny kromě“: `.zapas:not(.zive)` | neaktivní položky, vyprodané zboží | volejbal a stolní tenis jsou šedé, živý zápas zůstal žlutý |

### Hodina 3: Na míru

| # | Den a zpráva v chatu | Co se učí a koho vybírá | Kde to potkáš | Hotovo, když |
| --- | --- | --- | --- | --- |
| 9 | 6 · Vojta: „Lidi klikají na pravidla a diví se, že se jim stahuje soubor.“ | atribut: `a[href$=".pdf"]`; v kroku Zkus i `a[href]` a `a[href="florbal.pdf"]` | odkazy ke stažení, odkazy mimo web | tři odkazy na PDF vypadají jako štítek souboru, ostatní odkazy ne |
| 10 | 5 · Dominik: „K živému zápasu chci štítek ŽIVĚ. Ať zmizí sám, až Vojta zápas přepne.“ | obsah z CSS: `.zive h3::after` s `content` | štítky „nové“, ikonky u odkazů, uvozovky u citátů | za nadpisem živého zápasu je štítek ŽIVĚ, u ostatních není |
| 11 | 4 · Vojta: „Přidal jsem ke každé třídě body po sportech. Teď svítí i řádky se sporty.“ | přímé dítě: `.poradi li` přepsat na `.poradi > li` (dva selektory) | menu s podmenu, komentáře s odpověďmi | žlutá a pruhy jsou jen u tříd, ne u sportů pod nimi |

### Hodina 4: Kdo vyhraje a finále

| # | Den a zpráva v chatu | Co se učí a koho vybírá | Kde to potkáš | Hotovo, když |
| --- | --- | --- | --- | --- |
| 12 | 3 · Vojta: „Uklidil jsem styl a pravidlo `.zapas` přesunul dolů. Nic jsem nesmazal, a přesto živý zápas přestal svítit.“ | při stejné síle vyhraje pravidlo níž; zesílit na `.zapas.zive` | varianty karet | živý zápas zase svítí, pravidla zůstala na svých místech |
| 13 | 2 · Sára: „Do patičky jsem dala tlačítko Přihlas tým. Napsala jsem mu žlutou přes `footer a` a je pořád tmavé.“ | síla: třída přebije dvě značky; `footer a` přepsat na `footer .tlacitko` | tlačítka v různých částech webu | tlačítko v patičce je žluté, v úvodu zůstalo tmavé a odkaz Napiš nám se nezměnil |
| 14 | 1 · Sára: „Patička je tmavá a text bílý. Jenže odkaz Napiš nám zůstal modrý a na tmavém pozadí není vidět.“ | dědičnost: odkaz má barvu od prohlížeče; nové pravidlo `footer a { color: inherit; }` | patičky, tmavé pruhy | odkaz v patičce je bílý jako text kolem |

Každá mise začíná ve stavu, ve kterém skončila předchozí. Co přibude v příběhu, oznámí postava:

- **Mise 3:** pravidlo `a { color: #FFFFFF; text-decoration: none; }` napsal Vojta. Žák jeho selektor opravuje, nepíše nový.
- **Mise 8:** Sářin styl má jen barvy, které už žák zná (šedé pozadí a tmavě šedé písmo, kontrast 6,4 : 1).
- **Mise 9:** `$=` je „končí na“. Karta zmíní i `^=` („začíná na“, třeba `a[href^="http"]` pro odkazy mimo web).
- **Mise 10:** Sára pošle deklarace i s `content: "ŽIVĚ";`. Čip v kroku Zkus bez `content` ukáže, že se pak nic nepřidá. Karta zmíní i `::before`. Štítek je text z CSS, proto ho čtečka nemusí přečíst; na důležitý obsah patří HTML.
- **Mise 11:** Vojta přidá ke každé třídě vnořený seznam bodů po sportech a Sára k němu styl. Pravidla z misí 6 a 7 teď trefí i vnořené položky. Žák opraví oba selektory.
- **Mise 12:** Vojta přesune pravidlo `.zapas` pod `.zive`. Žák znovu otevře selektor z mise 4, protože se opravuje starý kód.
- **Mise 13:** Sára přidá do patičky tlačítko Přihlas tým a pravidlo `footer a` se žlutým pozadím. Žák opraví jeho selektor.
- **Mise 14:** Sára obarví patičku tmavě (`footer { background-color: …; color: #FFFFFF; }`). Žák napíše celé nové pravidlo. Projde `color: inherit` i `color: #FFFFFF`. Jako jediná mise mění v kroku Zkus deklaraci, ne selektor: čipy `color: var(--azur);`, `color: #FFFFFF;` a `color: inherit;` u pravidla `footer a`. Poznámka u `inherit` řekne, že půjde s barvou patičky, až ji Sára změní.

**Síla selektoru** je ve hře popsaná slovy, bez čísel: „1 třída a 1 značka“. Pravidlo zní: víc tříd vyhrává. Při stejném počtu tříd rozhodnou značky. Při shodě vyhrává pravidlo níž. Stav (`:hover`, `:first-child`) a atribut se počítají jako třída, `:not(.zive)` jako to, co má v závorce. Vysvětlení v misi 13 přidá jednu větu: „Ještě silnější je `#id`, proto se na styl nepoužívá.“ Odborný název *specificita* je až na kartě mise 13.

## Finále: den turnaje

Den 0 · Vojta: „Chtěl jsem přejmenovat třídu přes Najít a nahradit a smazal jsem všechny selektory. Deklarace zůstaly.“ Dominik: „V osm se začíná. Zvládneš je doplnit?“

Žák dostane `styl.css`, ve kterém jsou deklarace, ale chybí selektory. Doplňuje je po pruzích. Každý pruh má v chatu jednu větu zadání od Sáry a dvě nápovědy, nad prvním selektorem pruhu je výřez HTML. Pruh se kontroluje průběžně a po splnění se zamkne. Obrysy cíle zaměřovače se ukážou po prvním tlačítku **Zkontrolovat pruh**, které neprojde (v těžší verzi vůbec). Pořadí pravidel v souboru je stejné jako na konci mise 14, takže síla a pořadí rozhodují i tady.

| Pruh | Selektory, které žák doplní | Předvyplněno | Mise |
| --- | --- | --- | --- |
| 1 Hlavička | `nav a` | reset, `:root`, `body`, `.container`, hlavička a logo | 3 |
| 2 Úvod | `.tlacitko`, `.tlacitko:hover` | `.uvod`, `h1` | 2, 5 |
| 3 Pořadí | `h2`, `.poradi > li:first-child`, `.poradi > li:nth-child(even)` | `.poradi`, vnořený seznam | 1, 6, 7, 11 |
| 4 Rozpis | `a[href$=".pdf"]`, `.zapas.zive`, `.zapas:not(.zive)`, `.zive h3::after` | `.zapas` | 4, 8, 9, 10, 12 |
| 5 Patička | `footer .tlacitko`, `footer a` | `footer` | 13, 14 |

Projde každý selektor, se kterým stránka vypadá stejně jako cíl, třeba `.poradi > :first-child` místo `.poradi > li:first-child`.

Přepínač **Myš nad tlačítkem** je ve finále pořád. Kontrola porovná oba stavy, bez myši i s myší, takže `.tlacitko:hover` musí sedět, i když je přepínač vypnutý.

Po finále hra ukáže okno se jménem, hvězdami, celým `styl.css` ke zkopírování a výzvou ke snímku obrazovky. Dostane se za něj pohár.

## Zpětná vazba a kontrola

- **Kontroluje se výsledek:** hra vykreslí stránku žáka a cílovou a porovná spočítané vlastnosti (barvy, písmo, pozadí, podtržení, obsah `::after`) a polohu **sledovaných prvků**. Sledují se i prvky, které se změnit **nesmějí** (ostatní odkazy, `h1`, další zápasy, vnořené položky), protože typická chyba je vybrat víc, než je potřeba.
- **`:hover`:** hra pro kontrolu i pro přepínač **Myš nad tlačítkem** nahradí `:hover` vlastní třídou a dá ji tlačítku i všem jeho rodičům, jako to dělá prohlížeč. Selektor `:hover` bez tlačítka proto neprojde.
- **Neplatný selektor** (třeba `.zapas.` nebo `nav,`) hru nerozbije. Zaměřovač nic neukáže a pod editorem je věta „Selektor zatím nedává smysl.“
- **`!important`** neprojde: hra ho pozná v textu a odpoví pastí. Výsledek by jinak seděl a žák by si odnesl špatný návyk.
- **Sedí X z Y**, kde Y jsou všechny sledované prvky, a když selektor trefí i prvky, které nemá, k tomu „vedle 2“.
- **Nápovědy ve třech stupních:** postrčení, typ selektoru, hotové řešení.
- **Editor napovídá:** v kapitole Zaměř nabídne po napsání tečky třídy, které v HTML jsou. Pak už ne.
- **Hvězdy:** mise bez nápovědy 3, s jednou 2, s více 1. Ve finále se nápovědy sčítají za všechny pruhy: bez nápovědy 3, do tří nápověd 2, jinak 1. Celkem jde získat 45 hvězd.

## Rozložení obrazovky

```text
Mapa misí: 01–14, F
Lišta mise: Mise 12 Kdo je níž · ① Tipni si — ② Zkus — ③ Oprav · věta „co teď“
+------------------+----------------------+----------------------------------+
| Chat parlamentu  | Pracovní panel       | Náhled v rámečku prohlížeče      |
| zprávy, zadání,  | Tipni si: anketa     | zaměřovač, „Sedí X z Y“,         |
| nápovědy,        | Zkus: čipy selektorů | Myš nad tlačítkem (od mise 5),   |
| reakce           | Oprav: styl.css a    | lupa (od mise 12)                |
|                  | index.html, žák píše |                                  |
|                  | selektor             |                                  |
+------------------+----------------------+----------------------------------+
```

- **Pracovní panel** ukazuje jen to, na čem se právě pracuje. Kód žák uvidí až v kroku Oprav. Na tabletu a mobilu se přepínač jmenuje Chat / Anketa, Chat / Zkus a Chat / Kód podle kroku.
- **Zaměřovač** (vizualizace tématu, jako osy ve FlexFixu):
  - prvky, které selektor trefil, mají plný obrys v akcentní barvě,
  - prvky, které má trefit a ještě netrefil, mají čárkovaný obrys cíle,
  - prvky, které selektor trefit nemá, mají červený obrys a štítek „vedle“ (připomínka učitele: „navíc“ nesedělo, když selektor trefí jiný prvek, třeba `h3` místo `h2`).
- **Výřez HTML** (připomínka učitele: bez HTML před očima není jasné, co selektor vybírá): ve Zkus pod čipy, v Oprav hned nad selektorem. Ukazuje jen část `index.html`, které se mise týká (v datech mise `vyrez`: seznam prvků; jejich rodiče se doplní, ostatní sourozenci jsou `…`; `vyrezOd` výřez zkrátí, aby začínal až u daného prvku, třeba u seznamu `.poradi`). Řádky mají stejné značky jako zaměřovač: štítek „trefa“, červený štítek „vedle“ a čárkovaný cíl (v těžší verzi bez cíle). U sbaleného kusu se trefy uvnitř jen spočítají, třeba „vedle 2×“. HTML je v námořnickém rámečku, aby se nepletlo s černým CSS.
- **Strom HTML** v záložce HTML podbarví prvky, které selektor trefil. Žák tak vidí, jak selektor míří do HTML.
- **Lupa** (od mise 12): klik na prvek v náhledu ukáže pravidla, která mu nastavují sledovanou vlastnost, jako panel Styles v F12. Vítěz je nahoře, poražená pravidla jsou přeškrtnutá a mají důvod: „slabší: 1 třída proti 2 třídám“, „výš v souboru“. V misích 12 a 13 lupa ukazuje pozadí, v misi 14 barvu písma: u odkazu přidá řádek „prohlížeč · modrá pro odkazy“, a když vlastnost nedává žádné pravidlo, napíše, že ji prvek dědí od rodiče. Na mobilu se lupa ukáže pod náhledem, protože náhled je tam malý.
- **Přepínač Počítač / Mobil** hra nemá, web se na mobilu chová stejně.
- Tablet, mobil, mapa misí, taháček, Začít znovu a ukládání postupu fungují podle constitution.

### Paleta „Tělocvična“

| Barva | Kde | Kontrast s námořnickou |
| --- | --- | --- |
| azurová `#4CC9F0` | hlavní tlačítko, aktuální krok, zvýraznění v editoru, zaměřovač, úvod webu | 8,3 : 1 |
| námořnická `#14213D` | text, hlavička, tlačítko a patička webu | – |
| citronová `#F5E05A` | zvýraznění na webu: živý zápas, vedoucí třída, tlačítko pod myší | 11,9 : 1 |
| ledová `#F4F7FB` | pozadí webu | 14,9 : 1 |

- Bílý text je jen na námořnické (16 : 1). Azurová ani citronová se nepoužijí jako barva písma na světlém pozadí.
- Paleta se liší od ostatních her: FlexFix má sytě modrou a růžovou, Pelech oranžovou a petrolejovou, Bublina fialovou.
- Učitel paletu schválil na prototypu 9. 12. 2026. Je zapsaná v constitution.

**Písma:** nadpisy hry i webu v jednom výrazném sportovním písmu (návrh: Barlow Condensed), ovládání hry v IBM Plex Sans a kód v IBM Plex Mono.

## Plán hodin a přenos na web About me

| Hodina | Ve hře | Pak na vlastním webu |
| --- | --- | --- |
| 1. | 7 min nástup naživo, kapitola Zaměř | najít pravidla, která vybírají víc, než mají (třeba `a` nebo `p`), a přepsat je na třídu nebo potomka |
| 2. | 3 min rozcvička, kapitola Přesně | přidat `:hover` odkazům a tlačítkům, podbarvit každý druhý řádek tabulky nebo seznamu |
| 3. | 3 min rozcvička, kapitola Na míru | odlišit odkazy ke stažení nebo mimo web atributem, přidat štítek přes `::after` |
| 4. | 3 min rozcvička, kapitola Kdo vyhraje a finále | otevřít F12 na pravidle, které nefunguje, najít, kdo ho přebil, a opravit ho bez `!important` |

**Nástup naživo „Selektor naživo“:** učitel čte selektory a postaví se jen ti, koho vybírají. Žáci jsou značky `zak`, třídy si nesou na lístcích (`.bryle`, `.mikina`) a řady lavic jsou rodiče (`.rada-1`).

- `zak`: všichni,
- `.bryle`: jen s brýlemi,
- `.rada-1 .bryle`: s brýlemi v první řadě,
- `.bryle.mikina`: s brýlemi i v mikině,
- `.rada-2 zak:first-child`: první v druhé řadě.

Na konci dvě skupiny dostanou protichůdné pokyny („`.bryle`: stoupni si“, „`.rada-1 .bryle`: sedni si“) a třída rozhodne, kdo vyhraje.

Čtvrtá hodina je nejplnější. Jestli se finále vejde, ověří až prototyp ve třídě.

## Odchylky od constitution

- **Žák píše hlavně selektory, ne deklarace.** Deklarace jsou zamčené. Editovatelné místo je selektor před `{`. Datový model pravidla proto nese i selektory psané v misích: `R(sel, decls, { od, do, verze: { 12: '.zive' }, start, cele })`. `verze` říká, ve které misi žák selektor píše a jak vypadá před opravou, `cele` misi, ve které píše celé nové pravidlo (mise 14).
- **Mise 11 a 12 otevřou selektory z dřívějších misí znovu.** Jde o opravu starého kódu, která je jádrem kaskády.
- **`!important` hra pozná v textu a neuzná** (kontrola výsledku by ho pustila).
- **Editor po tečce napovídá třídy z HTML**, ne hodnoty po dvojtečce.
- **Kontrola porovnává i spočítané vlastnosti**, stejně jako v Bublině, a sleduje i prvky, které se změnit nesmějí.
- **Sedí X z Y doplňuje „vedle N“**, protože trefit jiný prvek nebo víc prvků je tu stejná chyba jako netrefit.
- **Výřez HTML je vidět už v kroku Zkus.** Constitution říká, že kód žák uvidí až v Oprav, ale u selektorů je HTML zadání, ne kód k psaní. Odpovídá to výjimce „malý výřez kódu v kartě Zkus“.
- **Kapitoly Na míru a Kdo vyhraje mají jen 3 mise**, aby čtvrté hodině zbyl čas na finále.

## Technická realizace

Jeden soubor `selektory/index.html` bez knihoven, funguje přes `file://` i pod Live Serverem. Engine vychází z Bubliny, protože ta už porovnává spočítané vlastnosti a umí přepínač myši. Nové části:

- editovatelný selektor v pravidle,
- zaměřovač přes `querySelectorAll` ve stínovém DOM náhledu (neplatný selektor v `try/catch`),
- lupa, která spočítá vítěze z dat pravidel (síla selektoru a pořadí).

Postup se ukládá do `localStorage`. Testy v Playwrightu jsou ve složce `selektory/testy/`.

Rozcestník má kartu „Selektory · Trefa“ za FlexFixem.

## Rozhodnuto

- Název Trefa, téma Turnaj tříd, postavy Dominik, Vojta, Sára a Klára.
- `#id` jen jednou větou v misi 13.
- `>`, atributové selektory, `:not()` a `::before` a `::after` ve hře jsou, i když je web About me nepotřebuje: žáci je potkají dál.
- Čtyři hodiny a 14 misí.
- `!important` hra neuzná.
- Paleta Tělocvična: schválená na prototypu.

## Další kroky

- [x] schválit koncept a body k rozhodnutí
- [x] prototyp: engine, mise 1, 4 a 12 a ukázka palety (testy prototypu prošly ve všech třech šířkách)
- [x] učitel schválil paletu Tělocvična
- [x] prototyp: výřez HTML ve Zkus a nad selektorem v Oprav (připomínka učitele: bez HTML není jasné, co se vybírá)
- [x] učitel zahrál upravený prototyp („to už je lepší“)
- [x] celá hra a finále
- [x] testy, snímky a korektura (1920×1000, 1180×820, 390×844 a horní lišta na 360 px)
- [x] karta v rozcestníku
- [ ] zahrát celou hru a připomínkovat
- [ ] zahrát se třídou a upravit podle reakcí
