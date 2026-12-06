# Projekt: Isokor Hytteservice

*Otvára sa príkazom `/projekt hytteservice`. Agent v tomto okne číta len tento súbor + spoločné pravidlá; do `09_ODOVZDANIE/AKTUALNE.md` zapisuje len jeden riadok stavu.*

## O projekte
- **Čo:** Služba starostlivosti o chaty (Vegårshei, Tvedestrand, Risør): web, ceny, podmienky, Tilsynslogg, reklama.
- **Súbory:** `02_PRACA/hytteservice/`, `02_PRACA/grafika/hytteservice/`, `_nastroje/tilsynslogg.py`
- **Schémy:** `07_SCHEMY/NOVA_SLUZBA_NA_WEB.md`

## Stav
**Naposledy:** 2026-12-06 — upratané: hotové veci zhrnuté, neaktuálne zmazané (pôvodný text v `09_ODOVZDANIE/archiv/AKTUALNE_2026-12-06_pred_projektami.md`).
Beží od 29. 10.: `/pages/hytteservice`, podmienky `/pages/vilkar-hytteservice`, kolekcia + 5 produktov, v menu. Oblasť Vegårshei, Tvedestrand, Risør. Ceny → `08_ROZHODNUTIA/2026-10-29_hytteservice_ceny.md`.

## Nedokončené — pokračovať tu
1. **Luk:** pozrieť stránku na mobile · príspevky do FB skupín · Finn · list hyttevel · leták (`02_PRACA/hytteservice/REKLAMA_NO.md`) · úvodná stránka — sekcia „Bilde med tekst“ v editore (agent vedie po jednom kroku).
2. ⚠️ **AS je v MVA od 6. 11.** → overiť, či ceny Hytteservice na webe sú s MVA a či text „endelige priser“ treba zmeniť na „inkl. mva“ (zmena ceny = Lukovo „áno“).
3. Reklama Rust + Hytteservice (Agder) čaká na fotky pred/po → projekt marketing.
4. Po každej objednávke: agent pripraví e-mail (`02_PRACA/hytteservice/EMAIL_PO_OBJEDNAVKE_NO.md`) ako koncept v Gmaile; Tilsynslogg `python3 _nastroje/tilsynslogg.py`.

## Pozor (čo by ďalšieho vypálilo)
- Sneh a senzory nesľubovať; bez pohotovosti, bez zamestnanca.
- Nové stránky na šablónu `tjenester`/`sertifikater` (predvolená má galériu náhrobkov).

## Hotové (súhrn)
- **29. 10.:** analýza trhu Agder, koncept, web + podmienky + 5 produktov, Tilsynslogg pre poisťovňu, checklisty, e-mail po objednávke, reklamné texty, banner a videá s vlastnou hudbou, príspevky v Metricoole.

ĎALŠÍ KROK: overiť ceny vzhľadom na MVA; Luk rozdistribuuje reklamu (FB skupiny, Finn, leták).
