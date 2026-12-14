# Constitution: výukové minihry (HTML, CSS, JavaScript)

Tento soubor platí pro každou minihru v této složce. Přečti ho celý dřív, než začneš navrhovat nebo psát kód. Když konkrétní zadání od učitele říká něco jiného, platí zadání; rozpor ale zmiň.

Pravidla vznikla při vývoji hry **FlexFix ŠUM** (flexbox, 15 misí a finále). Příklady v textu jsou odtamtud.

---

## 1. Pro koho to je

- Žáci SPŠE a VOŠ Pardubice, kolem 15 let, hodiny webdesignu.
- Hra doplňuje hodinu: asi 25 minut hraní, ve zbytku hodiny žák pracuje na vlastním webu.
- Hraje se ve třídě na počítačích, ale hra musí fungovat i na tabletu a mobilu.
- Žáci čtou málo. Každé slovo navíc je překážka.
- Učitel musí umět hru řídit: skočit na libovolnou kapitolu a pro další třídu začít od začátku.

## 2. Neporušitelné zásady

1. **Každý úkol musí mít viditelný důvod.** Vlastnost nebo konstrukci učíme jen tam, kde je bez ní výsledek viditelně špatně. Test: odeber řešení. Když se náhled nezmění, nebo jen nepatrně, úkol nemá důvod a musí se předělat.
   *FlexFix:* `flex-direction: column` u karty kapely neobstál, protože blokové prvky jsou pod sebou i bez flexu. Mise se proto přesunula na úvod, který už byl flex a obsah v něm stál v řadě.
2. **Návaznosti.** Mise začíná ve stavu, ve kterém skončila předchozí, pokud koncept neříká jinak. Žák nikdy nenarazí na syntaxi, vlastnost ani pojem, které hra ještě nevysvětlila.
3. **Nic navíc.** Nepřidávej prvky, texty, efekty ani detaily, které nejsou v konceptu a neovlivňují výsledek. Když podle tebe něco chybí, navrhni to a počkej na souhlas.
4. **Koncept je zdroj pravdy.** Každou odchylku hry od konceptu hned propiš do konceptu a ve shrnutí pro učitele řekni, co se změnilo.
5. **Kód, který žák vidí, odpovídá tomu, co se učí v hodinách** (kap. 6).
6. **Kontroluje se výsledek, ne zápis** (kap. 9).
7. **Čeština bez chyb a žák oslovený genderově neutrálně** (kap. 5).

## 3. Herní smyčka mise

Každá mise má tři kroky. Žák je vidí jako lištu nad pracovní plochou: **Tipni si → Zkus → Oprav**.

1. **Tipni si.** Postava pošle do chatu zprávu s problémem a v pracovním panelu (kap. 7) je anketa se třemi možnostmi. Každá možnost má malý obrázek výsledku. Ostatní postavy hlasují, žák taky. Špatný tip nevadí. Po tipu vysvětlovač řekne správnou odpověď jednou nebo dvěma větami.
   - Obrázky v anketě musí odpovídat skutečnému chování. Ověř je proti vykreslení.
2. **Zkus.** Žák kliká na čipy s hodnotami a náhled se mění hned. Pod vybranou hodnotou je krátká poznámka, co dělá. Nic se nedá rozbít.
3. **Oprav.** Žák píše kód do zvýrazněného místa. Okolní kód je vidět, ale je zamčený. Hra průběžně ukazuje „Sedí X z Y“.
   - V prvních misích editor napovídá hodnoty po dvojtečce, později už ne.

K tomu patří:

- **Nápovědy** ve třech stupních: postrčení, pak název vlastnosti, pak hotové řešení.
- **Pasti.** Hra pozná typické chybné představy a odpoví jednou konkrétní větou: proč to nefunguje a co místo toho. Příklad: `text-align` hýbe jen textem, vodorovně ve sloupci zarovnává `align-items`.
- **Po splnění** přijde reakce postavy a karta do taháku. Karta obsahuje:
  - vlastnost a roli prvku (u flexu rodič, nebo dítě),
  - český překlad,
  - krátkou ukázku kódu,
  - „Kde to potkáš“ (běžný web),
  - „Na svém webu“ (jeden konkrétní úkon do vlastního projektu žáka).
- **Těžší verze**: totéž bez pomocných obrysů cíle.
- **Finále** složí všechno do jedné stránky po částech (pruzích) a každá část se kontroluje zvlášť. Obrysy cíle se ukážou až po první neúspěšné kontrole, v těžší verzi vůbec ne.

## 4. Obsah a příběh

