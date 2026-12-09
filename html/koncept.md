# Útulek Pelech – koncept webové hry o HTML značkách

1. 12. 2026 · návrh ke schválení

## Shrnutí

Útulek Pelech je hra v prohlížeči na čtyři vyučovací hodiny a první díl série miniher. Žák pomáhá smyšlenému psímu útulku: dostane web, který je jen jedna šmouha textu, a za 15 misí z něj značku po značce postaví přehlednou stránku. Po každé kapitole ji zkontroluje validátorem a ve finále ji postaví znovu.

- **Pro koho:** 1. ročník SŠ, 15 let. Žáci HTML ještě neviděli, hra proto vysvětlí i značku, atribut a vnoření.
- **Délka:** 3 kapitoly a finále, každá část na jednu hodinu (asi 25 minut hry, zbytek práce na webu About me).
- **CSS se neučí.** Vzhled je hotový a skrytý. Žák píše jen HTML.
- **Co žák na konci umí:** použije `h1`–`h6`, `p`, `strong`, `em`, `span`, `img`, `a`, `ul`, `ol`, `li`, `table`, `tr`, `th`, `td`, `div`, `header`, `nav`, `main`, `section`, `article` a `footer`.

## Výukové cíle

Hra staví na jedné myšlence: značka neříká, jak má text vypadat, ale co to je.

Po hře žák:

1. napíše otevírací a zavírací značku a ví, které prvky zavírací značku nemají,
2. doplní atribut (`class`, `src`, `alt`, `href`),
3. správně vnoří prvky do sebe a značky nekříží,
4. vybere značku podle významu obsahu (nadpis, odstavec, seznam, tabulka),
5. poskládá kostru stránky z `header`, `main`, `section` a `footer` s `div class="container"` uvnitř pruhů,
6. ví, že stránku čte i čtečka a vyhledávač, a proč jim na značkách záleží,
7. zkontroluje stránku validátorem: najde řádek z hlášky, opraví chyby od první a ověří výsledek.

## Typické chybné představy

| Představa žáka | Co hra odpoví |
| --- | --- |
| Enter v kódu udělá nový řádek na stránce | „Enter prohlížeč nevidí. Nový odstavec udělá `<p>`.“ |
| `h1`–`h6` slouží k volbě velikosti písma | „Číslo říká úroveň nadpisu, ne velikost. Pod `h2` patří `h3`.“ |
| `strong` a `em` jsou totéž | „`strong` je pro důležité, `em` pro slovo, které zdůrazníš hlasem.“ |
| Zavírací značka se může vynechat | „Chybí `</p>`. Prohlížeč si ji domyslí, ale často jinam, než chceš.“ |
| Značky se mohou křížit | „Značky se zavírají v opačném pořadí, než se otevřely.“ |
| `img` potřebuje `</img>` | „`img` nemá obsah, proto se nezavírá.“ |
| `alt` je popisek pod obrázkem | „`alt` se ukáže, když se fotka nenačte, a čte ho čtečka.“ |
| `src` a `href` jsou zaměnitelné | „Obrázek má `src`, odkaz má `href`.“ |
| Text stačí dát přímo do `ul` | „Každá položka seznamu patří do `li`.“ |
| Do `ol` se čísla píšou ručně | „Čísla doplní `ol`. Ta svoje smaž.“ |
| Tabulka se píše po sloupcích | „`tr` je řádek. Buňky v něm jdou zleva doprava.“ |
| `header` je nadpis | „Nadpis je `h1`. `header` je celý horní pruh.“ |
| Každý odkaz patří do `nav` | „`nav` je jen pro menu.“ |

## Příběh a svět

Žák je v útulku nová posila, která umí s počítačem. Za 15 dní je den otevřených dveří a web musí do té doby pochopit i cizí člověk.

- **Hanka** – vede útulek. Píše krátce a věcně.
- **Dan** – venčí a fotí. Suchý humor, občas něco pokazí.
- **Eliška** – grafička. Vzhled webu má hotový a čeká na správné značky.
- **Filip** – dřív dělal weby. Vysvětluje a dává nápovědy.

Psi: Bruno, Líza a Ben.

- Příběh se vypráví jen ve skupinovém chatu útulku.
- **Odměny:** za každou kapitolu psí známka na obojek (anglicky *tag*), po finále zlatá.
- **Tón:** normální čeština, žádný slang ani emoji, žádné dojímání nad opuštěnými psy.

