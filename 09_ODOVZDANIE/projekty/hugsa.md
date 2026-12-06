# Projekt: HUGSA – firemný agent (produkt)

*Otvára sa príkazom `/projekt hugsa`. Agent v tomto okne číta len tento súbor + spoločné pravidlá; do `09_ODOVZDANIE/AKTUALNE.md` zapisuje len jeden riadok stavu.*

## O projekte
- **Čo:** Produkt na predaj: mozog pre firmy. ⚠️ V `11_PRODUKT/` nič Lukovo; pred zabalením `bash _nastroje/produkt_kontrola.sh`.
- **Súbory:** `11_PRODUKT/HUGSA/`, poznámky `02_PRACA/produkt_hugsa/` (UCENIE.md, plány)
- **Schémy:** —

## Stav
**Naposledy:** 2026-12-06 — projekt založený rozdelením spoločného AKTUALNE.md (obsah nižšie prenesený bez zmeny).

## Nedokončené — pokračovať tu
- 🧩 **HUGSA — Luk ešte premýšľa, moduly zatiaľ NESTAVAŤ** (okno AI služby, 29. 11.): Luk zbiera detaily a rozhoduje sa podľa odpovedí. Otvorené otázky (jedna po druhej): **a)** ako sa napoja zamestnanci — A vlastný Claude / B formulár-správa / C kombinácia (návrh agenta C) → `02_PRACA/produkt_hugsa/PLAN_OSOBNY_A_ZAMESTNANCI.md`; **b)** kúpiť doménu **hugsa.no** (voľná 29. 11., ~35 USD; kúpiť u registrátora, nie cez Isokor Shopify; platba = Lukovo „áno“) → `DISTRIBUCIA.md`; **c)** v akom systéme vedie Anne Sofie účtovníctvo (Tripletex má oficiálny konektor `mcp.tripletex.no`, beta; Fiken len komunitný). Neskôr: prezentácia HUGSA (Luk: „neskôr“), skript na aktualizácie bez prepísania pamäte klienta, šablóna na GitHube, web, ochranná známka, skúška na reálnej firme (Skredderstuen), dôkaz o povolení kurzu. Faktúra z fotky ešte neoverená na cudzej fotke. Roly `00_KODY/ROLE/` = návrh, počkať. Moje `folgeseddel.py` dovolí faktúru z nepodpísaného listu (len varovanie) — v HUGSA opravené.

## Pozor (čo by ďalšieho vypálilo)
- **HUGSA vs. Lukove nástroje:** `11_PRODUKT/HUGSA/_nastroje/` sú samostatné kópie (iné polia: klient/meno/riadky). Lukove `_nastroje/` nemeniť kvôli produktu. Pred každým zabalením `bash _nastroje/produkt_kontrola.sh` (výnimka len `DODAVATEL.md`).

## Hotové (história, najnovšie hore)
- **29. 11. — Smer + produkt HUGSA** (okno AI služby): Luk rozhodol — príjem = Isokor služby/produkty (priorita), paralelne firemný systém na predaj → produkt **HUGSA** (`11_PRODUKT/HUGSA/`, dodáva Isokor Skandinavia AS, čistý bez Lukových údajov a bez zmienky o kurze). Obsah: mozog + `/nastav` s fázou „firma a dokumenty“ (faktúra z fotky), firemné nástroje (firmy, klienti, faktúry so vzhľadom, dodacie listy → podpis → faktúra, agenda a raporty, sk/no/en). Otestované na vymyslených firmách, ukážky `_ukazky/`. U Luka nový `_nastroje/klienti.py` (AS 3 + živnosť 1 klient). Poznámky k produktu `02_PRACA/produkt_hugsa/`, rozhodnutia `08_ROZHODNUTIA/2026-11-29_*`. **Večer:** porovnanie s Wingman/Runable (`POROVNANIE_KONKURENCIA.md`), plán osobný agent + firma so zamestnancami (`PLAN_OSOBNY_A_ZAMESTNANCI.md`), distribúcia a domény (`DISTRIBUCIA.md`: hugsa.no ✔ voľná, .com/.ai ✖), Tripletex má oficiálny konektor (beta), čítanie nahlas na Androide funguje + režim „šoférujem“ (`07_SCHEMY/CITANIE_NAHLAS_ANDROID.md`).

ĎALŠÍ KROK: pozri Nedokončené.
