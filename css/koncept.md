# Bublina – koncept webové hry o základech CSS

4. 12. 2026 · schváleno, hotová celá hra (19 misí, finále a bonus), čeká na zahrání

## Shrnutí

Bublina je hra v prohlížeči na čtyři vyučovací hodiny. Spolužáci rozjíždějí stánek s bubble tea a mají k němu web v holém HTML: černé písmo na bílé. Žák za 19 misí napíše soubor `styl.css` a ve finále ho postaví znovu.

- **Pro koho:** 1. ročník SŠ, 15 let. Znají HTML značky (Útulek Pelech), CSS ještě neviděli.
- **Místo v sérii:** po Útulku Pelech (HTML), před FlexFixem. FlexFix počítá s tím, že žák umí text, barvy, odsazení a pozadí.
- **Délka:** 4 hodiny, v každé asi 25 minut hry a zbytek práce na webu About me.
- **Ve hře není:** flex, grid, pozicování, jednotky `rem` a `em`, média dotazy.
- **Jednotky:** jen `px` a `%`.

## Výukové cíle

Hra staví na jedné myšlence: pravidlo CSS říká, **koho** vybrat a **co** mu změnit.

Po hře žák:

1. připojí `styl.css` k stránce a ví, že jeden soubor oblékne víc stránek,
2. napíše pravidlo se selektorem, vlastností, hodnotou a středníkem,
3. vybere prvky značkou, třídou (`.uvod`), potomkem (`nav a`) a seznamem (`h1, h2`),
4. nastaví písmo: `font-family`, `font-size`, `font-weight`, `line-height`, `text-align`,
5. přidá písmo z Google Fonts přes `@import` a doplní náhradní písmo,
6. zapíše barvu v HEX, `rgb()` a `rgba()` a ví, co dělá průhlednost,
7. uloží barvu do proměnné v `:root` a použije ji přes `var()`,
8. začne CSS resetem a ví, co dělá každý jeho řádek,
9. rozliší `padding`, `border` a `margin` a vycentruje obsah přes `.container`,
10. vloží obrázek na pozadí, roztáhne ho a ztmaví, aby šel text přečíst, a fotky ořízne bez deformace.

## Typické chybné představy

| Představa žáka | Co hra odpoví |
| --- | --- |
| Na středníku nezáleží | „Bez středníku si prohlížeč slepí dva řádky a zahodí oba.“ |
| Třída se v CSS píše bez tečky | vysvětlení v anketě a čipech mise 7: „Tečka vybírá třídu.“ Past to není, selektor žák nepíše |
| Tečka patří i do HTML | vysvětlení v misi 7: pravidlo `.uvod` vybírá `class="uvod"`. Past to není, HTML s třídou žák nepíše |
| Velikost jde psát bez jednotky | „`48` samo nic neznamená. Napiš `48px`.“ |
| Název písma s mezerou nepotřebuje uvozovky | hra to neřeší, Fredoka i Nunito jsou jednoslovná a v kódu jsou vždy v uvozovkách |
| `@import` může být kdekoli | „`@import` musí být na začátku souboru, jinak se neprovede.“ |
| Písmo se musí nastavit každému prvku | „Písmo se dědí. Stačí ho dát na `body`.“ |
| `color` obarví pozadí | „`color` je barva písma, pozadí je `background-color`.“ |
| V HEX může být libovolné písmeno | „HEX zná jen 0–9 a A–F.“ |
| `rgba` s průhledností 50 | „Průhlednost je číslo od 0 do 1, polovina je `0.5`.“ |
| Proměnná se píše bez dvou pomlček nebo bez `var()` | „Proměnná se jmenuje `--taro` a čte se `var(--taro)`.“ |
| `padding` a `margin` jsou totéž | „`padding` je uvnitř rámečku a bere si barvu pozadí. `margin` je venku.“ |
| `text-align: center` vycentruje blok | „To hýbe textem. Blok vycentruje `margin: 0 auto` spolu s `max-width`.“ |
| `width: 100%` se vždy vejde | „Padding a okraj se přičítají. Pomůže `box-sizing: border-box`.“ |
| Odkazu stačí `padding` nahoře a dole | „Odkaz je v řádku. Přidej `display: inline-block`.“ |
| `width` a `height` fotku jen zmenší | „Bez `object-fit: cover` se fotka zdeformuje.“ |
| Pozadí se vkládá přes `img` | „Pozadí patří do CSS: `background-image: url(…)`.“ |