- Téma má být patnáctiletým blízké a nesmí být trapné. Žádný slang na sílu.
  *FlexFix:* studentský festival, žák je v crew, která dělá jeho web.
- Malá parta postav s pevnými jmény, rolemi a rodem. Jedna postava vysvětluje (Kuba), ostatní přinášejí problémy. Píšou krátce, jako v chatu.
- Tempo dává odpočet dní a odměny za kapitoly (pásky). Žádné body za rychlost.
- Kapitola má 3–5 misí a vejde se do jedné vyučovací hodiny.
- Nejdřív lidská slova, odborné názvy až nakonec.
  *FlexFix:* „směr řady“ a „napříč“ místo hlavní a vedlejší osy.
- Koncept obsahuje plán hodin a to, jak se naučené přenese do vlastního projektu žáka (web About me).

## 5. Jazyk a texty

- **Krátce.** Zpráva postavy má nejvýš 2 věty, zadání 1 větu a vysvětlení 1–2 věty. Při zkracování nesmí zmizet nic, co úkol potřebuje.
- Nad pracovní plochou je vždy jedna věta „co teď“, třeba: „Hlasuj v anketě, co se stane. Špatný tip nevadí.“
- **Žáka oslovuj genderově neutrálně**: rozkazovací způsob, přítomný nebo budoucí čas („Dej obsah doprostřed.“, „Máš to.“). Nikdy ne „udělal jsi“ ani „udělala jsi“. Postavy mají pevný rod a mluví podle něj.
- Hlídej shodu podmětu s přísudkem (*logo a menu stála*), skloňování, čárky a české uvozovky „…“.
- Kód a názvy vlastností v textu piš vždy jako `kód`.
- Po každé větší úpravě udělej samostatnou jazykovou korekturu všech textů hry.

## 6. Kód, který žák vidí

Tohle se učí v hodinách. Platí to i pro zamčený kód, který žák jen čte.

- CSS začíná resetem:
  ```css
  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }
  ```
- Kostra je sémantická: `header`, `section` a `footer`. V každém z nich je `.container` (`max-width`, `margin: 0 auto` a padding po stranách).
- Navigace je `nav` s odkazy `a` přímo uvnitř, bez `ul` a `li`. Každý odkaz má smysluplné `href`.
- **Obrázky nikdy nejsou zdeformované**: pevný rozměr a `object-fit: cover`, nebo zachovaný poměr stran.
- Třídy jsou česky bez diakritiky a čitelné (`.uvod`, `.karty`, `.tlacitko`). Zavedené názvy jako `.container` zůstávají.
- Jedna deklarace na řádek. Žádné zkratky, které se ještě neučily, a žádné hacky.
- **Pomůcky v náhledu musí odpovídat kódu.** Když má `header` `padding: 24px 0`, šrafuje se nahoře a dole, ne po stranách. Legenda říká, komu padding patří. Šrafy jsou vidět na světlém i tmavém pozadí.

## 7. Obrazovka a UX

- Na počítači má obrazovka tři sloupce: **chat | pracovní panel | náhled**. Náhled je nejvýraznější: má rámeček okna prohlížeče a na Full HD je zvětšený.
- **Pracovní panel** ukazuje jen to, na čem se právě pracuje: v kroku Tipni si anketu, v kroku Zkus čipy, v kroku Oprav kód. **Kód žák uvidí až ve chvíli, kdy do něj může psát.** Chat nese příběh, zadání, nápovědy a reakce.
  *Proč:* anketa schovaná dole v chatu a zamčený editor uprostřed obrazovky žáky mátly. Hledali, kde se hlasuje, a klikali do editoru, který ještě nešel použít.
  - Když Zkus potřebuje ukázat, jak se mění kód (HTML: značka obalí text), patří do karty Zkus malý výřez kódu, ne celý editor.
- **Lišta mise** nahoře ukazuje:
  - název mise,
  - kroky Tipni si, Zkus a Oprav (hotový krok má ✓, aktuální je zvýrazněný),
  - větu „co teď“.
- **Vizuální hierarchie:**
  - Na obrazovce je jedno hlavní tlačítko a vypadá vždy stejně: akcentní barva a šipka →.
  - Panel, ve kterém se právě pracuje, je zvýrazněný.
  - Mapa misí a vedlejší ovládání jsou tiché.
