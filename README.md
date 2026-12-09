# Kábelcímke nyomtató

Böngészőben futó, egyetlen HTML-fájlból álló sablon **zászlós (F-típusú), félbehajtható öntapadós kábelcímkék** nyomtatásához A4-es címkelapra (30 címke / lap).

![Képernyőkép](docs/img/kepernyokep.png)

## Mit tud

- Soronként egy címke; a zászló **kétoldalas**: alapból mindkét oldalra ugyanaz a szöveg kerül, `|` után a hátoldal szövege jön.
- **Ikonok** villamos hálózati jelöléshez (konnektor, világítás, szellőzés, feszültség, kapcsoló, motor, fűtés, klíma, földelés, biztosító, LAN, akku/UPS, napelem, dugó/töltő, tűzhely, víz/bojler, csengő/riasztó, figyelem) – kattintással vagy `{kod}` formában.
- Jól olvasható **condensed betűtípusok** (alap: IBM Plex Sans Condensed 12 pt).
- Példányszám, kezdés tetszőleges címkétől (megkezdett lap), próbanyomat körvonalakkal.
- Állítható lapgeometria és nyomtató-kalibráció; saját alapértékek mentése és visszaállítása.
- A beállítások a böngészőben megmaradnak (localStorage).

## Használat

1. Nyisd meg az `index.html`-t **Chrome-ban vagy Edge-ben** (dupla kattintás), vagy GitHub Pages-en.
2. Írd be a címkéket:

   ```
   {konnektor} F1.3 Konyha
   {vilagitas} F1.5 Nappali
   {villam} F0 Főkapcsoló|{figyelem} 400 V
   PSU A\nRack 3
   ```

   - `|` – előtte az első (farok felőli) oldal, utána a hátoldal szövege
   - `\n` – sortörés a címkén belül
   - `{kod}` – ikon (lista: [docs/ikonok-es-betutipusok.md](docs/ikonok-es-betutipusok.md))
3. **Ctrl+P** vagy a Nyomtatás gomb. Beállítások: **A4, álló, méretezés 100% / Tényleges méret, margók: Nincs.**
4. Első alkalommal nyomtass **sima papírra** körvonalakkal (vagy a [docs/probanyomat.pdf](docs/probanyomat.pdf)-et), tedd a címkelapra, és ablak felé tartva ellenőrizd. Eltérésnél: „Méretek és nyomtató-kalibrálás”.

Részletek: [docs/nyomtatas-es-kalibralas.md](docs/nyomtatas-es-kalibralas.md)

## GitHub Pages

Settings → Pages → *Deploy from a branch* → `main` / root. Az `index.html` ezután a `https://<felhasználó>.github.io/<repo>/` címen nyomtatható.

## Ismert korlátok

- Beágyazott előnézetben (pl. a Claude alkalmazás fájl-előnézete, sandboxolt iframe) a nyomtatás tiltva van – a fájlt böngészőben kell megnyitni.
- A Google-betűtípusokhoz internetkapcsolat kell; a Bahnschrift csak Windowson van (máshol Barlow-ra esik vissza).
- A túl hosszú szöveg levágódik – az előnézetben ellenőrizd.
- A címkelap gyártója / típusszáma nem ismert; a méretek szkennelésből és fényképből becsültek, majd próbanyomattal megerősítettek ([docs/cimkelap-geometria.md](docs/cimkelap-geometria.md)).

## Dokumentáció

| Fájl | Tartalom |
|---|---|
| [docs/cimkelap-geometria.md](docs/cimkelap-geometria.md) | A címkelap felépítése, méretek, koordináta-rendszer |
| [docs/nyomtatas-es-kalibralas.md](docs/nyomtatas-es-kalibralas.md) | Nyomtatási beállítások, kalibrálás, hibaelhárítás |
| [docs/ikonok-es-betutipusok.md](docs/ikonok-es-betutipusok.md) | Ikonkódok, betűtípus-választás indoklása |
| [docs/fejlesztesi-jegyzetek.md](docs/fejlesztesi-jegyzetek.md) | Döntések története, ötletek |
| [AGENTS.md](AGENTS.md) | Útmutató AI kódoló ágenseknek (Claude Code, Codex stb.) |
