# Lyžák – koncept webové hry o responzivitě

11. 12. 2026 schváleno (mobil napřed, dva zlomy) · 14. 12. 2026 přepracováno na dotazy vnořené v pravidlech a hra dokončena

## Shrnutí

Lyžák je hra v prohlížeči na tři vyučovací hodiny. Třída 1.A jede za 12 dní na lyžařský kurz. Spolužačka Nela udělala web kurzu podle návodu **mobil napřed**: základní styl je pro mobil. Zkoušela ho jen v úzkém okně prohlížeče. Na skutečném mobilu je drobný jako známka a na tabletu a projektoru, kde ho třídní pan Horák ukáže rodičům, je to pořád jen dlouhý úzký sloupec. Žák za 11 misí nejdřív opraví základ pro mobil a pak přidá dva zlomy: tablet a počítač. Ve finále, ráno v den odjezdu, opraví starou verzi stylu po pruzích.

- **Pro koho:** 1. ročník SŠ, 15 let. Znají HTML (Útulek Pelech), základy CSS (Bublina), flex (FlexFix) a selektory a kaskádu (Trefa).
- **Místo v sérii:** po Trefě. Navazuje na `max-width` u `.container` (Bublina a FlexFix), na `width: 100%` u fotek (Bublina), na `flex: 1`, `flex-wrap` a `min-width` (FlexFix) a na pravidlo „při stejné síle vyhraje pravidlo níž“ (Trefa).
- **Délka:** 3 hodiny, v každé asi 25 minut hry a zbytek práce na webu About me.
- **Hlavní zásada (učitel 11. 12. 2026):** responzivita dělá žákům velké problémy. Všechno ve hře musí být přesné, názorné a co nejjednodušší. Žák musí vždy vidět, které pravidlo v dané šířce platí a které prohrálo.
- **Dotazy jsou vnořené v pravidle (rozhodnutí učitele):** `@media` se píše dovnitř pravidla, kterého se týká, na jeho konec. Žák tak vidí základ i změnu pro větší obrazovku pohromadě a nemusí v dotazu opakovat selektor.

  ```css
  header .container {
    display: flex;
    flex-direction: column;

    @media (min-width: 768px) {
      flex-direction: row;
    }
  }
  ```

- **Ve hře není:** dotazy `max-width` (jen věta na kartě mise 6), dotazy samostatně mimo pravidlo (jen věta na kartě mise 10, aby je žák poznal v cizím kódu), grid, `clamp()`, `calc()`, `vw` u písma, hamburger menu (potřebuje JavaScript), `@media` pro tisk ani `prefers-color-scheme`.
- **Co žák na konci umí:** přidá do stránky `meta viewport`, napíše základní styl, který funguje na mobilu (fotky a video nepřetékají, písmo v `rem`, odkazy pro prst), a přidá do pravidel dotazy `@media (min-width: …)` pro tablet a počítač. Zvolí zlom podle obsahu, ne podle zařízení, a ví, že dotazy v pravidle patří pod sebe od nejmenší šířky.

## Výukové cíle

Hra staví na jedné myšlence: **mobil napřed, větší obrazovky přidávají**. Základní styl platí všude a je pro mobil. Každý dotaz `min-width` platí od své šířky výš a přidá jen to, co se na větší obrazovce mění. Na počítači proto platí základ, dotaz pro tablet i dotaz pro počítač najednou.

Po hře žák:

1. ví, že bez `<meta name="viewport" …>` mobil stránku vykreslí jako na počítači a zmenší ji, a přidá tuhle značku do `head`,
2. zařídí, aby obrázek nebyl širší než jeho rodič (`max-width: 100%`), a zachová mu poměr stran (`height: auto`),
3. rozliší `width` (přesně) a `max-width` (nejvýš) a ví, že pevná šířka v px na mobilu přeteče,
4. dá odkazům na mobilu plochu aspoň 44 px na výšku, aby se do nich dalo trefit prstem,
5. napíše velikost písma v `rem` a ví, že pak respektuje písmo nastavené v prohlížeči,
6. napíše do pravidla dotaz `@media (min-width: 768px) { … }` a ví, že deklarace v něm platí od 768 px výš,
7. dá do dotazu jen deklarace, které se na větší obrazovce mění,
8. použije šířku v `%` a ví, že se počítá z rodiče, ne z okna,
9. zvolí zlom podle toho, kde se obsah vejde, a ověří ho posouváním šířky okna,
10. ví, že na počítači platí oba dotazy, a proto je v pravidle píše pod sebe od nejmenší šířky (navazuje na Trefu),
11. udrží videu poměr stran přes `aspect-ratio`,
12. otestuje vlastní web v F12 v režimu zařízení (Ctrl+Shift+M).

## Typické chybné představy

