# FlexFix – koncept webové hry o flexboxu

27. 11. 2026 · František

## Shrnutí

FlexFix je hra v prohlížeči na pět vyučovacích hodin. Žák se v ní stane novým členem týmu, který chystá studentský festival ŠUM, a za 15 misí opraví a dostaví web festivalu, než se za 14 dní otevřou brány. V závěrečné misi pak sám postaví celý layout stránky z pruhů, `.container` a flexu. Každá mise přidá nejvýš jednu novou věc a žák ji nejdřív zkouší klikáním, až potom píše kód.

- **Pro koho:** 1. ročník SŠ, 15 let. Žáci umí pracovat s textem, barvami, spacingem a pozadím. Flex je pro ně jeden z nejtěžších konceptů, proto hra jde pomalu a hodně ukazuje.
- **Délka:** úvod naživo, 4 kapitoly a finále, každá část na jednu hodinu. Ve hře žák stráví asi 25 minut, zbytek hodiny pracuje na vlastním webu.
- **Co žák na konci umí:** obalí obsah do `.container`, rozvrhne hlavičku s logem a menu, vycentruje obsah, poskládá řadu karet, která se na mobilu zalomí, postaví layout uvnitř karty nebo článku a patičku ve sloupcích. Ví, že flex srovná jen přímé děti, a které pravidlo patří rodiči a které dítěti.

## Výukové cíle a didaktické principy

Hra staví na jedné myšlence: rodič staví své přímé děti do řady. Kdo pochopí, komu vlastnost patří a jestli působí podél řady, nebo napříč, zvládne zbytek sám.

Po hře žák:

1. obalí obsah každého pruhu stránky do `.container` a ví, k čemu je,
2. najde v HTML rodiče a jeho přímé děti a ví, že `display: flex` patří rodiči,
3. ukáže směr řady a směr napříč a ví, že `flex-direction: column` řadu otočí,
4. použije `gap`, `justify-content`, `align-items`, `flex-direction`, `flex-wrap`, `flex: 1` a `margin: auto`,
5. ví, že dítě může být zároveň rodičem, a postaví layout uvnitř layoutu: kartu produktu, článek s fotkou vedle textu a patičku ve sloupcích,
6. pozná na hotovém webu, kde je použitý flex, a napíše ho do svého `styl.css`.

Principy, které hra dodržuje:

- **Jedna nová věc na misi.** Kapitola zabere jednu hodinu a další hodina začíná tříminutovou rozcvičkou z minulé kapitoly.
- **Tipni, zkus, oprav.** Žák nejdřív odhadne výsledek z obrázků, pak klikáním zkouší hodnoty a teprve potom píše řádek CSS. Ten funguje stejně i v jeho webu.
- **Od první mise skutečný soubor.** Žák vidí celý `styl.css` a `index.html` reálné stránky a své pravidlo píše na skutečné místo v souboru. Soubor roste mise po misi, takže mezi jednoduchou ukázkou a hotovým webem není skok, ve kterém by žáci plavali.
- **Jednoduché a správné HTML.** Navigace je vždy `<nav>` s odkazy `<a href="…">`, bez `ul` a `li`. Stránka má `header`, `main`, `section` a `footer` jako jejich projekt, protože ukázky se žáci učí doslova.
- **Nejdřív tělo, pak obrazovka.** První hodina začíná nástupem naživo, kde žáci sami hrají děti v řadě.
- **Česky dřív než anglicky.** Každá vlastnost má český překlad, třeba `justify-content` = „rozmísti podél řady“ a `align-items` = „zarovnej napříč“.
- **Odborné názvy až nakonec.** Hra mluví o směru řady a o směru napříč. Pojmy hlavní a vedlejší osa patří na bonusovou kartu, která ve hře zatím není.
- **Okamžitá zpětná vazba, chyba nic nestojí.** Náhled se mění při každém úhozu. Hra nemá životy ani časový limit.
- **Rodič modře, dítě růžově.** Stejné barvy v editoru, v náhledu i v taháku, takže rozdíl je vidět dřív, než se o něm mluví.
- **Přenos do praxe.** Každá karta končí jedním konkrétním úkonem „Na svém webu“ a po každé kapitole žák pracuje na svém webu About me.