## Jak se učí to, co není vidět

`span`, `div`, `header` nebo `section` samy o sobě stránku téměř nezmění. Hra proto ukazuje dvě věci:

1. **Eliščin vzhled.** Hotové CSS se chytí, jakmile je v HTML správná značka (hlavička se obarví, obsah se vycentruje, psi se složí do karet). Filip k tomu řekne: „Vzhled dělá Eliščin styl. Značka říká, co to je.“
2. **Pohled „Co vidí čtečka“.** Přepínač nad náhledem ukáže stránku jako seznam: oblasti, nadpisy podle úrovní, počet odstavců, odkazy, obrázky s popisem, seznamy a tabulky. Chybějící značka je v něm hned znát, třeba „obrázek bez popisu“.

Náhled má i přepínač **Ukaž značky**: nakreslí obrysy prvků se štítky (`header`, `div`, `p`).

## Kroky mise

Stejně jako ve FlexFixu: **Tipni si → Zkus → Oprav**, potom karta do taháku.

1. **Tipni si:** anketa se třemi obrázky výsledku, hlasují i postavy.
2. **Zkus:** čipy mění značku nebo atribut u zvýrazněného textu, náhled se mění hned. Pod čipy je výřez kódu, který se mění s nimi; celý `index.html` žák uvidí až v kroku Oprav.
3. **Oprav:** žák píše značky do zvýrazněných míst. Text je předepsaný. Když se obaluje větší blok, jsou místa dvě: před ním (otevírací značka) a za ním (zavírací).

Karta obsahuje: značku, jestli je párová a kam patří, český překlad, ukázku, „Kde to potkáš“ a „Na svém webu“.

### Ukázka: mise 3

- **Zpráva (Dan):** „Napsal jsem o Brunovi tři odstavce. Na webu je z toho jeden špalek.“
- **Tipni si:** „V kódu je každá věta na vlastním řádku. Co ukáže prohlížeč?“ A) tři řádky pod sebou, B) jeden souvislý blok textu, C) nic. Správně B.
- **Zkus:** obal prvního kusu textu: žádný / `<p>`.
- **Oprav:** „Udělej z textu o Brunovi tři odstavce.“
- **Nápovědy:** 1) „Která značka říká: tohle je odstavec?“ 2) „Značka se jmenuje `p`.“ 3) hotové řešení.
- **Karta:** `<p>`, párová, „odstavec“. Na svém webu: rozděl text o sobě do odstavců.

## Mise

Kapitoly: **Text** (1–5), **Obsah** (6–10), **Stavba stránky** (11–15).

