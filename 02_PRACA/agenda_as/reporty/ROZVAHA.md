# Rozvaha k 28. 12. 2026

*Isokor - Skandinavia AS · súvaha (balanse) · vygenerované 28. 12. 2026 · sumy v NOK*

*Čo firma má (aktíva) a z čoho je to zaplatené (vlastné imanie + dlhy). Obe strany sa musia rovnať. Presnú ročnú súvahu robí účtovníčka — toto je priebežný stav z našich dát.*

## Aktíva — čo firma má

| Aktíva *(Eiendeler)* | 28. 12. 2026 | 1. 1. 2026 |
|---|---:|---:|
| Pohľadávky voči odberateľom *(Kundefordringer)* | 5 600 | 0 |
| Peniaze na ceste (Shopify, Vipps) *(Andre fordringer)* | 3 105,07 | 0 |
| Pôžička Lukovi (akcionár) *(Lån til aksjonær)* | 12 000 | 0 |
| Depozit za lokál Hovlandsveien 1 *(Depositum)* | 11 000 | 0 |
| Banka (účet AS) *(Bankinnskudd)* | 15 644,85 | 38 719 |
| **Aktíva spolu** | **47 349,92** | **38 719** |

## Pasíva — vlastné imanie a dlhy

| Pasíva *(Egenkapital og gjeld)* | 28. 12. 2026 | 1. 1. 2026 |
|---|---:|---:|
| **Vlastné imanie spolu** *(Sum egenkapital)* | **36 106,03** | **38 719** |
| Záväzky voči dodávateľom *(Leverandørgjeld)* | 8 294,76 | 0 |
| MVA na odvod *(Skyldige offentlige avgifter)* | 1 478,20 | 0 |
| Dlh voči Lukovi (utlegg) *(Annen kortsiktig gjeld)* | 940 | 0 |
| Dlh voči živnosti *(Annen kortsiktig gjeld)* | 530,93 | 0 |
| **Krátkodobé dlhy spolu** *(Sum kortsiktig gjeld)* | **11 243,89** | **0** |
| **Pasíva spolu** | **47 349,92** | **38 719** |

## Čo z toho čítať

- **Vlastné imanie 36 106,03** — toľko by firme zostalo, keby všetko predala za účtovnú hodnotu a zaplatila všetky dlhy.
- **Peniaze + čo príde čoskoro 24 349,92 vs. krátkodobé dlhy 11 243,89** — pokryté ✅
- ⚠️ **Pôžička Lukovi 12 000** — v Nórsku sa pôžička akcionárovi zdaňuje ako dividenda; vrátiť do 31. 12. alebo prebrať s účtovníčkou.
- Depozit 11 000 je záloha, nie náklad — peniaze sa vrátia pri skončení nájmu.

## Kto dlhuje firme (neuhradené faktúry a príjmy)

| Doklad | Čo | Suma |
|---|---|---:|
| faktura:22 | Faktura 22 · Vidas Stakionis · splatná 14. 11. 2026 | 5 200 |
| faktura:21 | Faktura 21 · Esso Vegårshei · splatná 29. 11. 2026 | 400 |

## Komu dlhuje firma (doklady bez platby vo výpise)

| Doklad | Čo | Suma |
|---|---|---:|
| faktura:Entelios-131004887579 | 7. 12. 2026 · Entelios AS | 5 671,28 |
| faktura:VegarsheiEiendom-184820056 | 1. 12. 2026 · Vegårshei Eiendom 1 AS | 1 313 |
| faktura:Shopify-635524345 | 6. 12. 2026 · Shopify | 540,48 |
| faktura:PostNord-4286400 | 2. 12. 2026 · PostNord | 77 |
| faktura:PostNord-4286417 | 2. 12. 2026 · PostNord | 77 |
| faktura:PostNord-4291133 | 3. 12. 2026 · PostNord | 77 |
| faktura:PostNord-4303884 | 7. 12. 2026 · PostNord | 77 |
| faktura:PostNord-4312785 | 8. 12. 2026 · PostNord | 77 |
| faktura:PostNord-4319494 | 10. 12. 2026 · PostNord | 77 |
| faktura:PostNord-4322015 | 10. 12. 2026 · PostNord | 77 |
| faktura:PostNord-4347041 | 15. 12. 2026 · PostNord | 77 |
| faktura:PostNord-4353869 | 17. 12. 2026 · PostNord | 77 |
| faktura:PostNord-4368732 | 28. 12. 2026 · PostNord | 77 |

## Kontrola

Vlastné imanie 1. 1. 2026 38 719 + výsledok od 1. 1. 2026 −2 612,97 = **36 106,03** · zo súvahy **36 106,03** → ✅ sedí

## Treba riešiť

- Banka je zapísaná len po **2. 12. 2026** (výpis). Platby po tomto dni ešte nie sú v rozvahe — neuhradené faktúry dodávateľov a peniaze na ceste môžu byť už zaplatené.
- **Akciový kapitál nie je zapísaný** — nájdeš ho v ročnej závierke 2025 (årsregnskap) alebo v Brønnøysunde. Kým chýba, vlastné imanie je len jedno číslo.
- **Otváracia súvaha k 1. 1. 2026 je neúplná** — známa je len banka 38 719. Ostatné položky (pohľadávky, dlhy, zásoby, vlastné imanie k 31. 12. 2025) sú v ročnej závierke 2025 od účtovníčky → doplniť do `rozvaha.json`.
- Zásoby tovaru (Isokor produkty na sklade) nie sú inventarizované — k 31. 12. treba spočítať kusy × nákupná cena (pre ročnú závierku).
- Faktúra živnosť → AS za november (~13 500) ešte nie je vystavená — keď príde, zapísať do agendy (zvýši náklady aj dlh voči živnosti).
- Rezervované v banke 2. 12. (ešte nie vo výpise): 2. časť depozitu 10 375, nájom dec 1 313, PostNord 77 × 2 — po zaúčtovaní doplniť výpis 9.

*Ako to vzniká: `python3 _nastroje/rozvaha.py [dátum]` — banka z výpisov, faktúry, agenda, ručné zápisy v `02_PRACA/agenda_as/rozvaha.json`.*