| Představa žáka | Co hra odpoví |
| --- | --- |
| Mobil web zmenší sám, žádnou značku nepotřebuju | Náhled bez `meta viewport` v misi 1: stránka je drobná jako na počítači. |
| Mobil napřed znamená web jen pro mobil | „Základ platí všude. Dotazy pro větší obrazovky jen přidávají.“ |
| `@media (min-width: 768px)` platí do 768 px | Tipni si v misi 6 a štítek u dotazu „teď neplatí (390 px)“. |
| Dotaz pro tablet na počítači neplatí | Pravítko v náhledu a štítek „platí teď (1280 px)“ u obou dotazů v `.karta`. |
| Deklarace pro tablet stačí napsat do pravidla bez dotazu | „Bez dotazu platí deklarace všude, i na mobilu. Obal ji do `@media (min-width: 768px) { … }`.“ |
| Podmínka se píše bez závorek (`@media min-width: 768px`) | „Podmínka patří do kulatých závorek: `@media (min-width: 768px)`.“ |
| Číslo stačí bez jednotky (`min-width: 768`) | „Chybí jednotka: `768px`.“ |
| V dotazu se musí znovu napsat selektor (`@media (…) { h1 { … } }`) | „Selektor už tu je: `h1`. Uvnitř dotazu stačí deklarace.“ |
| Do dotazu se kopíruje celé pravidlo se všemi vlastnostmi | Zkus v misi 7 a past: „Do dotazu patří jen to, co se mění: `font-size`.“ |
| `40%` je 40 % okna | Tipni si v misi 8: „40 % se počítá z rodiče: z 736 px je to 294 px.“ |
| Zlom se volí podle zařízení (`1366px`, protože takový mám notebook) | Táhlo šířky v misi 9: „Zlom patří tam, kde se obsah vejde. Zařízení jsou stovky.“ |
| Na pořadí dotazů nezáleží | Mise 10: dotaz od 1024 px nad dotazem od 768 px na počítači prohraje, ve výřezu je přeškrtnutý. |
| `width: 100%` obrázku stačí | „Fotka je zmáčklá: výška zůstala 800 px z HTML. Přidej `height: auto;`.“ |
| `width: 900px` znamená nejvýš 900 px | „`width` je přesně 900 px i na mobilu. Nejvýš 900 px je `max-width`.“ |
| Písmo v px vidí každý stejně | Přepínač „Větší písmo v prohlížeči“ v misi 5: text v px se nezvětší. |
| Odkaz, do kterého se trefím myší, stačí i na mobilu | Kolečka „prstu“ v náhledu v misi 4 jsou větší než odkazy. |
| `height: auto` zachová poměr i videu | „Video svůj poměr stran nezná. Řekni mu ho: `aspect-ratio: 16 / 9`.“ |

## Příběh a svět

Třída 1.A jede od 11. do 16. ledna na lyžařský kurz do Krkonoš. Nela udělala web kurzu: program, co sbalit, chata, video z loňska a kontakt. Za týden je třídní schůzka a pan Horák ho tam chce pustit na projektoru. Rodiče ho budou číst na mobilech a tabletech.

- **Nela** – spolužačka, web je její první větší projekt. Dělala ho podle návodu „mobil napřed“, zkoušela ho jen v úzkém okně prohlížeče.
- **Marek** – spolužák, fotí a natáčí. Na web nahrává fotky a video.
- **pan Horák** – třídní, učí zeměpis. Ukáže web rodičům na projektoru. Píše spisovně a krátce, občas něco „vylepší“ nebo „uklidí“ a tím rozbije.
- **Adam** – ze třetího ročníku, na kurzu bude instruktor snowboardu. Dělá weby. Vysvětluje a dává nápovědy.

- Příběh se vypráví ve skupinovém chatu „Lyžák 1.A“.
- **Kapitoly podle obrazovek:** mobil (Nela a Marek v autobuse), tablet (rodiče doma na gauči), počítač (projektor na třídní schůzce).
- **Odměny:** za každou kapitolu nášivka na bundu, po finále zlatá.
- **Tón:** normální čeština, žádný slang ani emoji. Pan Horák není terč vtipů.

## Web na začátku

Jedna stránka `index.html`. HTML žák nepíše, kromě značky `meta` v misi 1.

