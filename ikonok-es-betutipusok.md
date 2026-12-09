# Ikonok és betűtípusok

## Ikonkódok

Az ikonok a szövegbe `{kod}` formában kerülnek (kattintással a kurzor helyére szúródnak be). Méretük a betűmérethez képest állítható (alap: 170%).

| Kód | Jelentés |
|---|---|
| `{konnektor}` | Konnektor (dugalj) |
| `{vilagitas}` | Világítás |
| `{szellozes}` | Szellőzés / ventilátor |
| `{villam}` | Feszültség |
| `{kapcsolo}` | Kapcsoló |
| `{motor}` | Motor |
| `{futes}` | Fűtés |
| `{klima}` | Klíma / hűtés |
| `{fold}` | Földelés |
| `{biztosito}` | Biztosító |
| `{halozat}` | Hálózat (LAN) |
| `{akku}` | Akku / UPS |
| `{napelem}` | Napelem |
| `{dugo}` | Dugó / töltő |
| `{tuzhely}` | Tűzhely / konyha |
| `{viz}` | Víz / bojler |
| `{csengo}` | Csengő / riasztó |
| `{figyelem}` | Figyelem |

Ismeretlen kód változatlanul, szövegként jelenik meg.

### Új ikon felvétele

Az `index.html`-ben az `IC` objektumba: `kod:['Megjelenő név','<svg-tartalom>']`. Szabályok: 24×24-es viewBox, csak `stroke` (a `fill` csak apró pöttyökhöz `currentColor`), `stroke-width` 2, ékezet nélküli kisbetűs kód. Saját rajz legyen, ne védjegyes jel.

Ötletek: kaputelefon, redőny, kamera, hűtő, mosógép, mosogatógép, kert/kültér, garázskapu.

## Betűtípusok

Szempontok: kis méretben és rossz körülmények között (fej fölött, rossz fényben, szögből) is olvasható legyen; az `1 / l / I` és `0 / O` jól elkülönüljön; az `ő ű` ékezetek tisztán látsszanak; mégis keskeny (condensed), hogy több betű férjen el.

| Betűtípus | Forrás | Megjegyzés |
|---|---|---|
| **IBM Plex Sans Condensed** (alap) | Google Fonts | Legjobb 1/l/I megkülönböztetés – kódokhoz ideális |
| Bahnschrift SemiCondensed / Condensed | Windows 10+ beépített | DIN 1451 alapú (táblák, ipari feliratok); máshol Barlow-ra esik vissza |
| Barlow Semi Condensed / Condensed | Google Fonts | DIN-jellegű, kicsit barátságosabb |
| Roboto Condensed | Google Fonts | Semleges, jól olvasható |
| Fira Sans Condensed | Google Fonts | Nyitott formák, tiszta számok |
| Arial, Consolas, Verdana | rendszer | Régi lehetőségek, elválasztó alatt |

Kerülendő: Arial Narrow (1/l/I túl hasonló), Light/vékony vastagságok (8 pt alatt szétesnek). Ajánlott: félkövér, legalább 7–8 pt; inkább keskenyebb betűtípus, mint kisebb méret.
