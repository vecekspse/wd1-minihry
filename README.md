# wd1-minihry

Výukové minihry k webdesignu pro SPŠE a VOŠ Pardubice. Každá hra je jeden soubor `index.html` bez knihoven a funguje i otevřená přímo z disku.

| Pořadí | Téma | Hra | Složka |
| --- | --- | --- | --- |
| 1 | HTML | Útulek Pelech | `html/` |
| 2 | CSS | Bublina | `css/` |
| 3 | Flexbox | FlexFix ŠUM | `flex/` |
| 4 | Selektory | Trefa | `selektory/` |
| 5 | Responzivita | Lyžák | `responzivita/` |

`index.html` v kořeni je rozcestník s odkazy na všechny hry.

## Nasazení

```
bash sestav_dist.sh
```

Skript sestaví složku `_dist/` jen s rozcestníkem a hrami. Na FTP se nahrává její obsah.

## Složky her

- `index.html`: celá hra,
- `koncept.md`: koncept hry,
- `testy/`: testy v Playwrightu (Python). Snímky z testů se do repozitáře nenahrávají.

Pravidla pro tvorbu her jsou v `CLAUDE.md`.