```html
<head>
  <meta charset="UTF-8">
  <title>Lyžák 1.A</title>
  <link rel="stylesheet" href="…písma…">
  <link rel="stylesheet" href="styl.css">
</head>
<body>
  <header>
    <div class="container">
      <a class="logo" href="index.html">Lyžák 1.A</a>
      <nav>
        <a href="#program">Program</a>
        <a href="#sbalit">Co sbalit</a>
        <a href="#chata">Chata</a>
        <a href="#video">Video</a>
      </nav>
    </div>
  </header>
  <main>
    <section class="uvod">
      <div class="container">
        <h1>Lyžařský kurz 2027</h1>
        <p>Krkonoše, 11.–16. ledna</p>
        <a class="tlacitko" href="prihlaska.pdf">Přihláška</a>
      </div>
    </section>
    <section class="program" id="program">
      <div class="container">
        <h2>Program</h2>
        <ul class="dny">
          <li><b>Pondělí</b> odjezd od školy v 7:00</li>
          <!-- další dny -->
        </ul>
      </div>
    </section>
    <section class="sbalit" id="sbalit">
      <div class="container">
        <h2>Co sbalit</h2>
        <div class="karty">
          <article class="karta"><h3>Na svah</h3><ul>…</ul></article>
          <article class="karta"><h3>Na chatu</h3><ul>…</ul></article>
          <article class="karta"><h3>Do autobusu</h3><ul>…</ul></article>
          <article class="karta"><h3>Doklady</h3><ul>…</ul></article>
        </div>
      </div>
    </section>
    <section class="chata" id="chata">
      <div class="container">
        <h2>Chata</h2>
        <img src="chata.jpg" alt="Chata Lesní bouda v zimě" width="1200" height="800">
        <p>Pokoje pro čtyři, jídelna a sušárna na boty.</p>
      </div>
    </section>
    <section class="video" id="video">
      <div class="container">
        <h2>Video z loňska</h2>
        <iframe src="https://www.youtube-nocookie.com/embed/…" title="Lyžák 2026" width="560" height="315"></iframe>
      </div>
    </section>
  </main>
  <footer>
    <div class="container">
      <p>Pedagogický dozor: pan Horák</p>
      <a href="mailto:horak@skola.cz">Napsat třídnímu</a>
    </div>
  </footer>
</body>
```

- `styl.css` je od začátku celý pro mobil: reset, proměnné v `:root`, písmo, `.container` (`max-width: 1040px`, `margin: 0 auto`, padding po stranách 16 px), hlavička jako sloupec (logo nad menu), karty pod sebou, tmavá patička. To všechno žák zná a je to zamčené.
- Chyby, které v úzkém okně prohlížeče nejsou vidět: chybí `meta viewport`, písmo je v px, odkazy v menu jsou malé. Pan Horák v misi 3 „vylepší“ program pevnou šířkou a Marek v misích 2 a 11 nahraje fotku a video s pevnými rozměry z HTML.
- **Kód obsahuje jen pravidla platná v dané misi.** Pravidlo `img` přibude v misi 2, `iframe` v misi 11, první dotaz až v misi 6.
- Video a fotka jsou v náhledu zástupné obrázky stejných rozměrů. Hra funguje bez internetu, proto video z YouTube nenačítá.

## Kroky mise

**Tipni si → Zkus → Oprav**, potom karta do taháku, stejně jako v ostatních hrách.

1. **Tipni si:** anketa se třemi obrázky výsledku, hlasují i postavy. Obrázek ukazuje telefon, tablet nebo okno počítače podle šířky, o kterou v otázce jde. V misi 7 je v každé volbě telefon i tablet vedle sebe.
2. **Zkus:** čipy mění text v místě na psaní a náhled se mění hned. Pod čipy je **výřez ze `styl.css`** s pravidly, o která v misi jde. Vybraný čip je ve výřezu vidět a přeškrtnutí funguje i tady. V misi 9 je místo čipů táhlo šířky okna. V misi 1 je výřez z `head`.
3. **Oprav:** žák píše do zvýrazněného místa. Postupně přibývá, co píše:
   - mise 1: značku `meta` do `head` (jediná mise v HTML),
   - mise 2–5 a 11: deklarace v základním stylu,
   - mise 6: deklaraci do připraveného dotazu v pravidle,
   - mise 7 a 8: celý dotaz na konec pravidla,
   - mise 9: číslo v podmínce dotazu,
   - mise 10: přesun dotazu pod jiný dotaz ve stejném pravidle.

V kapitole Mobil napřed (mise 2–5) editor po dvojtečce nabízí hodnoty. Nabízí i takové, které nesedí, aby řešení neprozradil.

Karta v taháku obsahuje: vlastnost nebo dotaz, komu patří, český překlad, ukázku, „Kde to potkáš“ a „Na svém webu“.

### Ukázka: mise 10

- **Zpráva (pan Horák):** „Seřadil jsem dotazy v kartách od počítače, ten je nejdůležitější. Od té doby jsou karty na projektoru zase po dvou.“
- **Stav:** v pravidle `.karta` je dotaz od 1024 px nad dotazem od 768 px.
- **Tipni si:** „Na počítači platí oba dotazy v `.karta`. Co se stane, když dotaz od 1024 px dáš pod dotaz od 768 px?“
  - A) karty budou pořád po dvou,
  - B) karty budou pod sebou, dotazy se vyruší,
  - C) karty budou čtyři vedle sebe.

  Správně C. Hlasy: Nela A, Marek C, pan Horák A.