## Kde se patnáctiletý žák zasekne

Flex je pro začátečníka těžký hlavně kvůli abstraktním slovům a neviditelné stavbě HTML, méně kvůli samotnému CSS. Hra proto každé abstraktní slovo převede na obrázek, pohyb nebo český překlad.

| Kde se zasekne | Proč | Co s tím hra dělá |
| --- | --- | --- |
| Proč `display: flex` dostává rodič, a ne děti | vztah rodič a dítě v HTML nevidí, vidí jen bloky na obrazovce | nástup naživo, rodič modrý a děti růžové, HTML jde zobrazit jako stromek |
| Flex nefunguje, protože děti jsou až v `.container` | neví, že flex srovná jen přímé děti | samostatná mise 4; Kuba při té chybě ukáže, kde děti opravdu jsou |
| Neumí ukázku přenést do svého webu | v tutoriálech vidí jedno pravidlo bez zbytku souboru a ve skutečném `styl.css` se ztratí | celý soubor v editoru, pravidlo na skutečném místě, úkon „Na svém webu“ po každé misi |
| Neví, co znamená `header .container` | složený selektor se objeví bez vysvětlení | karta mise 4 ho přeloží: ten `.container`, který je uvnitř `header` |
| Neumí poskládat kartu nebo článek uvnitř řady | nikdo mu neřekl, že dítě může být zároveň rodičem, a v tutoriálech je vnoření hned ve třech patrech | kapitola 4 přidává vnoření po jednom patře; prvek, který je dítě i rodič, má v náhledu růžový obrys i modrý štítek |
| Plete si `justify-content` a `align-items` | anglické názvy mu nic neřeknou a obě „nějak zarovnávají“ | český překlad na každé kartě a šipky „podél řady“ a „napříč“ přímo v náhledu |
| Po `column` přestane rozumět, co dělá `justify-content` | hlavní a vedlejší osa jsou abstraktní pojmy | šipka směru řady se v náhledu viditelně otočí dolů; hra mluví jen o směru řady |
| `flex: 1 1 240px` je pro něj zaklínadlo | tři čísla bez zjevného významu | místo zkratky `flex: 1` a `min-width: 240px`, obě už zná |
| Brždí ho psaní kódu víc než pochopení | překlepy, chybějící dvojtečky a středníky | krok Zkus jen klikáním a nabídka hodnot po dvojtečce |
| Dlouhé texty přeskočí | chce hrát, ne číst | zadání má nejvýš dvě věty, podstatné je v obrázku |
| Za týden zapomene | jeden pokus nestačí | kapitola na hodinu a na začátku další hodiny rozcvička z minulé |

## Příběh a svět

Žák se stane novým členem týmu, který chystá studentský hudební festival ŠUM. Do festivalu zbývá 14 dní, web je rozbitý a žák je jediný, kdo umí trochu HTML. Všech 15 misí staví jeden web festivalu a každá mise je jeden den odpočtu.

- **Bára** – hlavní organizátorka. Píše krátce, hlídá termíny a zadává většinu úkolů.
- **Ondra** – shání kapely. Suchý humor, občas něco pokazí.
- **Tereza** – fotky a grafika. Pozná, když něco vypadá divně, a řekne to.
- **Kuba** – zvukař, kdysi dělal weby. Radí v nápovědách a nikdy nedá řešení hned.

Příběh se vypráví jen ve skupinovém chatu ŠUM crew:

- **úkol** napíše člen týmu, nejvýš dvěma větami,
- **Tipni si** je anketa ve skupině; po hlasování žák vidí, jak tipovali ostatní, a i oni se občas spletí,
- **nápovědy** píše Kuba, ve stejných třech stupních jako dřív,
- **po splnění** přijde reakce v chatu a karta do taháku.