## Příběh a svět

Žák je v partě spolužáků, kteří otevírají stánek s bubble tea **Bublina**. Do otevření zbývá 19 dní.

- **Nikol** – šéfka stánku. Píše krátce a hlídá termín.
- **Matěj** – míchá nápoje. Suchý humor, občas něco rozlije.
- **Adéla** – grafička. Posílá barvy, písma a velikosti.
- **Šimon** – dělal už pár webů. Vysvětluje a dává nápovědy.

- Příběh se vypráví jen ve skupinovém chatu.
- **Hodnoty z návrhu:** přesné barvy a velikosti posílá Adéla jako kartičku v chatu (vzorek barvy, kód, tlačítko Zkopírovat). Žák nemusí nic odhadovat.
- **Odměny:** za každou kapitolu perla do kelímku jiné barvy, po finále zlatá.
- **Tón:** normální čeština, žádný slang, memy ani emoji.

## Web na začátku

Jedna úvodní stránka `index.html` a od mise 5 druhá `napoje.html`. HTML žák nepíše, kromě mise 5.

```html
<header>
  <div class="container">
    <a class="logo" href="index.html">Bublina</a>
    <nav>
      <a href="napoje.html">Nápoje</a>
      <a href="#kde">Kde nás najdeš</a>
    </nav>
  </div>
</header>
<main>
  <section class="uvod">
    <div class="container">
      <h1>Bublina</h1>
      <p>Bubble tea hned vedle školy.</p>
      <p class="akce">Otevíráme 23. června</p>
      <a class="tlacitko" href="napoje.html">Vybrat nápoj</a>
    </div>
  </section>
  <section class="nabidka">
    <div class="container">
      <h2>Co mícháme</h2>
      <article class="napoj">
        <img src="obrazky/taro.jpg" alt="Fialový nápoj z tara s perlami">
        <h3>Taro</h3>
        <p>Jemné, sladké a fialové.</p>
        <p class="cena">79 Kč</p>
      </article>
      <!-- stejně Mango a Matcha -->
    </div>
  </section>
</main>
<footer id="kde">
  <div class="container">
    <p>U školy, po–pá 12–17</p>
  </div>
</footer>
```

- Karty nápojů jsou pod sebou. Řadu vedle sebe naučí až FlexFix, hra ji nenaznačuje.
- `styl.css` je na začátku prázdný.

## Kroky mise

**Tipni si → Zkus → Oprav**, potom karta do taháku, stejně jako v ostatních hrách.

1. **Tipni si:** anketa se třemi obrázky výsledku, hlasují i postavy.
2. **Zkus:** čipy mění hodnotu a náhled se mění hned.
3. **Oprav:** žák píše do zvýrazněného místa v `styl.css`.

Karta v taháku obsahuje: vlastnost, koho vybírá, český překlad, ukázku, „Kde to potkáš“ a „Na svém webu“.

### Ukázka: mise 12

- **Zpráva (Matěj):** „Texty se lepí na kraje a tlačítko je těsné jak mikina po vyprání.“
- **Tipni si:** „Co udělá `padding: 24px 0` na úvodu?“ A) místo uvnitř nahoře a dole v barvě pozadí, B) mezera nad a pod úvodem mimo barvu, C) místo jen po stranách. Správně A.
- **Zkus:** `padding` na `.uvod`; `display` na `.tlacitko`: `inline` / `inline-block`.
- **Oprav:** „Dej pruhům 24 px nahoře a dole, `.container` 24 px po stranách a tlačítku 12 px nahoře a dole a 24 px po stranách.“
- **Nápovědy:** 1) „Potřebuješ místo uvnitř prvků a tlačítko je odkaz v řádku.“ 2) „`padding` se dvěma čísly a u tlačítka `display: inline-block`.“ 3) hotové řešení.
- **Past:** `margin` místo `padding`: „To je mezera venku. Barva pruhu se nezvětší.“

## Mise