- **Vysvětlení (Adam):** „Céčko. Na počítači platí oba dotazy a vyhraje ten níž, proto se píšou od nejmenší šířky.“
- **Zkus:** čipy „nahoře“, „nahoře i dole“ a „dole“. Výřez ukazuje celé pravidlo `.karta`. Na počítači je přeškrtnutý řádek, který prohrává: s dotazem nahoře `min-width: 20%;`, s dotazem dole `min-width: 40%;`.
- **Oprav:** dvě místa na psaní, nad dotazem od 768 px (je v něm dotaz od 1024 px) a pod ním (prázdné). Adam: „Horní dotaz vyjmi a vlož do místa pod dotazem od 768 px.“ Mise projde, až je horní místo prázdné.
- **Pasti:** dotaz jen nahoře („pořád nad dotazem od 768 px“), dotaz nahoře i dole („Horní smaž, jinak tam zůstane kód, který nic nedělá.“), `!important`.
- **Karta:** „Dotazy od nejmenšího.“ Kde to potkáš: každý styl psaný mobil napřed; v cizím kódu bývá dotaz i samostatně: `@media (min-width: 768px) { .karta { … } }`. Na svém webu: „Seřaď dotazy ve svých pravidlech od nejmenší šířky.“

## Mise

Kapitoly: **Mobil napřed** (1–5), **Tablet** (6–8), **Počítač** (9–11) a finále.

Náhled má od mise 1 přepínač šířky **Mobil 390 / Tablet 768 / Počítač 1280**. Mise 1 se kontroluje jen na mobilu. Kontrola porovnává výsledek ve všech šířkách, které mise uvádí. Mise se otevře v šířce, o kterou v ní jde: mise 1–5 a 11 na mobilu, 6–8 na tabletu, 9 a 10 na počítači.

### Hodina 1: Mobil napřed

| # | Den a zpráva v chatu | Co se učí | Kde to potkáš | Hotovo, když |
| --- | --- | --- | --- | --- |
| 1 | 11 · Nela: „V úzkém okně prohlížeče web vypadal dobře. Na mobilu je jako poštovní známka.“ | `<meta name="viewport" content="width=device-width, initial-scale=1">` v `head` | každý web pro mobil | mobil vykreslí stránku v šířce 390 px, písmo má normální velikost |
| 2 | 10 · Marek: „Nahrál jsem fotku chaty. Na mobilu utíká za okraj a web jde posouvat do strany.“ | `img { max-width: 100%; height: auto; }` | fotky v článcích, e-shopy | fotka je na mobilu široká jako obsah a má správný poměr stran |
| 3 | 9 · Nela: „Pan Horák zúžil program, aby se mu na monitoru líp četl. Na mobilu je teď useknutý.“ | `.dny`: `width: 900px` přepsat na `max-width: 900px` | texty článků, ceníky, formuláře | na mobilu se program vejde do okna, na počítači má nejvýš 900 px |
| 4 | 8 · Nela: „V autobuse se pořád trefuju do vedlejšího odkazu v menu.“ | plocha pro prst: `nav a { padding: 12px 16px; }`, aspoň 44 px na výšku | menu a tlačítka na mobilu | každý odkaz v menu má aspoň 44 px na výšku |
| 5 | 7 · pan Horák: „Mám v prohlížeči nastavené větší písmo, protože špatně vidím na blízko. Na našem webu se nic nezvětší.“ | `body { font-size: 1rem; }` a `h1 { font-size: 2.25rem; }` místo px; `rem` = písmo prohlížeče | weby, které čtou i starší lidé | se zapnutým „Větší písmo v prohlížeči“ je text větší, bez něj stejný jako dřív |

### Hodina 2: Tablet

| # | Den a zpráva v chatu | Co se učí | Kde to potkáš | Hotovo, když |
| --- | --- | --- | --- | --- |
| 6 | 6 · pan Horák: „Zkoušel jsem web na tabletu. Menu je pod logem a vedle zeje prázdno.“ | první dotaz: v pravidle `header .container` je prázdný `@media (min-width: 768px) { }`, žák do něj napíše `flex-direction: row;` | hlavička skoro každého webu | od 768 px je logo vlevo a menu vpravo, na mobilu zůstalo logo nad menu |
| 7 | 5 · Nela: „Na tabletu je nadpis malinký, na mobilu je akorát.“ | celý dotaz na konec pravidla `h1`: `@media (min-width: 768px) { font-size: 3.5rem; }`; do dotazu jen to, co se mění | nadpisy skoro na každém webu | od 768 px má `h1` 3,5 rem, na mobilu pořád 2,25 rem; v dotazu není písmo ani řádkování |
| 8 | 4 · Marek (po úvodu „Dal jsem kartám Co sbalit na tabletu řadu se zalamováním.“): „Teď jsou karty na tabletu různě široké a namačkané. Šly by po dvou?“ | dotaz v `.karty` (řada a zalamování) připravil Marek; žák napíše na konec `.karta` dotaz `flex: 1; min-width: 40%;`; `%` je z rodiče | karty produktů, ceníky, služby | na tabletu jsou karty po dvou a stejně široké, na mobilu pod sebou |

