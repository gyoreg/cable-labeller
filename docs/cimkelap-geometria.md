# A címkelap geometriája

## A címke típusa

Zászlós („F-típusú”) öntapadós kábelcímke, A4-es íven, **30 db/lap**. Gyártó és típusszám nem ismert.

![Fénykép a címkelapról](img/cimkelap-foto.webp)

Egy címke két részből áll:

- **zászló** (kb. 36 × 24 mm) – erre kerül a felirat;
- **farok** (kb. 9 mm széles) – ez tekeredik a kábelre.

Felhelyezés: a farok körbefut a kábelen, a zászló **vízszintesen (a hosszabb éllel párhuzamosan) félbehajtva** önmagára tapad (ragasztós oldal a ragasztós oldalra). Így egy kb. 36 × 12 mm-es, **kétoldalas** zászló lesz.

```
     (fotó szerinti nézet, A címke)
+-------------------+
|  h1: farok felőli |=================== farok (≈ 9 mm)
|...................| <- hajtásvonal
|  h2: fejjel lefelé|
+-------------------+
       36 mm  (zászló magassága 24 mm, fél = 12 mm)
```

A lapon a címkék **párokban**, egymásba fordítva vannak:

- **A**: zászló a fotón bal-fent, farok felül jobbra fut;
- **B**: ugyanez 180°-kal elforgatva (zászló jobb-lent, farok alul balra).

A fotón 5 sor × 3 oszlop pár = 30 címke. A párok között a fotón kb. 15 mm széles szürke (hordozó) sáv látszik.

## Méretek (alapértékek, próbanyomattal jóváhagyva)

| Paraméter | Érték | Megjegyzés |
|---|---|---|
| zászló hossza (`fl`) | 36 mm | a farokkal párhuzamos él |
| zászló magassága (`fh`) | 24 mm | hajtás után 12 mm |
| címke teljes hossza (`tl`) | 83 mm | zászló + farok |
| farok szélessége (`tw`) | 9 mm | |
| sorköz / pár-osztás (`rp`) | 40 mm | fotón függőleges |
| oszlopköz / osztás (`cp`) | 98.8 mm | fotón vízszintes |
| margó (`mx`, `my`) | 7.2 / 7.9 mm | álló lapon bal / felső |

## Koordináta-rendszer

Nyomtatáskor a lap **A4 álló**; a fénykép (és a képernyős előnézet) ehhez képest **90°-kal balra elforgatott** nézet: a lap teteje a fotón balra, a lap bal széle a fotón lent van.

- fotó jobbra → lap y növekszik
- fotó lefelé → lap x csökken

Pár pozíciója (álló lap, mm):

```
pr = fotó-sor 0..4,  pc = fotó-oszlop 0..2
xc = mx + (4 - pr) * rp - dy
ys = my + pc * cp + dx
PH = max(fh, 37.5)              // pár magassága a fotón

A zászló:  x = xc + PH - fh,  y = ys,           w = fh, h = fl
A farok:   x = xc + PH - tw,  y = ys + fl,      w = tw, h = tl - fl
B zászló:  x = xc,            y = ys + tl - fl, w = fh, h = fl
B farok:   x = xc,            y = ys,           w = tw, h = tl - fl
```

Félbehajtás: a zászló x irányban felezve; `h1` (farok felőli fél) szövege A-nál 90°, B-nél 270° forgatású, `h2`-é ennek ellentettje – így hajtás után mindkét oldal olvasható, a szöveg teteje a kábel felé néz.

## Hogyan születtek a méretek

1. **Szkennelés** (üres lap, 150 dpi, `img/cimkelap-szken-150dpi.png`): a vágásvonalak csak halvány árnyékként látszottak. Kimérhető volt: osztás 40 mm és 98.8 mm; minden párban két jól látható él – a zászló belső éle (y ≈ 43.9 mm) és a pár vége (y ≈ 90.8 mm), 46.9 mm-re egymástól.
2. **Fénykép**: ebből derült ki a zászló + farok forma és a párok 180°-os elrendezése. Arányokból: zászló ≈ 36 × 24 mm, farok ≈ 9 mm, teljes hossz ≈ 83 mm – a szkenen mért élek erre pontosan ráillettek.
3. **Felhasználói visszajelzés**: a zászló vízszintesen hajtódik, kétoldalas.
4. **Próbanyomat**: a felhasználó szerint a méretek jók.

Ha valaha vonalzóval pontosan lemérik, vagy kiderül a típusszám, ezt a táblázatot és az `index.html` alapértékeit frissíteni kell.
