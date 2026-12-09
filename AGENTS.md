# AGENTS.md – útmutató kódoló ágenseknek

## A projekt röviden

Egyetlen önálló HTML-oldal (`index.html`), amely zászlós, félbehajtható kábelcímkéket nyomtat A4-es címkelapra (30 címke/lap). Nincs build, nincs függőség, nincs backend. A felhasználói felület **magyar nyelvű** – új szöveget is magyarul írj.

## Szerkezet

```
index.html                 – az egész alkalmazás (HTML + CSS + JS egy fájlban)
docs/                      – háttérinformáció (geometria, nyomtatás, ikonok, döntések)
docs/img/                  – referencia: fénykép és szken a címkelapról, képernyőkép
docs/probanyomat.pdf       – kész próbanyomat (körvonalak + TESZT n / hát n)
tools/check.py             – Playwright: képernyőkép + PDF generálás + JS-hibák kiírása
```

## Kötelező szabályok

1. **Egy fájl marad.** Minden CSS/JS az `index.html`-ben. Külső erőforrás csak a Google Fonts stylesheet.
2. **Milliméterben dolgozz.** A lap A4 álló (210 × 297 mm), minden elem `position:absolute` mm-ben. `@page{size:A4 portrait;margin:0}` – ne változtasd.
3. **Az előnézet el van forgatva** (−90°, hogy úgy nézzen ki, mint a fénykép), a nyomtatás **nem** (`@media print` leveszi a transformot). Ha geometriát módosítasz, mindkettőt ellenőrizd.
4. **localStorage kompatibilitás:** a `cableflags` kulcs tárolja az összes mező értékét (id → érték), a `cableflags_def` a mentett geometriai alapértékeket. Meglévő mező-id-t ne nevezz át és ne törölj; új mező kaphat új id-t (az `ids` tömbbe fel kell venni). Ha az alapértéket változtatod, a felhasználónál a régi mentett érték marad – ezt mondd meg neki.
5. **Biztonság:** a felhasználói szöveg előbb `esc()`-en megy át, csak utána kerülnek bele az ikon-SVG-k (`{kod}` csere). Ezt a sorrendet tartsd meg.
6. **Nyomtatás:** a `window.print()` sandboxolt előnézetben némán nem működik; a gomb ezért kiír egy tippet (Ctrl+P, böngészőben megnyitni).
7. Ne tegyél be védjegyes logókat/ikonokat; az ikonok saját, egyszerű 24×24-es stroke SVG-k.

## Fontos belső fogalmak (részletek: docs/cimkelap-geometria.md)

- 15 **pár**: a fényképen 5 sor × 3 oszlop; álló lapon 5 oszlop (`rp` osztás, x) × 3 sor (`cp` osztás, y).
- Pár = **A** címke (zászló a fotón bal-fent, farok felül jobbra) + **B** címke (A 180°-kal elforgatva).
- Zászló = két fél (`h1` a farok felőli, `h2` a másik), vízszintes hajtással; `h2` szövege 180°-kal fordítva.
- Számozás: fotó-olvasási sorrend, páronként A majd B (1–30).
- Kalibrálás: `dx` = fotó szerinti jobbra (lap y+), `dy` = fotó szerinti lefelé (lap x−).

## Mezők (input id-k)

| id | jelentés | alap |
|---|---|---|
| txt | címkeszövegek | minta |
| copies, start | példány/szöveg, kezdő címke | 1, 1 |
| fs, isz, ff, bold | betűméret pt, ikonméret %, betűtípus, félkövér | 12, 170, IBM Plex Sans Condensed, be |
| ol | körvonalak nyomtatása | ki |
| fl, fh | zászló hossza, magassága (mm) | 36, 24 |
| tl, tw | címke teljes hossza, farok szélessége | 83, 9 |
| rp, cp | sor- és oszlopköz (osztás) | 40, 98.8 |
| mx, my | bal / felső margó (álló lapon) | 7.2, 7.9 |
| dx, dy | nyomtató-eltolás | 0, 0 |
| pad | belső margó | 1 |

A geometriai alapértékeket a felhasználó próbanyomattal jóváhagyta – indok nélkül ne módosítsd.

## Ellenőrzés változtatás után

```bash
pip install playwright && playwright install chromium
python tools/check.py          # képernyőkép + PDF a /tmp-be, JS-hibák kiírása
```

Nézd meg a képernyőképet (előnézet) és a PDF-et (nyomtatási kép, 1 oldal, A4 álló). Ha a geometria vagy a nyomtatási kép változott, generáld újra a `docs/probanyomat.pdf`-et (`python tools/check.py --update-docs`).