| Kapitola | Dny do festivalu | Co se děje |
| --- | --- | --- |
| Řada | 14–11 | Plakáty s QR kódem jdou do tisku a web musí aspoň vypadat jako web: obal, menu, hlavička a patička se sponzory. |
| Napříč | 10–8 | Ondra má kapely. Lineup v kartách, úvod s datem a tlačítkem na vstupenky, startuje prodej. |
| Prostor | 7–5 | Merch a vyhledávání v programu. Vstupenky se prodávají a web musí fungovat na mobilu. |
| Krabice v krabici | 4–1 | Hlavní kapela odřekne. Novinka o náhradě s fotkou, dvě novinky vedle sebe a patička ve sloupcích. |
| Finále | 0 | Ráno v den festivalu Ondra omylem nahraje starý `styl.css`. Do otevření bran v 16:00 musí žák layout postavit znovu. |

- **Postup:** za každou kapitolu dostane žák festivalovou pásku na ruku jiné barvy, po finále pásku crew.
- **Tón:** suchý humor a normální čeština, žádný slang, memy ani emoji. Postavy mluví jako skuteční spolužáci, ne jako dospělí, kteří se snaží znít mladě.

## Herní mechanika a rozhraní

Každá mise má stejné čtyři kroky, aby žák vždy věděl, co přijde:

1. **Tipni si:** anketa od týmu v pracovním panelu uprostřed. Žák vybere ze tří obrázků, co se stane po novém pravidle, a pak vidí, jak hlasovali ostatní.
2. **Zkus:** klikáním přepíná hodnoty a sleduje, jak se náhled mění. Nic nepíše.
3. **Oprav:** napíše řádek CSS tak, aby prvky dojely na čárkované obrysy.
4. **Kde to potkáš:** dostane kartu do taháku s českým překladem vlastnosti, ukázkou z běžného webu a jedním úkonem na svém webu.

```text
Mapa misí: 01–15 a F (finále)
Lišta mise: Mise 05 Na kraje · ① Tipni si — ② Zkus — ③ Oprav · věta „co teď“
+------------------+----------------------+--------------------------------+
| Chat ŠUM crew    | Pracovní panel       | Náhled                         |
| zprávy postav,   | Tipni si: anketa     | rámeček okna prohlížeče,       |
| zadání mise,     | Zkus: čipy           | čárkované obrysy cíle,         |
| nápovědy,        | Oprav: kód, záložky  | Ukaž osy, stav „Sedí X z Y“    |
| reakce           | styl.css a index.html|                                |
+------------------+----------------------+--------------------------------+
```

Na počítači má obrazovka tři sloupce: chat, pracovní panel a náhled. Pracovní panel ukazuje jen to, na čem se právě pracuje: v kroku Tipni si anketu, v kroku Zkus čipy a teprve v kroku Oprav kód. Dokud žák nemůže psát, kód nevidí. Nad sloupci je lišta mise s kroky Tipni si, Zkus a Oprav a jednou větou, co má žák právě dělat. Pracovní panel má růžový stín a hlavní tlačítko je vždy růžové se šipkou. Na tabletu je vlevo jeden panel s přepínačem Chat / Anketa (ve Zkus Chat / Zkus, v Oprav Chat / Kód) a vpravo náhled. Mise začíná v pracovním panelu, nahoře v něm je zadání mise. Na mobilu je náhled přilepený nahoře a stejný přepínač dole; při psaní se náhled zmenší, aby zbylo místo nad klávesnicí, a Kubovy hlášky se ukazují přímo pod kódem. Tlačítko Ukaž osy nakreslí přes rodiče plnou šipkou směr řady a čárkovanou směr napříč.

## `.container` a flex: dvě různé věci

Každá stránka ve hře má stejnou stavbu jako weby na Bootstrapu: pruh přes celou šířku nese pozadí, `.container` uvnitř drží obsah uprostřed a omezuje jeho šířku a teprve jeho děti se řadí flexem. Žák si tak na každé misi zopakuje, že flex srovná jen přímé děti.