| # | Den a zpráva v chatu | Co se učí a kam to patří | Kde to potkáš | Hotovo, když |
| --- | --- | --- | --- | --- |
| 1 | Den 15 · Hanka: „Web je jedna šmouha textu a nikdo nepozná, kde je nadpis.“ | značka, otevírací a zavírací; `h1`, na stránce jeden | hlavní nadpis stránky | název útulku je v `h1` |
| 2 | Den 14 · Eliška: „Pod nadpisem se všechno slévá. Potřebuju podnadpisy.“ | `h2` a `h3` jako úrovně; `h4`–`h6` v kroku Zkus | články, Wikipedie | „Naši psi“ je `h2` a „Bruno“ je `h3` |
| 3 | Den 13 · Dan: „Napsal jsem o Brunovi tři odstavce. Na webu je z toho jeden špalek.“ | `p`; prohlížeč nevidí Enter | každý delší text | text je ve třech `p` |
| 4 | Den 12 · Hanka: „Lidi krmí psy přes plot. Zákaz nesmí nikdo přehlédnout a slovo „nikdy“ chci s důrazem.“ | `strong` a `em` uvnitř `p`; vnoření bez křížení | varování, pravidla | celá věta je v `strong` a „nikdy“ v `em` (tečka smí být i mimo `strong`) |
| 5 | Den 11 · Dan: „Připsal jsem Brunovi rezervaci, jenže si toho nikdo nevšimne.“ | `span` uvnitř textu; atribut `class` jako jmenovka pro styl | štítky „novinka“, ceny | slovo „Rezervace“ je v `span class="stitek"` a svítí jako štítek |
| 6 | Den 10 · Dan: „Nafotil jsem Bruna. Na webu po něm není ani chlup.“ | `img` bez zavírací značky; `src` a `alt` | všechny fotky na webu | fotka se zobrazí a má popis |
| 7 | Den 9 · Eliška: „Lidi se ptají na adopci. Stránku o ní máme, jen se na ni nedá kliknout.“ | `a` a `href` | odkazy a menu | „Jak adoptovat“ vede na `adopce.html` |
| 8 | Den 8 · Hanka: „Lidi chodí venčit v sandálech a bez občanky. Udělej z toho přehledný seznam.“ | `ul` a v něm `li` | nákupní seznam, výbava | každá věc je vlastní `li` v `ul` |
| 9 | Den 7 · Eliška: „Adopce má čtyři kroky a lidi je dělají na přeskáčku.“ | `ol` a `li`; záleží na pořadí | návody, recepty, žebříčky | čtyři kroky jsou v `ol` a čísla se doplní sama |
| 10 | Den 6 · Hanka: „Otevírací doba v jedné větě nikomu nic neříká. Chci tabulku.“ | `table`, `tr`, `th`, `td` | rozvrh, ceník, výsledky | první řádek má `th`, další řádky `td` |
| 11 | Den 5 · Eliška: „Horní pruh s menu mám nakreslený. Web ale neví, co do něj patří.“ | `header` a v něm `nav` s odkazy přímo uvnitř | vršek každého webu | logo a menu jsou v `header`, odkazy v `nav` |
| 12 | Den 4 · Hanka: „Web je jedna dlouhá nudle. Odděl úvod, psy, venčení a otevírací dobu.“ | `main` (jeden) a v něm `section`, každá s nadpisem | části úvodní stránky | čtyři `section` uvnitř `main` |
| 13 | Den 3 · Eliška: „Na velkém monitoru utíká text od kraje ke kraji.“ | `div class="container"`: obal bez významu | skoro každý web | `header` i každá `section` mají `.container` a obsah je uprostřed |
| 14 | Den 2 · Dan: „Lidi si pletou, která fotka a jméno patří k sobě.“ | `article`: samostatný celek s vlastním nadpisem | zprávy, příspěvky, karty | každý pes je ve svém `article` a má kartu |
| 15 | Den 1 · Hanka: „Dole chybí kontakt. Bez něj se nám nikdo neozve.“ | `footer` s `.container` za `main` | spodek každého webu | kontakt a odkazy jsou v `footer` |

Každá mise začíná ve stavu, ve kterém skončila předchozí. Nové texty, které v příběhu přibydou, hra doplní už označené známými značkami.

- **Líza a Ben** přibývají na stránce v kole K2 (Dan: „Přidal jsem Lízu a Bena.“), ne až v misi 14. Jsou hned s nadpisem, fotkou a odstavcem, aby jejich fotky měly co kazit.
- **Čtyři části místo tří:** v misi 12 jsou `section` úvod, psi, venčení a adopce a otevírací doba, protože finále počítá s úvodem jako samostatným pruhem.
- **Mise 13 má 10 míst na psaní** (nahoře a dole v hlavičce a ve čtyřech částech) a mise 14 jich má 6. Mise 12 má 5. Zbytek stránky je sbalený a popsaný.
- **Zkus u struktury:** u `div` a `section` čipy ukážou, že bez významu se na stránce nic nezmění. Vzhled se chytí až na správnou značku.
- **Tečky a čárky** se při porovnání řešení ignorují, takže tečka za `</strong>` nevadí.
- **Co přibude v kole, zůstává:** `strong` a `em` u „dlouhé procházky“ z K1 jsou na webu ve všech dalších misích i ve finále. Po kole nebo misi hra vždy pokračuje se vzorovou verzí, i když žák zvolí jiné platné řešení.

## Kontrola validátorem

Na konci každé kapitoly je krátké kolo: Dan nebo Hanka pošlou web s chybami a žák je opraví podle hlášek. Stránka přitom často vypadá skoro dobře, a to je pointa.

**Průběh kola:**

1. Žák zmáčkne **Zvalidovat**.
2. Náhled se přepne na pohled **Validátor**: anglická hláška jako u W3C, číslo řádku a pod tím jedna česká věta.
3. Editor ukáže `index.html` s čísly řádků. Upravovat jde jen část s chybami, zbytek je zamčený. Klik na hlášku skočí na řádek.
4. Žák opraví první chybu a validuje znovu. Hotovo je, když validátor nehlásí nic.