- **Vizuální jazyk ovládání** drž ve všech hrách stejný, pokud učitel neřekne jinak: papírové pozadí, černé obrysy 2 px, tvrdé stíny bez rozmazání, písma a barvy stavů (správně zelená, chyba červená).
- **Každá hra má vlastní barevnou paletu.**
  - Vychází z tématu a liší se od palet ostatních her.
  - Platí pro celou hru: hlavní tlačítko, aktuální krok, zvýraznění v editoru i web v náhledu.
  - Paleta má jednu akcentní barvu pro hlavní akci a k ní barvy webu v náhledu (tmavá, doplňková, pozadí).
  - Akcent nesmí být zelený ani červený, ty znamenají správně a chyba.
  - Text má na všech barvách palety kontrast aspoň 4,5 : 1.
  - Paletu nejdřív schválí učitel na ukázce nasazené ve hře. Potom ji zapiš do konceptu.
  - Použité palety:
    - FlexFix ŠUM: růžová `#FF4FA3`, modrá `#1F5FD1`, černá `#161616`.
    - Útulek Pelech („Piškot“): oranžová `#FFA62B`, petrolejová `#14505C`, žlutá `#FFC857`, krémová `#FFFBF3`.
    - Bublina („Taro“): taro `#BCA4F7`, lilek `#35214F`, broskvová `#FFC3A6`, mléčná `#FBF6EF`.
    - Trefa („Tělocvična“): azurová `#4CC9F0`, námořnická `#14213D`, citronová `#F5E05A`, ledová `#F4F7FB`.
    - Lyžák („Sjezdovka“): ledová modrofialová `#8C9EFF`, smrková `#163832`, sluneční `#FFD23F`, sněhová `#F6F8FC`.
- **Kód** má dvě záložky: CSS a HTML. HTML je sbalitelný strom s visatým odsazením, čitelný i v úzkém sloupci. U bloků jsou štítky rolí (třeba rodič, dítě).
- **Pomůcky v náhledu**: čárkované obrysy cíle (kam má prvek dojet), stav „Sedí X z Y“ a vizualizace podle tématu (FlexFix: osy flexu, šrafovaný padding).
- **Chat:**
  - Nová mise začíná nahoře.
  - Když přibydou zprávy, chat se posune k první nové, ne na úplný konec.
  - Když žák kliká v kartě, kterou právě používá, chat neposkakuje.
- Náhled se sám posune ke sledovaným prvkům a počítá s jejich současnou i cílovou polohou.
- Postup se ukládá v prohlížeči.
- **Začít znovu** nabízí dvě volby: jen tuhle misi, nebo celou hru (smaže postup).
- Mapa misí dovolí skočit na kteroukoli misi.
- **Taháček** sbírá karty z misí a jde vytisknout.
- Žádné `alert`, `confirm` ani `prompt`. Potvrzuje se ve vlastním okně hry.

## 8. Responzivita

- Hra má tři režimy:
  - **počítač** (≥ 1181 px): tři sloupce,
  - **tablet** (≤ 1180 px): vlevo jeden panel s přepínačem Chat / pracovní panel, vpravo náhled,
  - **mobil** (≤ 899 px): náhled přilepený nahoře, přepínač dole.
- Druhé tlačítko přepínače se jmenuje podle kroku: Anketa, Zkus, Kód. Mise začíná v pracovním panelu a nahoře v něm je zadání mise, protože chat není vidět.
- Na mobilu se při psaní náhled zmenší, aby nad klávesnicí zbylo místo (`:has(textarea:focus)`). Klik na ovládání nesmí vzít editoru fokus a rozhodit rozložení.
- **Responzivní pravidla piš na konec stylů.** Jinak je přebijí základní pravidla. Tahle chyba už se stala.
- Přepínač šířky náhledu (Počítač/Mobil) se objeví, až když to v misi dává smysl.

## 9. Kontrola řešení

- **CSS:** vykresli stránku žáka a cílovou stránku (stejné HTML, cílové CSS) ve skrytých hostitelích přes Shadow DOM. Porovnej `getBoundingClientRect` sledovaných prvků s tolerancí 2 px. Když je zapnutý mobilní náhled, porovnávej i v mobilní šířce.
- **HTML:** kontroluj strukturu DOM: selektory, vnoření a atributy.
- **JavaScript:** spusť kód žáka odděleně (sandbox iframe nebo Web Worker) s časovým limitem proti nekonečné smyčce. Pak porovnej výstup nebo stav DOM na připravených testovacích případech.
- Text kódu čti jen kvůli pastem a nápovědám, nikdy jako hlavní kontrolu.
- **Kód mise obsahuje jen deklarace platné v té misi.** Budoucí mise nesmí prosakovat do současné. Tahle chyba už se stala.

## 10. Technika

