# PRODUKT — firemný mozog pre malú firmu (v0.1, rozpracované)

*Založené 2026-11-29 na Lukovo želanie. Cieľ: systém, ktorý sa dá skopírovať pre inú firmu —
**bez Lukových dát, ale funkčne nastavený**. Rastie s tým, čo sa naučíme pri Isokore.*

## Čo to bude
Priečinok, ktorý nová firma otvorí v Claude Code a po krátkom nastavení má agenta, ktorý vie:
faktúry, dodacie listy, klientov, agendu príjmov/výdavkov, priebežné raporty, príspevky a e-maily,
pravidlá bezpečnosti a odovzdávania. Dane a uzávierky robí účtovník (hranica je v pravidlách).

## Ako sa učí
1. Pri Isokore robíme bežnú prácu.
2. Keď vznikne niečo **všeobecné** (nový kód spolupráce, schéma, nástroj, pasca), agent to zapíše do `UCENIE.md`.
3. Odtiaľ sa to po zovšeobecnení (bez mien, čísel, účtov, adries) prenesie do `SABLONA/`.
4. Pred každým „zabalením“ produktu: `bash _nastroje/produkt_kontrola.sh` — nesmie nájsť osobné údaje.

## Obsah
| Súbor | Čo |
|---|---|
| `INVENTAR.md` | čo z Lukovho mozgu ide do produktu, v akom stave |
| `UCENIE.md` | denník učenia — čo pribudlo a či je prenesené |
| `SABLONA/` | samotný produkt (to, čo sa skopíruje novej firme) |

## ⚠️ Otvorené pred predajom
- **Základ mozgu je z plateného kurzu (Leo Prema)** — Luk 29. 11.: **smie sa voľne používať aj inštalovať ďalej**,
  overiteľné v kurze. ⏳ Uložiť sem znenie podmienok (text alebo snímka z kurzu) ako dôkaz pre klientov.
  Bezpečnostné prvky kurzu (strážca tajomstiev, zákaz nebezpečných príkazov, pravidlá) idú do produktu.
- Zmluva s klientom, zodpovednosť, GDPR (spracovanie údajov klientov firmy) → právnik.