Místo kroků Tipni si, Zkus a Oprav ukazuje lišta počet hlášek („Validátor hlásí 11 chyb“). Jedna chyba v kódu může vyvolat víc hlášek: v K1 je jich nejdřív 11, po opravě neuzavřeného `strong` jen 3. Nápovědy mají tři stupně jako v misích. Kola jsou v mapě misí (K1–K3), takže na ně učitel může skočit. Známku za kapitolu žák dostane až po kole.

| Kolo | Zpráva v chatu | Chyby | Co se žák naučí |
| --- | --- | --- | --- |
| K1 po misi 5 | Dan: „Něco jsem upravoval a půlka webu ztučněla. Zkus validátor.“ | neuzavřený `strong`, překřížené `strong` a `em`, `h2` zavřené jako `h3` | číst řádek a hlášku, opravovat od první chyby |
| K2 po misi 10 | Dan: „Přidal jsem fotky a seznam. Vypadá to dobře, ale Eliška říká, že jsou tam chyby.“ | `img` bez `alt` (Bruno), překlep `scr` místo `src` (Líza), `p` přímo v `ul` | chyba nemusí být na stránce vidět |
| K3 po misi 15 | Hanka: „Zítra otevíráme a web má být bez chyb. Projeď ho validátorem.“ | druhý `main`, `</div>` navíc, nadpis mimo svou `section` (varování „Section lacks heading“) | rozdíl mezi chybou (error) a varováním (warning) |

Po K1 přibude do taháku karta „Validátor“: jak ho otevřít, jak číst hlášku a čím začít.

**Co validátor nehlásí:** zavírací `</p>`, `</li>`, `</td>` a `</tr>` HTML dovoluje vynechat, takže na ně validátor neupozorní. Hra je ale v misích vyžaduje. Karta to říká jednou větou.

**Kontrola ve hře je zjednodušená.** Je to vlastní kontrola uvnitř hry, ne služba W3C. Hlášky K1 a 24 typických žákovských chyb v něm jsou ověřené proti validator.w3.org (1. 12. 2026). **Hlášky K2 a K3 ještě ověřené nejsou**, protože validator.w3.org po sérii dotazů odmítal další požadavky. Znění a pořadí jsou napsané podle toho, jak validátor tyto chyby hlásí. Ověří je skript `testy/over_w3c.py`.

**Kdy kolo projde:** validátor nehlásí nic (chyby ani varování), všechen text zůstal a nezmizela žádná značka. Kde přesně `strong` nebo `em` skončí, je jedno. Fotka musí mít neprázdný `alt`. Když něco zmizí nebo přibude, Filip řekne, na kterém řádku.

**Varování** (K3) se ukazuje žlutě a zní „Warning“. Chyba je červená a zní „Error“. V liště se počítají zvlášť: „Validátor hlásí 2 chyby a 1 varování“.

**Skutečný validátor** přijde na konci finále: žák zkopíruje celý dokument, otevře validator.w3.org (Validate by Direct Input), vloží ho a výsledek přidá ke snímku, který odevzdává. Potřebuje internet a hra tento krok neověřuje.

## Finále: den otevřených dveří

Den 0 · Dan: „Lidi, omylem jsem na web nahrál starý soubor. Zbyl jen holý text.“ Hanka: „Brány otvíráme v 16:00. Zvládneš to postavit znovu?“ Filip: „Odkazy a obrázky jsou hotové. Jdi pruh po pruhu a dopiš značky.“

Žák dostane holý text a doplňuje značky po pruzích. Každý pruh se kontroluje zvlášť a po splnění se zamkne. **Odkazy `a` a obrázky `img` jsou v textu už napsané**, protože adresy souborů si žák pamatovat nemůže a psát je naučily mise 6 a 7. Opakující se části jsou předvyplněné, aby se finále vešlo do hodiny.

| Pruh | Co žák píše | Předvyplněno | Mise |
| --- | --- | --- | --- |
| 1 Hlavička | `header`, `div class="container"`, `nav` | logo a tři odkazy | 7, 11, 13 |
| 2 Úvod | začátek `main`, `section`, `div class="container"`, `h1`, dva `p`, `strong`, `em` | odkaz „Jak adoptovat“ | 1, 3, 4, 12, 13 |
| 3 Psi | `section`, `div class="container"`, `h2`, Bruno v `article`, `h3`, `span`, tři `p` | fotka Bruna, `strong` a `em` u „dlouhé procházky“, Líza a Ben hotoví | 2, 5, 12–14 |
| 4 Venčení a adopce | `section`, `div class="container"`, dva `h2`, `ol` s `li` | seznam věcí s sebou | 8, 9, 12, 13 |
| 5 Otevírací doba | `section`, `div class="container"`, `h2`, `table`, `tr`, `th`, `td`, konec `main` | řádek „sobota“ | 10, 12, 13 |
| 6 Patička | `footer`, `div class="container"`, `p` | dva odkazy | 13, 15 |

