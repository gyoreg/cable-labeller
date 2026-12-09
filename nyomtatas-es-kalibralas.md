# Nyomtatás és kalibrálás

## Nyomtatási beállítások

| Beállítás | Érték |
|---|---|
| Böngésző | Chrome vagy Edge (a fájl közvetlen megnyitásával) |
| Papírméret | A4 |
| Tájolás | Álló |
| Méretezés | **100% / Tényleges méret** – soha ne „Igazítás az oldalhoz” |
| Margók | Nincs |
| Fejléc és lábléc | Ki |

Lézer- vagy tintasugaras nyomtatónál a címkelaphoz illő papírtípust válaszd (címke / vastag papír), és egyszerre egy ívet adagolj.

## Próbanyomat

1. Kapcsold be a „Zászló-körvonalak nyomtatása” opciót (vagy nyomtasd ki a `probanyomat.pdf`-et 100%-on).
2. Nyomtass **sima papírra**.
3. Tedd a papírt a címkelapra, és tartsd ablak / lámpa felé.
4. Ha a körvonalak elcsúsznak: „Méretek és nyomtató-kalibrálás” → **Eltolás vízszintesen / függőlegesen** (fotó szerinti irány; ha 1 mm-rel jobbra van, −1).
5. Ha jó: **„Ezek legyenek az alap”** – a böngésző megjegyzi; **„Visszaállítás alapra”** visszahozza (mentés nélkül a gyári értékeket).

Ha a hiba a lap egyik végén kicsi, a másikon nagy, akkor nem eltolás, hanem az osztás (sorköz/oszlopköz) vagy a nyomtató méretezése a gond.

## Szöveg formázása

- `|` – előtte az első oldal (farok felőli fél), utána a hátoldal; nélküle mindkét oldal ugyanaz.
- `\n` – sortörés.
- `{kod}` – ikon.
- Alap: IBM Plex Sans Condensed, 12 pt, félkövér; egy fél kb. 12 mm magas → kb. 2 sor fér el.
- A kilógó szöveg levágódik, az előnézet ezt mutatja.

## Hibaelhárítás

| Tünet | Ok / megoldás |
|---|---|
| A Nyomtatás gomb nem csinál semmit | Beágyazott előnézetben (pl. Claude alkalmazás) a nyomtatás tiltott. Töltsd le, nyisd meg böngészőben, Ctrl+P. |
| Kisebb/nagyobb a nyomat | A méretezés nem 100%. |
| Más betűtípus jelenik meg | Nincs internet (Google Fonts), vagy Bahnschrift nem Windowson. |
| Új alapértékek nem látszanak | A böngésző a korábbi beállításokat tölti vissza (localStorage) – állítsd át kézzel egyszer. |