Kapitoly: **Písmo** (1–5), **Barvy** (6–10), **Krabice** (11–15), **Obrázky** (16–19 a finále).

### Hodina 1: Písmo

| # | Den a zpráva v chatu | Co se učí a koho vybírá | Kde to potkáš | Hotovo, když |
| --- | --- | --- | --- | --- |
| 1 | 19 · Nikol: „Název stánku není z ulice vidět. Chci ho velký a uprostřed.“ | pravidlo: selektor, vlastnost, hodnota; `h1`, `font-size`, `text-align` | nadpisy úvodních stránek | `h1` má 56 px a je uprostřed |
| 2 | 18 · Adéla: „Tohle písmo vypadá jako úřední dopis. Nadpisy chci ve Fredoce.“ | `@import` z Google Fonts, `font-family` s náhradou; seznam `h1, h2` | skoro každý web | `h1` a `h2` mají `'Fredoka', sans-serif` |
| 3 | 17 · Adéla: „Nadpisy dobré, zbytek pořád úřad. Všechno ostatní chci v Nunito.“ | `font-family` na `body`; dědičnost | základní písmo webu | text, menu i patička mají Nunito, nadpisy zůstaly ve Fredoce |
| 4 | 16 · Matěj: „Popisy nápojů se čtou jak smlouva s operátorem. Dej jim vzduch.“ | `font-size` a `line-height` na `body` | články, blogy | text má 18 px a řádkování 1.6 |
| 5 | 15 · Nikol: „Stránka s nápoji je úplně holá, jako by styl nikdy neexistoval.“ | `<link rel="stylesheet" href="styl.css">` v `head` | každý web s víc stránkami | `napoje.html` vypadá stejně jako úvod |

### Hodina 2: Barvy

| # | Den a zpráva v chatu | Co se učí a koho vybírá | Kde to potkáš | Hotovo, když |
| --- | --- | --- | --- | --- |
| 6 | 14 · Adéla: „Černé nadpisy k nám nejdou. Posílám barvu lilek.“ | `color` v HEX; `h1, h2, h3` | barvy značek | nadpisy mají `#35214F` |
| 7 | 13 · Nikol: „Úvod se ztrácí ve zbytku stránky. Podbarvi jen ten.“ | třída `.uvod`, `background-color` | bannery, upoutávky | jen úvod má pozadí taro |
| 8 | 12 · Matěj: „Menu je modré a podtržené jako z minulého století. Lidi nepoznají, že patří k nám.“ | potomek `nav a`; `color`, `text-decoration`, `font-weight` | menu | odkazy v menu jsou lilkové, tučné a bez podtržení, odkazy jinde se nezměnily |
| 9 | 11 · Adéla: „Patičku posílám v RGB. Štítek s datem chci poloprůhledně bílý, ať jím prosvítá barva.“ | `rgb()` a `rgba()`; `footer`, `.akce` | průhledné štítky a panely | patička je lilková s bílým textem, `.akce` má bílou s průhledností 0.6 |
| 10 | 10 · Nikol: „Lilková je na webu na čtyřech místech. Až bude mango týden, chci ji změnit jedním řádkem.“ | `:root`, `--nazev`, `var()` | tmavý režim, barvy značky | po změně hodnoty proměnné se přebarví všechna čtyři místa (nadpisy, logo, menu, patička) |

### Hodina 3: Krabice

| # | Den a zpráva v chatu | Co se učí a koho vybírá | Kde to potkáš | Hotovo, když |
| --- | --- | --- | --- | --- |
| 11 | 9 · Matěj: „Kolem barevných pruhů je světlý rámeček. Nikdo z nás ho nenapsal.“ | `*`, `margin: 0`, `padding: 0`: výchozí mezery prohlížeče | začátek každého stylu | pruhy sahají k okrajům okna a reset maže i vnitřní mezery (hra to ověří na skrytém seznamu) |
| 12 | 8 · Matěj: „Texty se lepí na kraje a tlačítko je těsné jak mikina po vyprání.“ | `padding` na `header, section, footer` (nahoře a dole), `.container` (po stranách) a `.tlacitko`; `display: inline-block` | tlačítka | pruhy, obaly a tlačítko mají místo uvnitř |
| 13 | 7 · Nikol: „Na velké obrazovce utíká text od kraje ke kraji.“ | `.container`: `max-width`, `margin: 0 auto` | skoro každý web | obsah je uprostřed a nejvýš 720 px široký |
| 14 | 6 · Adéla: „Nápoje se slévají. Z každého udělej kartu.“ | `.napoj`: `border`, `border-radius`, `padding`, `margin-bottom` | karty produktů | karty mají rámeček, zaoblené rohy a mezery mezi sebou |
| 15 | 5 · Matěj: „Tlačítko Objednat jsem roztáhl na celou kartu. Teď z ní čouhá.“ | `box-sizing: border-box` v `*` | formuláře, tlačítka na celou šířku | tlačítko se vejde do karty |