- `main` se otevírá v pruhu 2 a zavírá v pruhu 5. V pruzích mezi tím hra `</main>` sama doplní, aby stránka byla pro kontrolu úplná. Žák ji nevidí.
- **Obrysy cíle** se ukážou po první neúspěšné kontrole (tlačítko **Zkontrolovat pruh**), v těžší verzi vůbec. Pruh se uzná i sám, jakmile sedí.
- **Hvězdy ve finále:** 3 bez nápovědy, 2 s nejvýš třemi nápovědami za celé finále, jinak 1.
- Po šestém pruhu hra web zkontroluje ve hře a v okně ukáže výsledek („bez chyb a bez varování“), zlatou známku, jméno a celý `index.html` ke zkopírování. Kopie je celý dokument včetně `<!DOCTYPE html>`, `lang`, `head` s `meta charset` a `title`, aby prošla i skutečným validátorem. Okno odkazuje na validator.w3.org. Hodí se i jako vstup pro další díl o CSS.

## Zpětná vazba a hodnocení

- **Kontroluje se struktura stránky:** které prvky existují, co je v čem vnořené a jaké mají atributy. Nezáleží na odsazení, pořadí atributů ani typu uvozovek. Popis v `alt` smí být vlastní, ale ne prázdný.
- **Zápis se kontroluje navíc u zavírání:** chybějící nebo překřížená zavírací značka neprojde, i když si ji prohlížeč domyslí. Když prvky sedí a chyba je jen v zápisu, místo „Sedí X z Y“ svítí „Zkontroluj zápis“.
- **Sedí X z Y** a čárkované obrysy cíle v náhledu. Ve finále se obrysy ukážou po první neúspěšné kontrole. Těžší verze je nemá vůbec.
- **Nápovědy ve třech stupních:** postrčení, název značky, hotové řešení.
- **Hvězdy:** 3 bez nápovědy, 2 s jednou, 1 s více. Finále se počítá za celé dohromady (viz výše).
- **Překlepy:** „Značku `<strog>` HTML nezná. Nemyslíš `<strong>`?“

## Rozložení obrazovky

```text
Mapa misí: 01–15 a F
Lišta mise: Mise 03 Odstavce · ① Tipni si — ② Zkus — ③ Oprav · věta „co teď“
+------------------+----------------------+----------------------------------+
| Chat útulku      | Pracovní panel       | Náhled v rámečku prohlížeče      |
| zprávy, zadání,  | Tipni si: anketa     | Stránka / Čtečka / Validátor,    |
| nápovědy,        | Zkus: čipy a výřez   | Ukaž značky, „Sedí X z Y“        |
| reakce           | kódu                 |                                  |
|                  | Oprav: index.html,   |                                  |
|                  | žák píše do zvýraz-  |                                  |
|                  | něných míst          |                                  |
+------------------+----------------------+----------------------------------+
```

- Vizuální jazyk ovládání je stejný jako ve FlexFixu: papírové pozadí, černé obrysy 2 px, tvrdé stíny, stejná písma a barvy stavů.
- **Paleta „Piškot“** (schválená, vlastní jen pro tuhle hru):

  | Barva | Kde |
  | --- | --- |
  | oranžová `#FFA62B` | hlavní tlačítko, aktuální krok, plakát, zvýraznění v editoru (na tmavém světlejší `#FFD08A`) |
  | petrolejová `#14505C` | hlavička a nadpisy webu, známka za 3. kapitolu |
  | žlutá `#FFC857` | menu a štítky na webu |
  | krémová `#FFFBF3` | pozadí webu |

  Za 1. kapitolu je známka zelená, za 2. modrá.