- Celá hra je jeden soubor `index.html` s HTML, CSS i JS. Žádné sestavování, žádné knihovny. Musí fungovat otevřená přes `file://` i jako publikovaná stránka.
- Uvnitř `<script>` nepiš `</body>`, `</head>` ani `</svg>`, piš `<\/body>`, `<\/head>` a `<\/svg>`. Pro JavaScript je to totéž, ale Live Server před tyhle značky vkládá vlastní skript a hru by rozbil.
- Jediná externí závislost smí být písmo, vždy s fallbackem. Výchozí písma:
  - IBM Plex Sans (písmo školy),
  - IBM Plex Mono na kód,
  - jedno výrazné písmo na nadpisy podle tématu (FlexFix: Bricolage Grotesque).
- **Obsah jsou data, engine je zvlášť.** Mise i pravidla CSS jsou pole objektů. Engine neobsahuje text žádné konkrétní mise.
- `localStorage` vždy v `try/catch`. Hra musí jít hrát i bez něj.
- **Přístupnost:**
  - skutečná tlačítka (`button`),
  - `aria-label` u ikon,
  - `aria-current` u aktivního kroku,
  - okna se zavírají Escapem a vracejí fokus,
  - `prefers-reduced-motion`,
  - dostatečný kontrast.
  
  Pozor i na text pro čtečky: „Mise 02Menu“ bez mezery je chyba.
- Identifikátory v enginu piš česky bez diakritiky a konzistentně.

### Struktura složky

```
minihry/
├── CLAUDE.md            ← tento soubor
├── index.html           ← rozcestník (kap. 14)
├── sestav_dist.sh       ← sestaví _dist/ pro nasazení
├── _dist/               ← jen web na FTP: rozcestník a index.html her (generuje se, ručně se needituje)
└── tema/                ← složka se jmenuje podle tématu: html, css, flex, selektory, responzivita
    ├── index.html       ← celá hra
    ├── koncept.md       ← zdroj pravdy (kap. 11)
    └── testy/           ← Playwright skripty a snímky
```

Hry jsou tutoriály k jednotlivým tématům, proto se složka jmenuje podle tématu, ne podle příběhu hry. Zatím jsou to `html` (Útulek Pelech), `css` (Bublina), `flex` (FlexFix ŠUM), `selektory` (Trefa) a `responzivita` (Lyžák).

**Nasazení:** na FTP se nahrává jen obsah složky `_dist/`. Sestaví ji `bash sestav_dist.sh`: zkopíruje rozcestník a složky her bez `testy/`, konceptů a dalších `.md`. Spusť ho po každé změně hry nebo rozcestníku, ve stejném kroku. Složku `_dist/` nikdy needituj ručně, skript ji pokaždé smaže a postaví znovu.

### Doporučený datový model mise

```js
{
  id: 8, nazev: 'Střed úvodu', kdo: 'B',            // kdo posílá zprávu
  zprava: 'Datum a tlačítko Vstupenky přesně doprostřed úvodu.',
  ukol: 'Dej obsah úvodu doprostřed i vodorovně.',
  anketa: {
    otazka: 'Úvod je sloupec. Co v něm udělá `align-items: center`?',
    volby: [{ t: 'Posune obsah doprostřed zleva doprava', pic: 'm8a' } /* … */],
    ok: 0, hlasy: { B: 0, O: 2, T: 1 }, vysvetleni: '…'
  },
  zkus: [{ popis: '.uvod .container { align-items: … }',
           volby: [{ t: 'center', css: '…', pozn: 'Děti doprostřed.' } /* … */] }],
  napovedy: ['postrčení', 'název vlastnosti', 'řešení'],
  past: deklarace => /* věta pro typickou chybu */ null,
  karta: { vlastnost, role, preklad, kod, kde, doma },
  reakce: { kdo: 'B', t: 'Prodej běží. Díky.' },
  sleduj: ['u-h1', 'u-datum', 'u-tlacitko']          // prvky, které kontrola porovnává
}
```

Pravidla CSS se zapisují jako `{ sel, od, decls: [{ text, m, f }] }`:

- `od` je mise, od které pravidlo existuje.
- Deklarace s `m` píše žák v misi `m`. Před ní deklarace neexistuje, po ní je zamčená.
- Deklarace s `f` píše žák ve finále.

## 11. Postup práce

1. **Zadání.** Ujasni s učitelem:
   - téma (které vlastnosti nebo konstrukce),
   - co žák umí předem a co má umět potom,
   - počet hodin,
   - do jakého vlastního projektu se naučené přenáší.