```html
<header>
  <div class="container">
    <a class="logo" href="index.html">ŠUM</a>
    <nav>
      <a href="program.html">Program</a>
      <a href="vstupenky.html">Vstupenky</a>
    </nav>
  </div>
</header>
```

```css
.container { padding: 0 24px; max-width: 720px; margin: 0 auto; }
header .container { display: flex; align-items: center; gap: 24px; }
```

- **Pojmy se nepletou:** slovo container ve hře znamená jen tenhle obal. Prvku s `display: flex` hra říká rodič, nikdy „flex kontejner“.
- **Nejčastější chyba:** `display: flex` na `header`. Jediné dítě je pak `.container`, takže se logo a menu nepohnou. Na tom je postavená mise 4.
- **Bez frameworku:** žák píše vlastní `.container` v `styl.css`, Bootstrap ve hře není. Tím později pozná stejný vzor v jakémkoli frameworku.

## Mise

Mise jsou rozdělené do čtyř kapitol, každá na jednu hodinu: **Řada** (mise 1–5), **Napříč** (mise 6–8), **Prostor** (mise 9–11) a **Krabice v krabici** (mise 12–15, layout uvnitř layoutu). Každá mise přidá nejvýš jednu novou věc. V tabulce je pravidlo pro rodiče označené (R) a pravidlo pro dítě (D).

| # | Den a zpráva v chatu | Nová věc | Kde to potkáš na webu | Hotovo, když |
| --- | --- | --- | --- | --- |
| 1 | Den 14 · Bára: „Vítej v týmu. Na velkém monitoru utíká text až do rohů, takhle to do tisku nedám.“ | `.container` s `max-width` a `margin: 0 auto` | každý pruh stránky | obsah má nejvýš 720 px a stojí uprostřed |
| 2 | Den 14 · Ondra: „Menu stojí pod sebou jako fronta na langoše.“ | `display: flex` (R) | menu v hlavičce | 4 odkazy stojí v jedné řadě |
| 3 | Den 13 · Tereza: „Ty odkazy se slily do jednoho černého pruhu.“ | `gap` (R) | mezery v menu a mezi kartami | mezery mají 16 px a v kódu není `margin` |
| 4 | Den 12 · Bára: „Logo a menu vedle sebe, jako má každý festival. Ať dělám, co dělám, nejde to.“ | flex srovná jen přímé děti: pravidlo patří `.container`, ne `header` (R) | každá hlavička s `.container` | logo a menu stojí v řadě |
| 5 | Den 11 · Tereza: „Logo vlevo, menu vpravo. A sponzory v patičce doprostřed.“ | `justify-content` (R) | hlavička, patička | 2 podúrovně: `space-between` v hlavičce, `center` v patičce |
| 6 | Den 10 · Tereza: „Zvětšila jsem logo a tlačítka v menu se natáhla do jeho výšky.“ | `align-items` (R) | svislé zarovnání v hlavičce, ikona vedle textu | menu je ve středu výšky loga a tlačítka se nenatahují |
| 7 | Den 9 · Tereza: „Udělala jsem nový úvod s datem a tlačítkem Vstupenky. Jenže všechno stojí vedle sebe.“ | `flex-direction: column` (R) | úvodní banner, menu na mobilu | nadpis, datum a tlačítko jsou pod sebou a šipka směru řady ukazuje dolů |
| 8 | Den 8 · Bára: „Datum a tlačítko Vstupenky přesně doprostřed úvodu. Dneska spouštíme prodej.“ | `align-items: center` ve sloupci, opakování mise 6 (R) | úvodní banner, přihlašovací okno | datum a tlačítko jsou uprostřed vodorovně i svisle |
| 9 | Den 7 · Kuba: „Vyhledávání v programu je malinké, má zabrat všechno volné místo.“ | `flex: 1` (D) | vyhledávací pole, obsah vedle bočního panelu | pole vyplní místo mezi popiskem a tlačítkem |
| 10 | Den 6 · Tereza: „Merch se na mobilu mačká do nudlí.“ | `flex-wrap: wrap` (R), k tomu známé `min-width: 240px` (D) | galerie, karty produktů, stránka Tvorba | karty se zalomí v náhledu pro počítač i pro mobil |
| 11 | Den 5 · Bára: „Když přibyl Košík, menu uteklo doprostřed. Chci menu hned u loga a Košík úplně vpravo.“ | `margin-left: auto` (D) | Košík nebo Přihlásit v menu | menu stojí hned u loga a Košík u pravého okraje `.container` |
| 12 | Den 4 · Tereza: „Tlačítka Do košíku skáčou, každé je jinde podle délky názvu.“ | dítě může být i rodičem: karta je dítě řady a rodič svého obsahu (`flex-direction: column`), tlačítko dostane `margin-top: auto` (D) | karty produktů, ceník, karty článků | tlačítka všech karet jsou dole na jedné lince |
| 13 | Den 3 · Ondra: „Hlavní kapela odřekla. Píšu novinku o náhradě, fotka vlevo, text vpravo. Fotka se mi natahuje.“ | layout uvnitř článku: `align-items: flex-start` na článku (R); `display: flex` a `gap` už článek má | novinky, recenze, položky v košíku | fotka vlevo se nenatahuje do výšky textu |
| 14 | Den 2 · Bára: „Dvě novinky vedle sebe: náhradní kapela a počasí. Na mobilu pod sebou.“ | tři patra vnoření: řada článků, článek, uvnitř fotka s textem z mise 13; nové vlastnosti žádné | blog, aktuality, výpis služeb | články stojí vedle sebe, uvnitř každého sedí fotka s textem a na mobilu jsou pod sebou |
| 15 | Den 1 · Kuba: „Patička má mít tři sloupce: kontakt, sponzoři, sítě.“ | stejný prvek se chová jinak podle místa: `footer nav { flex-direction: column; }` (R) | patička webu, rozbalovací menu | tři sloupce vedle sebe, v každém odkazy pod sebou |