Od mise 15 je reset celý:

```css
* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}
```

### Hodina 4: Obrázky a finále

| # | Den a zpráva v chatu | Co se učí a koho vybírá | Kde to potkáš | Hotovo, když |
| --- | --- | --- | --- | --- |
| 16 | 4 · Adéla: „Fotky nápojů jsou každá jinak velká. Chci je stejné a žádný kelímek zmáčknutý.“ | `.napoj img`: `width: 100%`, `height`, `object-fit: cover` | e-shopy, galerie | fotky mají šířku karty, výšku 200 px a nejsou zdeformované |
| 17 | 3 · Nikol: „Do úvodu chci jako pozadí fotku našeho stánku.“ | `background-image: url(…)` | úvodní bannery | za textem úvodu je fotka |
| 18 | 2 · Matěj: „Fotka se v úvodu opakuje jako tapeta v kuchyni.“ | `background-size: cover`, `background-position: center` | úvodní bannery | jedna fotka vyplní celý úvod a je vycentrovaná |
| 19 | 1 · Adéla: „Nápis se na fotce nedá přečíst. Ztmav ji a text dej bílý.“ | `linear-gradient` s `rgba()` před `url()`; bílý text na `.uvod` a `.uvod h1` | filmové a hudební weby | přes fotku je tmavá vrstva a text je bílý |

Každá mise začíná ve stavu, ve kterém skončila předchozí. Když mise potřebuje prvek, který na webu ještě není (tlačítko Objednat v misi 15), přidá ho hra do HTML a postava o tom napíše.

**Co dopíše Adéla:** styl, který žádná mise neučí, přibude jako zamčený kód z už probraných vlastností: mléčné pozadí webu od mise 8, logo od mise 9, barvy tlačítka od mise 12, odsazení štítku s datem od mise 13 a broskvové tlačítko s lilkovým textem ve štítku od mise 19. Matěj v misi 15 přidá do karet tlačítko Objednat. Hra to vždy oznámí v chatu.

## Finále: den otevření

Den 0 · Matěj: „Rozlil jsem taro na notebook a styl je pryč.“ Nikol: „Otevíráme v poledne. Zvládneš ho napsat znovu?“

Žák dostane hotové HTML a `styl.css`, ve kterém má psát po pruzích. Zadání pruhu s přesnými hodnotami posílá Adéla. Pruh se kontroluje průběžně a po splnění se zamkne; obrysy cíle se ukážou po prvním tlačítku **Zkontrolovat pruh**, které neprojde (v těžší verzi vůbec). Co by finále jen natahovalo, je předvyplněné.

| Pruh | Co žák píše | Předvyplněno | Mise |
| --- | --- | --- | --- |
| 1 Základ | reset, `:root` s `--lilek` a `--taro` | `@import` | 10, 11, 15 |
| 2 Písmo | `body`, `h1`, `h1, h2`, barva `h1, h2, h3` | pozadí stránky, logo | 1–4, 6, 10 |
| 3 Hlavička | `nav a`, `padding` pruhů, `.container` | logo | 8, 12, 13 |
| 4 Úvod | fotka se ztmavením, `cover`, `center`, bílý text, `.uvod h1`, pozadí `.akce` | barva úvodu `var(--taro)`, tlačítko | 9, 17–19 |
| 5 Nabídka | `.napoj`, `.napoj img` | tlačítko Objednat | 14, 16 |
| 6 Patička | pozadí a písmo `footer` v `rgb()` | nic | 9 |