### Hodina 3: Počítač a finále

| # | Den a zpráva v chatu | Co se učí | Kde to potkáš | Hotovo, když |
| --- | --- | --- | --- | --- |
| 9 | 3 · pan Horák: „Na projektoru se čtyři karty vejdou vedle sebe. Adam připravil dotaz, jen neví, od jaké šířky.“ | druhý zlom podle obsahu: táhlem šířky najít, kde mají karty aspoň 220 px, a doplnit číslo do `@media (min-width: …px)` v `.karta` (uvnitř je `min-width: 20%;`) | každý web, který se přeskládá | na počítači 1280 px jsou čtyři karty vedle sebe, na tabletu 768 px po dvou a na šířce zlomu není žádná karta užší než 220 px |
| 10 | 2 · pan Horák: „Seřadil jsem dotazy v kartách od počítače, ten je nejdůležitější. Od té doby jsou karty na projektoru zase po dvou.“ | na počítači platí oba dotazy, vyhraje ten níž, proto od nejmenší šířky (navazuje na Trefu) | každý styl psaný mobil napřed | dotaz od 1024 px je pod dotazem od 768 px, nahoře nezůstal a karty jsou na počítači čtyři vedle sebe |
| 11 | 1 · Marek: „Přidal jsem video z loňska. Na mobilu přetéká, a když mu dám šířku 100 %, je skoro čtvercové.“ | `iframe { width: 100%; height: auto; aspect-ratio: 16 / 9; }` v základním stylu | videa z YouTube, mapy | video má šířku obsahu a poměr 16 : 9 ve všech třech šířkách |

Každá mise začíná ve stavu, ve kterém skončila předchozí. Co přibude v příběhu, oznámí postava:

- **Mise 1:** Nela pošle web a náhled se otevře v mobilní šířce. Anketa se ptá, co udělá značka `meta viewport` (dřív se ptala, jestli mobil stránku zmenší, a náhled odpověď prozrazoval).
- **Mise 2:** Marek nahraje fotku. Krok Zkus ukáže i čip jen s `max-width: 100%`: fotka se vejde, ale je zmáčklá, protože výška zůstala z HTML. Proto `height: auto`.
- **Mise 3:** Pan Horák přidá do `.dny` `width: 900px;` a napíše to v úvodu do chatu. Žák deklaraci přepíše.
- **Mise 4:** V náhledu se objeví kolečka velká jako špička prstu (44 px), u odkazu s dost velkou plochou zezelenají. Kontrola měří výšku odkazů, takže projde každý padding, se kterým mají aspoň 44 px.
- **Mise 5:** Pod náhledem se objeví přepínač **Větší písmo v prohlížeči**. Žák přepíše `16px` a `36px` na `rem`. Na začátku mise 6 Nela napíše, že na `rem` přepsala i nadpisy `h2` a `h3`.
- **Mise 6:** Pan Horák přidá do pravidla hlavičky prázdný dotaz („Adam říká, že se tomu říká média dotaz.“) a Adam jednou větou řekne, co dotaz dělá. Tipni si se ptá, jestli dotaz změní i mobil. Žák píše jen `flex-direction: row;`, protože `display: flex` už hlavička má v základu. Ve výřezu i v editoru je na tabletu `flex-direction: column;` přeškrtnutý („přepsáno níž (768 px)“), na mobilu platí. Adam před psaním: „Hlavička je flex už v základu. Dotaz jen změní směr ze sloupce na řadu.“ Karta zmíní, že weby psané od počítače používají `max-width`.
- **Mise 7:** Žák píše celý dotaz. Ve Zkus je čip „dotaz s celým pravidlem“: funguje, ale do dotazu patří jen to, co se mění. Proto mise neprojde, když je v dotazu i `font-family` nebo `line-height`. Na tabletu je `font-size: 2.25rem;` přeškrtnutý.
- **Mise 8:** Marek přidá do `.karty` dotaz s řadou a zalamováním. Karty jsou pak na tabletu v řadě, nestejně široké a namačkané. Ve Zkus je čip `min-width: 60%`: karty zůstanou pod sebou, protože se dvě nevejdou vedle sebe. Na tabletu je `flex-direction: column;` v `.karty` přeškrtnutý.
- **Mise 9:** Adam připraví v `.karta` druhý dotaz s prázdným číslem. Táhlo šířky (400–1400 px) mění šířku okna v náhledu i číslo v dotazu, takže dotaz platí v každé šířce. Nejužší karta má štítek s px, pod 220 px je červený. Kontrola projde každé číslo od 769 do 1280, při kterém mají karty na šířce zlomu aspoň 220 px.
- **Mise 10:** viz ukázka výše.
- **Mise 11:** Marek přidá video. Krok Zkus ukáže i `height: auto` bez `aspect-ratio`: video spadne na výchozích 150 px.