Rychlejší žáci mají bonusové mise: `align-self`, `order` a další hodnoty `justify-content`. Ve hře zatím nejsou, přijdou v další verzi. Každá mise má i těžší verzi bez obrysů, jen se zprávou v chatu. Řadu karet jde postavit i gridem; hra zůstává u flexu a grid nechává na samostatné téma.

## Závěrečná mise: den festivalu

Ráno v den festivalu Ondra omylem nahraje na web starý `styl.css` a celý layout se rozsype. Brány se otevírají v 16:00. Žák dostane hotové HTML a `styl.css` s barvami, písmem a mezerami, `.container` a všechna pravidla flexu doplní sám.

```text
Finále · sedm pruhů · číslo v závorce = mise, kde se žák pravidlo naučil

1 Hlavička · header › .container
  .container: max-width: 720px; margin: 0 auto (1)
  header .container: display: flex; justify-content: space-between; align-items: center (4, 5, 6)
  nav: display: flex (2) · Košík: margin-left: auto (11)
2 Úvod · section.uvod › .container
  .uvod .container: display: flex; flex-direction: column;
                    justify-content: center; align-items: center (7, 8)
3 Kapely · section.kapely › .container › .karty
  .karty: display: flex; flex-wrap: wrap (2, 10)
4 Program · section.program › .container › .hledani
  .hledani: display: flex; align-items: center (2, 6) · input: flex: 1 (9)
5 Merch · section.merch › .container › .produkty
  .produkty: display: flex; flex-wrap: wrap (10)
  .produkt: flex: 1; min-width: 240px (10) · display: flex; flex-direction: column (12)
  tlačítko Do košíku: margin-top: auto (12)
6 Novinky · section.novinky › .container › .clanky
  .clanky: display: flex; flex-wrap: wrap (14)
  .clanek: display: flex; align-items: flex-start (13) · flex: 1; min-width: 280px (14)
7 Patička · footer › .container
  footer .container: display: flex; justify-content: center (5)
  footer nav { flex-direction: column; } (15)
```

