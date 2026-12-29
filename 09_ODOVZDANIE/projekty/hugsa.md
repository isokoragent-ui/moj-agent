# Projekt: HUGSA – firemný agent (produkt)

*Otvára sa príkazom `/projekt hugsa`. Agent v tomto okne číta len tento súbor + spoločné pravidlá; do `09_ODOVZDANIE/AKTUALNE.md` zapisuje len jeden riadok stavu.*

## O projekte
- **Čo:** Produkt na predaj: mozog pre firmy. ⚠️ V `11_PRODUKT/` nič Lukovo; pred zabalením `bash _nastroje/produkt_kontrola.sh`.
- **Súbory:** `11_PRODUKT/HUGSA/`, poznámky `02_PRACA/produkt_hugsa/` (UCENIE.md, plány)
- **Schémy:** —

## Stav
**Naposledy:** 2026-12-06 — upratané: hotové veci zhrnuté, neaktuálne zmazané (pôvodný text v `09_ODOVZDANIE/archiv/AKTUALNE_2026-12-06_pred_projektami.md`).

## Nedokončené — pokračovať tu
- 📩 **Prvý dopyt: Tomáš Kalivoda, Česko** (Messenger 29. 12.) — účtovníctvo s AI, ochotný zaplatiť. Návrh odpovede + prehľad českých systémov → `02_PRACA/produkt_hugsa/2026-12-29_Kalivoda_odpoved_messenger.md`. Odosiela Luk; potom čakať, aký program používa. Pred ponukou overiť zmeny kontrolného hlásenia od 1. 1. 2027.
- 🧩 **HUGSA — Luk ešte premýšľa, moduly zatiaľ NESTAVAŤ** (okno AI služby, 29. 11.): Luk zbiera detaily a rozhoduje sa podľa odpovedí. Otvorené otázky (jedna po druhej): **a)** ako sa napoja zamestnanci — A vlastný Claude / B formulár-správa / C kombinácia (návrh agenta C) → `02_PRACA/produkt_hugsa/PLAN_OSOBNY_A_ZAMESTNANCI.md`; **b)** kúpiť doménu **hugsa.no** (voľná 29. 11., ~35 USD; kúpiť u registrátora, nie cez Isokor Shopify; platba = Lukovo „áno“) → `DISTRIBUCIA.md`; **c)** v akom systéme vedie Anne Sofie účtovníctvo (Tripletex má oficiálny konektor `mcp.tripletex.no`, beta; Fiken len komunitný). Neskôr: prezentácia HUGSA (Luk: „neskôr“), skript na aktualizácie bez prepísania pamäte klienta, šablóna na GitHube, web, ochranná známka, skúška na reálnej firme (Skredderstuen), dôkaz o povolení kurzu. Faktúra z fotky ešte neoverená na cudzej fotke. Roly `00_KODY/ROLE/` = návrh, počkať. Moje `folgeseddel.py` dovolí faktúru z nepodpísaného listu (len varovanie) — v HUGSA opravené.

## Pozor (čo by ďalšieho vypálilo)
- **HUGSA vs. Lukove nástroje:** `11_PRODUKT/HUGSA/_nastroje/` sú samostatné kópie (iné polia: klient/meno/riadky). Lukove `_nastroje/` nemeniť kvôli produktu. Pred každým zabalením `bash _nastroje/produkt_kontrola.sh` (výnimka len `DODAVATEL.md`).

## Hotové (súhrn)
- **29. 11.:** smer a produkt HUGSA (`11_PRODUKT/HUGSA/`): mozog + `/nastav` s fázou „firma a dokumenty“, firemné nástroje (firmy, klienti, faktúry so vzhľadom, dodacie listy, agenda, raporty, sk/no/en), ukážky na vymyslených firmách; porovnanie s konkurenciou, plán osobný agent + zamestnanci, distribúcia (hugsa.no voľná).

ĎALŠÍ KROK: Luk pošle odpoveď Kalivodovi; podľa jeho programu navrhnúť malú skúšku. Popri tom: Luk odpovie na otázku a) (napojenie zamestnancov) — moduly zatiaľ nestavať.