## Finále: den odjezdu

Den 0 · pan Horák: „Včera večer jsem doma nahrál starou verzi stylu z doby, kdy ho Nela zkoušela jen v úzkém okně.“ Nela: „Autobus jede v sedm a rodiče to čtou na mobilech. Zvládneš to?“

Žák dostane `styl.css` v podobě před opravami: px místo `rem`, `width: 900px`, prázdná pravidla `img` a `iframe`, bez paddingu v menu a bez dotazů. `meta viewport` už v HTML je. Doplňuje po pruzích. Pruh se kontroluje průběžně ve všech třech šířkách a po splnění se zamkne. Místa dalších pruhů mají štítek „pruh N“ a psát do nich nejde. Obrysy cíle se ukážou po prvním tlačítku **Zkontrolovat pruh**, které neprojde (v těžší verzi vůbec).

| Pruh | Co žák píše | Mise |
| --- | --- | --- |
| 1 Fotka, video a program | `img`, `iframe`, `.dny` | 2, 3, 11 |
| 2 Písmo a menu | `body` a `h1` v `rem`, padding v `nav a` | 4, 5 |
| 3 Tablet: hlavička a nadpis | dotaz od 768 px v `header .container` a v `h1` | 6, 7 |
| 4 Tablet: karty | dotaz od 768 px v `.karty` a v `.karta` | 8 |
| 5 Počítač: karty | dotaz od 1024 px v `.karta` pod dotazem od 768 px | 9, 10 |

Po finále hra ukáže okno se jménem, hvězdami (celkem nejvýš 36), celým `styl.css` ke zkopírování a výzvou ke snímku obrazovky. Dostane se za něj zlatá nášivka.

## Zpětná vazba a kontrola

- **Kontroluje se výsledek ve více šířkách:** hra vykreslí stránku žáka a cílovou stránku v každé šířce, kterou mise uvádí, a porovná polohu a rozměry sledovaných prvků a spočítané vlastnosti (velikost písma, odsazení, směr flexu). Sledují se i prvky, které se změnit **nesmějí**, protože typická chyba je změnit i mobil.
- **Mise 1 (HTML):** v `head` je `meta` s `name="viewport"` a v `content` je `width=device-width`; `initial-scale` je 1, nebo chybí. Náhled ji použije stejně jako mobil.
- **Mise 4:** měří výšku odkazů v menu (aspoň 44 px), ne přesný padding. Ve finále se od pruhu 2 proto u ostatních prvků neporovnává svislá poloha, kterou padding menu posune.
- **Mise 5:** porovnává se s větším písmem i bez něj.
- **Mise 9 a pruh 5 finále:** zlom projde, když sedí 390, 768 a 1280 px a na šířce zlomu je nejužší karta aspoň 220 px.
- **`!important`** neprojde, hra ho pozná v textu a odpoví pastí.
- **Sedí X z Y** a u každé šířky zvlášť značka ✓ nebo ✗ (třeba „Mobil ✓ · Tablet ✗“), aby bylo jasné, kde se to rozbilo.
- **Obecné pasti u dotazu:** chybí `@media`, podmínka bez závorek, `max-width` místo `min-width`, číslo bez `px`, chybí `{` nebo `}`, selektor uvnitř dotazu, jiné číslo zlomu, než mise chce.
- **Nápovědy ve třech stupních:** postrčení, název vlastnosti nebo dotazu, hotové řešení i s pravidlem, do kterého patří.
- **Hvězdy:** mise bez nápovědy 3, s jednou 2, s více 1. Ve finále: bez nápovědy 3, do tří nápověd 2, jinak 1.

## Rozložení obrazovky

```text
Mapa misí: 01–11, F
Lišta mise: Mise 08 Karty po dvou · ① Tipni si — ② Zkus — ③ Oprav · věta „co teď“
+------------------+----------------------+----------------------------------+
| Chat „Lyžák 1.A“ | Pracovní panel       | Náhled v rámečku telefonu,       |
| zprávy, zadání,  | Tipni si: anketa     | tabletu nebo prohlížeče          |
| nápovědy,        | Zkus: čipy a výřez,  | pravítko šířky se zlomy,         |
| reakce           | v misi 9 táhlo       | Mobil / Tablet / Počítač,        |
|                  | Oprav: styl.css a    | „Sedí X z Y“ a ✓/✗ podle šířky   |
|                  | index.html           |                                  |
+------------------+----------------------+----------------------------------+
```

