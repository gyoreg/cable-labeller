# Fejlesztési jegyzetek

## Döntések története

1. **Első változat – hibás feltételezés.** Csak egy üres lap szkennelése állt rendelkezésre; a halvány élekből 15 db 25 × 47 mm-es téglalapot olvastunk ki. A fénykép megmutatta, hogy ez téves.
2. **Zászlós címkék.** A fénykép alapján: 30 db F-típusú címke, párokban 180°-kal egymásba fordítva. A szkenen mért élek (43.9 mm és 90.8 mm, osztás 40 / 98.8 mm) pontosan illeszkedtek erre a modellre.
3. **Kétoldalas zászló.** A felhasználó jelezte: a zászló vízszintesen félbehajtva önmagára tapad. Ezért a zászló két félre oszlik; a második fél fejjel lefelé kap szöveget. `|` jellel külön hátoldali szöveg adható.
4. **Nyomtatás.** A Claude fájl-előnézetében a `window.print()` némán tiltott → a gomb tippet ír ki; böngészőben kell megnyitni. Készült egy előre generált `probanyomat.pdf`.
5. **Ikonok.** Villamos hálózati jelölésekhez 18 saját SVG ikon, `{kod}` szintaxissal és kattintható palettával.
6. **Szken-háttér eltávolítva.** Az előnézet mögötti szken nem segített, kikerült (a fájl is kisebb lett).
7. **Alapértékek.** A próbanyomat után a felhasználó szerint a méretek jók → ezek a gyári alapértékek; „Ezek legyenek az alap” / „Visszaállítás alapra” gombok.
8. **Betűtípusok.** Condensed, jól olvasható betűtípusok kerültek a lista elejére; alap: IBM Plex Sans Condensed 12 pt, ikon 170%.

## Ötletek / lehetséges folytatás

- Szöveg automatikus zsugorítása, ha nem fér ki (most levágódik).
- CSV / táblázat import (pl. áramköri lista: biztosító; helyiség; ikon).
- További ikonok (lásd ikonok-es-betutipusok.md).
- A címkelap pontos lemérése vagy típusszám alapján hivatalos méretek.
- Több lap egymás után (30-nál több címke esetén most csak az első 30 nyomtatódik).
- Licenc hozzáadása (pl. MIT), ha nyilvános lesz.