- Tablet a mobil se chovají podle constitution (přepínač Chat / Anketa, Chat / Zkus, nebo Chat / Kód podle kroku; na mobilu náhled nahoře). V kontrolních kolech a ve finále je pracovním panelem rovnou kód.
- **Editor napovídá** názvy značek po `<` v kapitolách Text a Obsah, ve Stavbě stránky už ne.
- **Na mobilu a tabletu** jsou nad klávesnicí tlačítka `<`, `/` a `>`.
- **Pohled Validátor** je dostupný jen v kolech validátoru. Ve finále hra zkontroluje celý web sama v závěrečném okně.
- **Kliknutí na odkaz** v náhledu nikam nevede, jen ukáže, co by se otevřelo („Otevřelo by se: adopce.html“).
- **Obrázky** jsou kreslení psi vložení přímo ve hře. V kódu mají normální cestu (`obrazky/bruno.jpg`), mají pevný rozměr a `object-fit: cover`.
- Mapa misí, taháček k vytištění, Začít znovu a ukládání postupu fungují jako ve FlexFixu.

## Plán hodin a přenos na web About me

| Hodina | Ve hře | Pak na vlastním webu |
| --- | --- | --- |
| 1. | 10 min nástup naživo, kapitola Text a K1 | založit `index.html`: nadpisy, odstavce o sobě, zvýraznění; zvalidovat |
| 2. | 3 min rozcvička, kapitola Obsah a K2 | fotka s `alt`, odkazy mezi stránkami, seznam koníčků, tabulka (třeba týden); zvalidovat |
| 3. | 3 min rozcvička, kapitola Stavba stránky a K3 | na všech stránkách `header`, `nav`, `main`, `section`, `footer` a `.container`; zvalidovat |
| 4. | 3 min rozcvička, finále a validator.w3.org | dokončit web, všechny stránky bez chyb |

Kola validátoru hru prodlouží. Jestli se kapitola vejde do 25 minut, ověří až prototyp ve třídě.

**Kostra souboru:** na nástupu v 1. hodině učitel ukáže hotovou kostru s `<!DOCTYPE html>`, `lang`, `head`, `meta charset` a `title`. Bez ní validátor hlásí chyby.

**Nástup naživo:** dva žáci jsou otevírací a zavírací značka, mezi nimi stojí „obsah“. Další dvojice se postaví dovnitř (vnoření). Pak zkusí dvojice překřížit a třída hledá chybu.

## Odchylky od constitution

- Editor má jen `index.html`, záložka CSS chybí. CSS se v tomto díle neučí.
- Kostra `header`, `section`, `footer` a `.container` na začátku neexistuje, protože ji žák teprve staví.
- Vedle výsledku se kontroluje i zápis zavíracích značek, protože prohlížeč chyby potichu opraví.
- Místo přepínače Počítač / Mobil je přepínač Stránka / Čtečka / Validátor.
- Kola validátoru nemají kroky Tipni si, Zkus a Oprav a některé jejich chyby nejsou na stránce vidět. Důvod k opravě ukazuje validátor.
- Kapitola má 5 misí a k tomu kolo validátoru.
- Ve finále jsou odkazy a obrázky předvyplněné a `</main>` mezi pruhy doplňuje hra sama.
- Hlášky kol K2 a K3 nejsou zatím ověřené proti validator.w3.org (viz Kontrola validátorem).

## Technická realizace

Jeden soubor `html/index.html` bez knihoven, funguje i přes `file://`. Mise jsou data, engine je zvlášť. Žákův HTML kód se vykreslí v Shadow DOM bez spouštění skriptů a obsluh událostí. Postup se ukládá do `localStorage`. Pro testy hra zveřejňuje jen ke čtení svá data a kontroly v `window.__utulek`.

## Rozhodnuto

- `head` a `title` hra neučí, kostru ukáže učitel na nástupu.
- `aside`, `br`, `thead` a `tbody` ve hře nejsou.
- Útulek Pelech a postavy Hanka, Dan, Eliška a Filip zůstávají.

## Další kroky

- [x] schválit seznam misí a postavy
- [x] zkontrolovat kola validátoru
- [x] prototyp: engine, mise 1, 3 a 11 (ověří i neviditelné značky) a kolo K1
- [x] zahrát prototyp a připomínkovat
- [x] celá hra a finále
- [x] testy, snímky, korektura a UX audit (1920×1000, 1180×820, 390×844)
- [ ] ověřit hlášky K2 a K3 proti validator.w3.org (`testy/over_w3c.py`)
- [ ] zahrát celou hru se třídou a upravit podle reakcí
