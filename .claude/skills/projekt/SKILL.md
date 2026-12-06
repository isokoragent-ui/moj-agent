---
name: projekt
description: Otvorí jeden projekt — načíta len jeho súbor 09_ODOVZDANIE/projekty/<projekt>.md (stav, nedokončené, pasce, súbory) a pracuje len s ním. Použi, keď Luk napíše /projekt <názov> alebo na začiatku okna povie, čoho sa okno týka (e-shop, marketing, účtovníctvo, Hytteservice, B2B, HUGSA, Skredderstuen, majetok).
---

# /projekt <názov>

Cieľ: okno pracuje len s jedným projektom — menej čítania, menej chýb, rýchlejšie.

1. **Nájdi projekt.** Súbory sú v `09_ODOVZDANIE/projekty/` (`eshop`, `marketing`, `uctovnictvo`, `hytteservice`, `b2b`, `hugsa`, `skredderstuen`, `majetok`).
   Luk môže povedať aj voľne („ideme na faktúry“ → `uctovnictvo`, „Ukens produkt“ / „príspevky“ → `marketing`, „web“ / „produktové karty“ → `eshop`, „šijacie stroje“ → `skredderstuen`). Ak to nie je jasné, jedna otázka.
   Neexistuje? Navrhni nový projekt (názov, čo patrí dnu) a po „áno“ ho založ podľa vzoru iného `projekty/*.md` + riadok do tabuľky v `AKTUALNE.md`.
2. **Načítaj len:** `09_ODOVZDANIE/projekty/<projekt>.md` + súbory a schémy, na ktoré odkazuje sekcia „O projekte“, keď ich úloha potrebuje. Spoločné pravidlá (`AGENT.md`, `00_KODY/`) sú už načítané. Ostatné projekty a starý archív **nečítaj**, pokiaľ to úloha nevyžaduje (súvislosť medzi projektmi, celková analýza, `/rano`, `/tyzden`).
3. **Povedz jednou vetou:** „Projekt <názov>: naposledy … Ďalší krok je … Ideme na to?“ Ak niečo visí s dátumom (dnes/zajtra), povedz to.
4. **Počas práce** zapisuj do toho istého projektu (Nedokončené / Pozor / Hotové). Úloha z iného projektu → jeden riadok do jeho súboru (Nedokončené), nerieš ju tu (KÓD #10).
5. **Na konci** `/odovzdaj` — zapíše detail do projektu a do `AKTUALNE.md` prepíše len riadok tohto projektu v tabuľke.