- **Pracovní panel** ukazuje jen to, na čem se právě pracuje. Kód žák uvidí až v kroku Oprav. Na tabletu a mobilu se přepínač jmenuje Chat / Anketa, Chat / Zkus a Chat / Kód podle kroku.
- **Rámeček náhledu** se mění podle šířky: telefon, tablet, nebo okno prohlížeče. Počítačová a tabletová šířka se do sloupce zmenší, mobilní je ve skutečné velikosti.
- **Vizualizace tématu (jako osy ve FlexFixu):**
  - **pravítko** nad náhledem ukazuje šířku okna v px a značky zlomů ze stylu, úsek od každého zlomu doprava je podbarvený, takže je vidět, že na počítači platí oba dotazy,
  - **štítek u dotazu v editoru:** „platí teď (768 px)“ (akcentní barva), nebo „teď neplatí (390 px)“ (šedý), podle šířky náhledu,
  - **přepsané řádky:** řádek, který v aktuální šířce přepíše stejná vlastnost níž ve stejném pravidle (v dotazu, který platí), je přeškrtnutý a má štítek „přepsáno níž (768 px)“. Když ho přepisuje jen jiná šířka, má štítek „platí teď (390 px)“. Mění se hned s přepínačem šířky i při psaní,
  - **výřez stylu v kroku Zkus** (všechny mise v CSS): celá pravidla, o která v misi jde, i s dotazy uvnitř,
  - **přetečení:** co trčí z okna, má šrafovaný červený pruh u pravého okraje a štítek „přetéká o … px“,
  - **prst** (mise 4 a pruh 2 finále): kolečka 44 px na odkazech v menu,
  - **šířka karty** (mise 9 a pruh 5 finále): štítek s px dole v nejužší kartě.
- **Přepínač šířky** je vidět celou hru, protože je to téma hry.
- Tablet, mobil, mapa misí, taháček, Začít znovu a ukládání postupu fungují podle constitution.

### Paleta „Sjezdovka“ (schválená 14. 12. 2026)

| Barva | Kde | Kontrast |
| --- | --- | --- |
| ledová modrofialová `#8C9EFF` | hlavní tlačítko, aktuální krok, zvýraznění v editoru, pravítko, úvod webu | se smrkovou 5,1 : 1, s černou 7,3 : 1 |
| smrková `#163832` | text, hlavička a patička webu | – |
| sluneční `#FFD23F` | tlačítko Přihláška a zvýraznění na webu | se smrkovou 8,8 : 1 |
| sněhová `#F6F8FC` | pozadí webu | se smrkovou 11,9 : 1 |

- Liší se od ostatních her: FlexFix má sytou růžovou, Pelech oranžovou, Bublina světle fialovou, Trefa azurovou.
- Paletu učitel schválil 14. 12. 2026 a je zapsaná v constitution.

**Písma:** nadpisy v jednom výrazném písmu (Archivo Black, připomíná nápisy na lyžích), ovládání hry v IBM Plex Sans a kód v IBM Plex Mono. Web kurzu v náhledu má text v Archivo a nadpisy v Archivo Black. Písma načítá `<link>` v `head`, žák ho vidí v záložce `index.html`.

## Plán hodin a přenos na web About me

Web About me mají žáci psaný od počítače. Přenos proto začíná základem pro mobil a ve druhé hodině žák přesune rozložení vedle sebe do dotazů `min-width` uvnitř pravidel.

| Hodina | Ve hře | Pak na vlastním webu |
| --- | --- | --- |
| 1. | 7 min nástup naživo, kapitola Mobil napřed | přidat `meta viewport`, `img { max-width: 100%; height: auto; }`, písmo v `rem`, větší odkazy v menu; otevřít web v F12 v režimu zařízení |
| 2. | 3 min rozcvička, kapitola Tablet | najít pravidla, která staví věci vedle sebe (`flex-direction: row`, řada karet), dát základ pod sebe a řadu napsat do dotazu `@media (min-width: 768px)` na konci téhož pravidla |
| 3. | 3 min rozcvička, kapitola Počítač a finále | najít druhý zlom táhlem v F12, seřadit dotazy v pravidlech od nejmenšího, video nebo mapa s `aspect-ratio` |

**Nástup naživo „Lidský zlom“:** čtyři žáci jsou karty a stojí ve sloupci za sebou. Dva další drží švihadlo jako okraje okna a pomalu ho roztahují. Třída řekne „teď!“ ve chvíli, kdy se vedle sebe vejdou dvě karty, a karty se postaví po dvou. Při dalším „teď!“ se postaví všechny čtyři vedle sebe. To jsou dva zlomy. Pak se to zopakuje s přáním „zlom bude na 1366, protože mám takový notebook“ a třída vidí, že karty mohly stát vedle sebe už dávno.