Finále jde po pruzích, ne najednou: hra odemyká hlavičku, úvod, kapely, program, merch, novinky a patičku ve sloupcích. Každý pruh kontroluje zvlášť. Tahák s českými překlady je celou dobu vidět. Obrysy cíle se ukážou po první neúspěšné kontrole, v těžší verzi vůbec. Po splnění žák dostane pásku crew a finální CSS si zkopíruje do vlastního projektu.

## Zpětná vazba, nápovědy a hodnocení

Hra hodnotí výsledek na obrazovce, ne konkrétní zápis. Projde každé správné řešení, takže žák může experimentovat.

- **Sedí, nebo nesedí:** prvek, který dojede na svůj obrys, dostane plný zelený obrys a fajfku. Hra se nespoléhá jen na barvu.
- **Nápověda ve 3 stupních:** 1) otázka od Kuby („Komu tahle vlastnost patří, rodiči, nebo dětem?“), 2) název vlastnosti, 3) celý řádek kódu.
- **Hvězdy:** 3 bez nápovědy, 2 s jednou nápovědou, 1 s více. Žádné životy, žádný časový limit.
- **Taháček:** po každé misi žák získá kartu vlastnosti s krátkou ukázkou. Na konci z karet vznikne tahák k vytištění.

Hra pozná nejčastější chyby začátečníků a odpoví na ně cíleně:

| Chyba žáka | Co napíše Kuba |
| --- | --- |
| `display: flex` dá na `header`, ale děti jsou až v `.container` | „Flex srovná jen přímé děti. Tvoje logo a menu bydlí o patro níž, v `.container`.“ |
| `justify-content` napíše dětem místo rodiči | „Tahle vlastnost řídí děti, ale dostat ji musí rodič.“ |
| chybí `display: flex` | „Nic se neděje: rodič ještě nemá `display: flex`.“ |
| po `column` zamění `justify-content` a `align-items` | „Ve sloupci jde řada shora dolů. Potřebuješ `justify-content` i `align-items`.“ |
| překlep v hodnotě, třeba `space-beetween` | „Hodnotu „space-beetween“ vlastnost `justify-content` nezná. Nemyslíš `space-between`?“ |
| mezery udělá přes `margin` | „`margin` odsune celé menu, ne odkazy od sebe. Mezery mezi dětmi dělá `gap`.“ |

## Vizuální styl a UX

Hra vypadá jako festivalový plakát tištěný na risografu: papírový podklad s jemným rastrem, fluo růžová, černá a modrá a výrazné bezpatkové písmo. Náhled webu je připevněný lepicí páskou jako plakát na nástěnce. Jednoduchý zůstává třemi sloupci: chat, editor a náhled.