2. **Koncept** v `koncept.md`, dřív než vznikne první řádek kódu. Obsahuje:
   - cíle,
   - typické chybné představy žáků,
   - příběh a postavy,
   - tabulku misí: číslo | zpráva postavy | co se učí a komu pravidlo patří | kde to potkáš | kdy je hotovo,
   - kapitoly a finále,
   - rozložení obrazovky,
   - plán hodin.
   
   Učitel koncept schválí.
3. **Prototyp**: engine a 2–3 mise. Učitel si je zahraje a připomínkuje.
4. **Celá hra** podle konceptu. Pak projdi návaznosti:
   - každá mise začíná tam, kde skončila předchozí,
   - žádná mise nepoužívá nic nevysvětleného,
   - u každé mise platí test „odeber řešení“.
5. **Testy, snímky, korektura a UX audit** (kap. 12).
6. **Úpravy.** Každou připomínku promítni do hry i do konceptu. Když je připomínka didakticky sporná nebo má víc řešení, navrhni řešení krátce a počkej na souhlas.
7. **Shrnutí pro učitele** česky: co se změnilo ve hře, co v konceptu a co testy ověřily. Technický žargon jen tam, kde to jinak nejde.

## 12. Testy a kontrola kvality

- Testy píš v Playwrightu (Python) s Chromem a ukládej je do složky `testy/`. Velikost okna se zadává proměnnou `VP=ŠxV`. Externí písma v testech blokuj.
- Testuj vždy na **1920×1000, 1180×820 a 390×844**. Horní lištu zkontroluj i na 360 px.
- **Povinné testy:**
  - průchod celou hrou s referenčními řešeními ve všech třech šířkách, včetně finále,
  - chybné odpovědi spustí správnou past a nápovědy jdou po stupních,
  - test „odeber řešení“: výchozí stav každé mise se od cíle viditelně liší,
  - v krocích Tipni si a Zkus není editor vidět; na Full HD jsou bez posouvání vidět všechny volby ankety i hlavní tlačítko,
  - Začít znovu (mise i celá hra), uložení a obnovení postupu,
  - konzole bez chyb.
- **Testy nestačí.** Po každé větší změně nasnímej klíčové stavy a prohlédni je: začátek mise, stav po tipu, Zkus, Oprav a hotovo. Prosakování budoucích deklarací i useknutý nadpis v náhledu odhalily až snímky.
- **UX audit:** na snímku z Full HD musí být do dvou sekund jasné, kde žák je a co má udělat. Hlavní tlačítko nesmí splývat s ostatními prvky.

## 13. Kontrolní seznam před odevzdáním

- [ ] Každá mise má viditelný důvod (test „odeber řešení“).
- [ ] Návaznosti sedí: nic nevysvětleného, nic navíc.
- [ ] Kód pro žáky dodržuje kap. 6.
- [ ] Hra má vlastní paletu schválenou učitelem (kap. 7).
- [ ] Texty jsou krátké a zkorigované, žák je oslovený neutrálně.
- [ ] Obrázky v anketách odpovídají skutečnému chování.
- [ ] Testy prošly ve všech třech šířkách, konzole je čistá, snímky jsou prohlédnuté.
- [ ] Koncept odpovídá hře a změny jsou vypsané ve shrnutí.
- [ ] Rozcestník `index.html` ve složce `minihry/` odpovídá hrám (kap. 14).
- [ ] `bash sestav_dist.sh` proběhl a `_dist/` obsahuje aktuální verze (kap. 10).

## 14. Rozcestník

Ve složce `minihry/` je `index.html`, na kterém jsou odkazy na všechny hry. Je to jediná stránka, kterou žák otevře přes `http://minihry.localhost/`.

- **Aktualizuj ho vždy, když se změní sada her:** přibude hra, hra se přejmenuje nebo přesune, změní se její název, téma nebo pořadí. Dělá se to ve stejném kroku jako změna samotné hry, ne dodatečně.
- Pro každou hru je tam karta s názvem tématu (HTML, CSS, Flexbox), názvem hry a jednou větou, co se žák naučí. Odkaz vede na složku hry (`css/`), ne na `index.html`.
- Pořadí karet je pořadí, ve kterém se hry hrají.
- Rozcestník drží vizuální jazyk ovládání z kap. 7 (papírové pozadí, černé obrysy 2 px, tvrdé stíny). Vlastní paletu nemá, je neutrální, aby nesoupeřil s paletami her.
- Platí i pro něj kap. 5 (krátké texty, česká korektura), kap. 10 (jediný soubor, bez knihoven, `file://`) a přístupnost.