## Odchylky od constitution

- **Náhled je `iframe` se `srcdoc`, ne Shadow DOM.** Média dotaz se řídí šířkou okna a ve stínovém DOM by reagoval na šířku celé hry. Hra proto vykresluje stránku do skrytých `iframe` s přesnou šířkou (390, 768, 1280, bez `meta viewport` 980) a porovnává v nich. Funguje i přes `file://`.
- **Mise 1 je v HTML** a mise 10 přesouvá dotaz. Obojí patří k tématu.
- **Mise 4 a 9 nekontrolují jen shodu s cílem**, ale i podmínku: výšku odkazů aspoň 44 px a karty aspoň 220 px. Správných řešení je víc a hra je má uznat.
- **Přepínač šířky náhledu je vidět od mise 1**, protože bez něj téma nedává smysl.
- **Kontrola porovnává víc šířek najednou**, nejen mobilní a počítačovou podle přepínače.
- **Kapitoly Tablet a Počítač mají jen 3 mise**, aby třetí hodině zbyl čas na finále.
- **Vnořené dotazy** (CSS nesting) potřebují prohlížeč z let 2023 a novější (Chrome a Edge 120, Firefox 117, Safari 17.2). Ve školních počítačích to nevadí, starší tablet doma ale styl s vnořeným dotazem nepochopí.

## Technická realizace

Jeden soubor `responzivita/index.html` bez knihoven, funguje přes `file://` i pod Live Serverem. Engine vychází z Trefy a Bubliny (mise jako data, kroky, chat, taháček, finále po pruzích). Nové části:

- styl je pole pravidel; v pravidle jsou deklarace a dotazy a u každé položky je, ve které misi a ve kterém pruhu finále ji píše žák, nebo ji změní postava,
- náhled a kontrola v `iframe` se `srcdoc` v několika šířkách; mobil a tablet jsou v rámečku zařízení, počítač v okně prohlížeče, a co se nevejde do sloupce, se zmenší přes `transform: scale`; pro táhlo a kontrolu zlomu je jeden `iframe`, který mění šířku,
- přeškrtnutí přepsaných řádků čte styl stejně jako prohlížeč (CSSOM: pravidlo, vnořené dotazy a deklarace v nich),
- bez `meta viewport` se mobilní náhled vykreslí v šířce 980 px a zmenší na 390 px, jako to dělá skutečný mobil,
- pravítko šířky se zlomy přečtenými z dotazů ve stylu žáka,
- zjištění přetečení: obsah je širší než okno,
- přepínač „Větší písmo v prohlížeči“ nastaví stránce v náhledu výchozí písmo 24 px místo 16 px,
- video a fotka jsou zástupné prvky stejných rozměrů, hra nic nestahuje.

Postup se ukládá do `localStorage` (klíč `lyzak-v1`). Testy v Playwrightu jsou ve složce `responzivita/testy/`.

## Rozhodnuto

- **Mobil napřed:** základní styl je pro mobil, dotazy `min-width` přidávají tablet a počítač. `max-width` jen jako věta na kartě mise 6.
- **Dotazy vnořené v pravidle**, na jeho konci. Samostatný dotaz mimo pravidlo jen jako věta na kartě mise 10.
- **Téma Lyžák**, postavy Nela, Marek, pan Horák a Adam.
- **`rem` a `aspect-ratio`** ve hře jsou, každé jako samostatná mise (5 a 11).
- **Plocha pro prst** je samostatná mise (4).
- **Dva zlomy:** tablet 768 px (kapitola 2) a počítač (kapitola 3, číslo volí žák podle obsahu).

## Další kroky

- [x] body k rozhodnutí (učitel 11. 12. 2026)
- [x] schválit přepracovaný koncept (11. 12. 2026)
- [x] prototyp: engine s náhledem v `iframe` ve třech šířkách, mise 1, 6 a 10 a ukázka palety
- [x] mise 6: přeškrtnutí přepsaných řádků a výřez ve Zkus (připomínka učitele 11. 12. 2026)
- [x] vnořené dotazy: koncept a hra přepracované (14. 12. 2026)
- [x] ankety v misích 1 a 10 přepsané, aby náhled a zpráva postavy neprozrazovaly odpověď (14. 12. 2026, čeká na názor učitele)
- [x] celá hra a finále (14. 12. 2026)
- [x] testy, snímky a korektura (1920×1000, 1180×820, 390×844 a horní lišta na 360 px)
- [x] karta v rozcestníku a zápis hry do constitution
- [ ] učitel si zahraje celou hru
- [x] učitel schválil paletu, je zapsaná v constitution (14. 12. 2026)