Po finále hra ukáže okno se jménem, hvězdami (celkem nejvýš 60), celým `styl.css` ke zkopírování, odkazem na fonts.google.com a výzvou ke snímku obrazovky. Dostane se za něj zlatá perla.

### Bonus po finále

Pro rychlé žáky, bez vlivu na dokončení hry a bez hvězd: tlačítko po najetí myší změní barvu (`.tlacitko:hover`) a karty nápojů dostanou stín (`box-shadow`). Má stejné tři kroky jako mise a dvě karty do taháku. Přepínač **Myš nad tlačítkem** ukáže stav pod myší i na tabletu.

## Zpětná vazba a kontrola

- **Kontroluje se výsledek:** hra vykreslí stránku žáka a cílovou a porovná polohu a velikost prvků (tolerance 2 px) **a spočítané vlastnosti** (barvy, písmo, velikost a tloušťka, řádkování, rámeček, pozadí). Je jedno, jestli žák napíše barvu v HEX, `rgb()` nebo přes proměnnou, nebo jestli použije zkratku.
- **Proměnné (mise 10):** hra zkusí proměnnou `--lilek` přepsat mangovou a zkontroluje, že se přebarvila všechna místa. Natvrdo zapsaná barva tedy neprojde. V náhledu to ukazuje zapnutý přepínač **Mango týden**.
- **Reset (mise 11 a finále):** na webu žádný seznam není, proto hra `padding: 0` ověřuje na skrytém seznamu, který žák nevidí.
- **Mobilní šířka:** mise 13, 15, 16 a 18 a ve finále pruhy Hlavička a Nabídka se kontrolují i v mobilní šířce.
- **Google Fonts:** žákův `@import` hra jen přečte, cizí adresy nenačítá. Fredoku a Nunito má načtené sama a v náhledu je ukáže až po správném `@import`; bez něj nastoupí náhradní písmo. Kontroluje se zapsaný název písma, takže hra jde dohrát i bez internetu.
- **Sedí X z Y** a čárkované obrysy cíle. U barev a písma, kde se obrys nezmění, ukáže náhled vedle prvku štítek „cíl“ se vzorkem.
- **Nápovědy ve třech stupních:** postrčení, název vlastnosti, hotové řešení.
- **Editor napovídá** hodnoty po dvojtečce v kapitolách Písmo a Barvy, dál už ne.
- **Hvězdy:** v misi 3 bez nápovědy, 2 s jednou, 1 s více. Ve finále se nápovědy sčítají za všechny pruhy: 3 bez nápovědy, 2 nejvýš se třemi, 1 s více.

## Rozložení obrazovky

```text
Mapa misí: 01–19, F a B (bonus)
Lišta mise: Mise 07 Jen úvod · ① Tipni si — ② Zkus — ③ Oprav · věta „co teď“
+------------------+----------------------+----------------------------------+
| Chat Bubliny     | Pracovní panel       | Náhled v rámečku prohlížeče      |
| zprávy, zadání,  | Tipni si: anketa     | obrysy cíle, „Sedí X z Y“,       |
| vzorník,         | Zkus: čipy           | Ukaž krabice, Počítač / Mobil    |
| nápovědy         | Oprav: styl.css a    |                                  |
|                  | index.html, žák píše |                                  |
|                  | do zvýrazněného místa|                                  |
+------------------+----------------------+----------------------------------+
```

- **Pracovní panel** ukazuje jen to, na čem se právě pracuje: anketu, čipy, nebo kód. Kód žák uvidí až v kroku Oprav, kdy do něj může psát. Na tabletu a mobilu se přepínač jmenuje Chat / Anketa, Chat / Zkus a Chat / Kód podle kroku a mise začíná v pracovním panelu se zadáním nahoře.

- **Ukaž krabice** (od mise 11): šrafovaný `padding`, `border` a `margin` jako ve vývojářských nástrojích, s legendou, komu patří.
- Na počítači se dlouhý `styl.css` posouvá uvnitř editoru a hra sama ukáže místo, kam se píše.
- **Vzorník** u barev: čtvereček vedle každého barevného kódu v editoru.
- **Počítač / Mobil** se objeví od mise 13.
- Tablet, mobil, mapa misí, taháček, Začít znovu a ukládání postupu fungují podle constitution.