- **Písmo:** Bricolage Grotesque na nadpisy, IBM Plex Sans na text a IBM Plex Mono na kód. Plex ladí se školní identitou.
- **Barvy rolí:** rodič modrá (#1F5FD1), dítě růžová (#FF4FA3), splněno zelená. Modrá a růžová se liší i světlostí, takže je rozliší i barvoslepý žák. Na růžové je vždy jen tmavý text.
- **Editor:** po dvojtečce nabídne povolené hodnoty, aby začátečníky nebrzdily překlepy. V kapitole 3 se nabídka vypne a žák už píše zpaměti.
- **Náhled:** přepínač šířky počítač / mobil se objeví od mise 8, kdy začne dávat smysl.
- **Postup:** odpočet dní do festivalu a festivalové pásky za kapitoly. Postup se ukládá v prohlížeči a mise jdou vybrat z mapy, takže učitel může skočit rovnou na kapitolu 2. Tlačítko Začít znovu v horní liště spustí znovu jen aktuální misi, nebo smaže postup a vrátí hru na úvod.
- **Přístupnost:** kontrast textu aspoň 4,5 : 1 a vše jde ovládat klávesnicí.

## Použití ve výuce a navázání na projekt About me

Každá kapitola zabere jednu hodinu: asi 25 minut hry, zbytek práce na vlastním webu. Mezi kapitolami je týden, aby se nové věci usadily, a rozcvička je připomene.

| Hodina | Ve hře | Pak na vlastním webu |
| --- | --- | --- |
| 1. | 10 min nástup naživo, kapitola Řada (mise 1–5) | `.container` ve všech pruzích, menu a hlavička |
| 2. | 3 min rozcvička, kapitola Napříč (mise 6–8) | zarovnání v hlavičce, úvodní banner |
| 3. | 3 min rozcvička, kapitola Prostor (mise 9–11) | karty na stránce Tvorba |
| 4. | 3 min rozcvička, kapitola Krabice v krabici (mise 12–15) | obsah karet na stránce Tvorba, fotka vedle textu u koníčků |
| 5. | finále | dokončení webu a kontrola ve validátoru |

V projektu About me si žák vyzkouší stejné vzory jako ve hře:

- **každý pruh:** pozadí přes celou šířku a uvnitř `.container`,
- **hlavička:** jméno vlevo, menu vpravo (`header .container` s `display: flex`, `justify-content: space-between` a `align-items: center`),
- **menu:** odkazy v řadě s mezerami (`display: flex`, `gap`),
- **stránka Tvorba:** karty, které se na mobilu zalomí (`flex-wrap: wrap`, u karty `flex: 1` a `min-width: 240px`),

**Nástup naživo** otevírá 1. hodinu. Čtyři žáci různé výšky jsou děti, obdélník vyznačený páskou na zemi je rodič. Učitel volá vlastnosti a žáci se přestavují: `display: flex` vedle sebe, `gap` krok od sebe, `justify-content: space-between` na kraje obdélníku, `flex-direction: column` do zástupu. Na výškách je vidět i `align-items`: stojí srovnaní podle chodidel, tedy `flex-end`.

V kapitole 1 žáci hrají ve dvojicích: jeden píše, druhý radí a po misi se vymění. Rychlejší žáci pak hrají mise v těžší verzi bez obrysů. Na konci hra ukáže obrazovku se jménem, hvězdami a finálním CSS, kterou žák odevzdá jako snímek obrazovky.

## Technická realizace a další kroky

Hra jde postavit v čistém HTML, CSS a JavaScriptu bez knihoven a bez serveru. Stačí ji nahrát na školní web nebo otevřít ze složky.

- **Mise jako data:** každá mise je jeden datový objekt v souboru hry se zadáním, tipovací otázkou, hodnotami pro krok Zkus, HTML, zamčeným CSS, volnými řádky, cílovým CSS, nápovědami a typickými chybami. Nová mise je nový objekt.
- **Kontrola:** náhled se vykreslí dvakrát, jednou se žákovým CSS a jednou skrytě s cílovým. Polohy a velikosti prvků se porovnají přes `getBoundingClientRect()` s tolerancí 2 px, proto projde každé správné řešení.
- **Izolace:** žákovo CSS běží v odděleném `Shadow DOM`, takže nemůže rozbít rozhraní hry.
- **Postup:** ukládá se do `localStorage`, bez přihlašování.

Další kroky:

- [x] odsouhlasit seznam misí a postavy
- [x] postavit prototyp kapitoly 1 (mise 1–5)
- [ ] vyzkoušet prototyp s jednou třídou a upravit texty podle reakcí
- [x] doplnit kapitoly 2 až 4 a finále
- [x] automatické testy (`testy/test_hra.py`) na 1920×1000, 1180×820 a 390×844
- [ ] bonusové mise (`align-self`, `order`, další hodnoty `justify-content`) a bonusová karta s hlavní a vedlejší osou
