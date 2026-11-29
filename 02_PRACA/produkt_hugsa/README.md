# HUGSA — naše pracovné poznámky k produktu (produkt sám: `11_PRODUKT/HUGSA/`)

*Založené 2026-11-29 na Lukovo želanie. Cieľ: systém, ktorý sa dá skopírovať pre inú firmu —
**bez Lukových dát, ale funkčne nastavený**. Rastie s tým, čo sa naučíme pri Isokore.*

## Čo to bude
Priečinok, ktorý nová firma otvorí v Claude Code a po krátkom nastavení má agenta, ktorý vie:
faktúry, dodacie listy, klientov, agendu príjmov/výdavkov, priebežné raporty, príspevky a e-maily,
pravidlá bezpečnosti a odovzdávania. Dane a uzávierky robí účtovník (hranica je v pravidlách).

## Ako sa učí
1. Pri Isokore robíme bežnú prácu.
2. Keď vznikne niečo **všeobecné** (nový kód spolupráce, schéma, nástroj, pasca), agent to zapíše do `UCENIE.md`.
3. Odtiaľ sa to po zovšeobecnení (bez mien, čísel, účtov, adries) prenesie do `11_PRODUKT/HUGSA/`.
4. Pred každým „zabalením“ produktu: `bash _nastroje/produkt_kontrola.sh` — nesmie nájsť osobné údaje.

## Obsah
| Súbor | Čo |
|---|---|
| `INVENTAR.md` | čo z Lukovho mozgu ide do produktu, v akom stave |
| `UCENIE.md` | denník učenia — čo pribudlo a či je prenesené |
| `11_PRODUKT/HUGSA/` | samotný produkt HUGSA v1.0 návrh (to, čo sa skopíruje novej firme) |

## ⚠️ Otvorené pred predajom
- **Základ mozgu je z plateného kurzu (Leo Prema)** — Luk 29. 11.: **smie sa voľne používať aj inštalovať ďalej**,
  overiteľné v kurze. ⏳ Uložiť sem znenie podmienok (text alebo snímka z kurzu) ako dôkaz pre klientov.
  Bezpečnostné prvky kurzu (strážca tajomstiev, zákaz nebezpečných príkazov, pravidlá) idú do produktu.
- Zmluva s klientom, zodpovednosť, GDPR (spracovanie údajov klientov firmy) → právnik.

## Stav šablóny (29. 11. 2026)
- ✅ **Mozog prenesený** (Luk: „uprav, daj mu našu identitu“): pravidlá, duša (prázdna), skilly, strážcovia, nástroje
  na overovanie, kostra priečinkov s prázdnymi súbormi „(zatiaľ nevyplnené)“.
- ✅ **Bez zmienky o kurze**: názov MOJ-AGENT → HUGSA (`~/FIREMNY-MOZOG`), odstránená migrácia „z lekcie 2.2“,
  nové README a VERZIA (1.0 návrh). Kontrola: grep na kurz/lekcia/štartovací = 0, `produkt_kontrola.sh` = čisté.
- ✅ **Otestované na čistej kópii**: štart (hook ukáže prázdne odovzdanie + „spusti /nastav“), sprievodca (deň 1, míľnik 1/16),
  `over.py`, `preveruj.sh`, strážca commitu zastavil testovací kľúč.
- ⏳ Firemné nástroje (klienti, faktúry, dodacie listy, agenda) — ďalší krok, treba ich zovšeobecniť.
- ⏳ Identita výrobcu: názov produktu je pracovný, chýba „kto ho dodáva“ (firma, kontakt) — rozhodne Luk.
