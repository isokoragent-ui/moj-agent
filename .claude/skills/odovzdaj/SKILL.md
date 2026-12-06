---
name: odovzdaj
description: Na konci rozhovoru zapíše stav projektu do 09_ODOVZDANIE/projekty/<projekt>.md a jeden riadok do rozcestníka AKTUALNE.md — čo je hotové, čo visí nedokončené, ďalší krok — aby zajtrajší rozhovor alebo druhý počítač vedeli pokračovať bez vysvetľovania. Použi vždy pred ukončením práce.
---

# /odovzdaj

Terminál a zajtrajšok nesmú byť dva oddelené svety.

0. **Najprv stiahni a zlúč `main`** (`git fetch origin main` + merge) — v iných
   oknách beží iná téma. Pri konflikte zachovaj obe strany.
1. **Zisti projekt okna** (`/projekt …` na začiatku, alebo podľa témy). Prepíš
   `09_ODOVZDANIE/projekty/<projekt>.md`:
   - `## Stav` → `**Naposledy:** RRRR-MM-DD HH:MM, okno „…“` + 1–2 vety.
   - `## Nedokončené — pokračovať tu` — čo presne chýba, kde je rozrobené, čo
     treba od Luka. Hotové body odtiaľ presuň do `## Hotové` (navrch, s dátumom).
   - `## Pozor` — nové pasce.
   - `ĎALŠÍ KROK:` jedna veta.
   Okno robilo viac projektov → zapíš do každého zvlášť.
2. V `09_ODOVZDANIE/AKTUALNE.md` **prepíš len riadok svojho projektu v tabuľke**
   (stav / najbližší krok, max. 1–2 riadky) a riadok `**Naposledy:**`. Nič iné
   tam nepíš — detaily patria do projektu. Spoločné veci (git, prístupy, nástroje
   pre všetky projekty) → sekcia „Spoločné“.
   Nedokončené veci **nikdy nevynechaj** — aj tie, ktoré si odložil kvôli inej
   otázke (KÓD #13). `## Hotové` v projekte drž do ~15 položiek; staršie sú v denníku.
3. Aktualizuj stav projektov v `02_PRACA/PROJEKTY.md`, ak sa zmenil.
4. Ak dnes ešte nebol `/dennik`, sprav ho.
5. Spusti `bash _nastroje/zaloha.sh "krátky popis"` — ak je založený git.
   Ak nie je, spýtaj sa jednou vetou, či ho mám založiť (len lokálne).
6. Napíš mi dve vety: čo je hotové a čo čaká. Nič viac.