### Paleta „Taro“

| Barva | Kde | Kontrast s lilkovou |
| --- | --- | --- |
| taro `#BCA4F7` | hlavní tlačítko, aktuální krok, zvýraznění v editoru, úvod webu | 6,6 : 1 |
| lilek `#35214F` | text, nadpisy, patička webu | – |
| broskvová `#FFC3A6` | štítky a ceny na webu, mango týden | 9,2 : 1 |
| mléčná `#FBF6EF` | pozadí webu | 13,2 : 1 |

Taro ani broskvová se nepoužijí jako barva písma na světlém pozadí, nemají dost kontrastu (výjimkou jsou ukázky v misi 6, kde to čip rovnou řekne). Paleta je použitá v celé hře; po výslovném schválení se zapíše do constitution.

**Písma:** hra i web mají nadpisy ve Fredoce. Web má text v Nunito, ovládání hry v IBM Plex Sans a kód v IBM Plex Mono.

**Obrázky** (nápoje a stánek) jsou kreslené a vložené přímo ve hře. V kódu mají normální cestu (`obrazky/taro.jpg`).

## Plán hodin a přenos na web About me

| Hodina | Ve hře | Pak na vlastním webu |
| --- | --- | --- |
| 1. | 10 min nástup naživo, kapitola Písmo | založit `styl.css`, připojit ho ke všem stránkám, vybrat dvě písma na fonts.google.com |
| 2. | 3 min rozcvička, kapitola Barvy | zvolit 3–4 barvy, uložit je do proměnných, obarvit nadpisy, menu a patičku |
| 3. | 3 min rozcvička, kapitola Krabice | přidat reset, `.container`, odsazení a z koníčků udělat karty |
| 4. | 3 min rozcvička, mise 16–19 a finále | fotka na pozadí úvodu a sjednocené fotky |

**Nástup naživo:** učitel otevře vývojářské nástroje na libovolném webu a třída tipuje, co se stane, když vypne styl.

Čtvrtá hodina je nejplnější. Jestli se finále vejde, ověří až prototyp ve třídě.

## Odchylky od constitution

- **Reset přijde až v misi 11** (a celý v misi 15), takže první dvě kapitoly CSS resetem nezačínají. Dřív by to byl kód, který žák ještě nezná, a neměl by viditelný důvod. Ve finále už je reset na začátku.
- **`.container` začne fungovat až v misi 13**, do té doby je v HTML bez pravidla.
- **Kontrola porovnává kromě polohy prvků i spočítané vlastnosti**, protože barvu ani písmo z polohy poznat nejde.
- **HTML v misi 1–4 má `head` sbalený**, aby žák neviděl `link` dřív, než ho v misi 5 napíše.
- **Selektory žák ve hře nepíše.** Čte je, v anketách tipuje, koho vyberou, a doplňuje do nich deklarace. Psát vlastní selektory si vyzkouší na webu About me.

## Technická realizace

Jeden soubor `css/index.html` bez knihoven, funguje přes `file://` i pod Live Serverem. Mise a pravidla CSS jsou data, engine je zvlášť. Náhled a kontrola běží v Shadow DOM, obrázky jsou nakreslené přímo ve hře. Postup se ukládá do `localStorage`, rozepsané finále se po zavření stránky začíná znovu. Testy v Playwrightu jsou ve složce `css/testy/`.

## Rozhodnuto

- Název a postavy: Bublina, Nikol, Matěj, Adéla, Šimon.
- Reset ve dvou krocích (mise 11 a 15).
- `:hover` a `box-shadow` jsou bonus po finále.

## Další kroky

- [x] schválit seznam misí, postavy a body k rozhodnutí
- [x] prototyp: engine, mise 1, 7 a 12 a ukázka palety
- [x] celá hra, finále a bonus
- [x] testy, snímky a korektura (1920×1000, 1180×820, 390×844 a horní lišta na 360 px)
- [ ] zahrát celou hru a připomínkovat
- [ ] zahrát celou hru se třídou a upravit podle reakcí
