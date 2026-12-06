# Kde sme skončili — rozcestník projektov

*Krátky prehľad. Detail každého projektu je v `09_ODOVZDANIE/projekty/<projekt>.md`. Na začiatku okna Luk povie, čoho sa týka (alebo `/projekt <názov>`) → agent načíta len ten súbor. `/odovzdaj` zapíše detail do projektu a sem len jeden riadok.*

**Naposledy:** 2026-12-06 (nedeľa) Oslo, okno „Ukens produkt“ — pamäť rozdelená na projekty a uprataná (Luk 6. 12.; hotové zhrnuté, neaktuálne zmazané). Pôvodný celý súbor: `09_ODOVZDANIE/archiv/AKTUALNE_2026-12-06_pred_projektami.md`.

## Projekty
| Projekt | Otvor | Stav / najbližší krok |
|---|---|---|
| 🛒 E-shop | `/projekt eshop` | produktové karty 28/37 (zostáva FVE, SW, Wash-In, FVP); po Novom roku téma PO SVIATKOCH 2027; SEO krok 1 |
| 📣 Marketing | `/projekt marketing` | Ukens produkt Kjøleskapsrens beží (ne 6. 12. overené ✅); po 7. 12. 19:20 overiť Reel; št 10. 12. anketa; ďalší produkt ne 13. 12. (video do st 9. 12.) |
| 🧾 Účtovníctvo (AS + živnosť) | `/projekt uctovnictvo` | rozvaha AS čaká na závierku 2025; Google Workspace suma NOK; faktúra živnosť → AS ~13 500 |
| 🏡 Hytteservice | `/projekt hytteservice` | beží od 29. 10.; overiť ceny vzhľadom na MVA; Luk rozdistribuuje reklamu |
| 🤝 Obchod B2B | `/projekt b2b` | follow-up Fermin (Profilco) a Halvor — termín 4. 12. prešiel; čakáme Sunkost, sklenári |
| 🧩 HUGSA (firemný agent) | `/projekt hugsa` | Luk premýšľa — moduly nestavať; otvorené otázky a)–c) |
| 🧵 Skredderstuen | `/projekt skredderstuen` | Luk zmeria dutinku cievky a čelo stola |
| 📚 Štúdium majetku | `/projekt majetok` | zapisovať oblasť + hodiny pri príjmoch; B2B zoznam sameie ⏸ |

## Spoločné — nedokončené
13. Luk prejde `02_PRACA/PLAN.md` a dodá čísla pre Krok 0.
19. Higgsfield: kľúč z chatu zrušiť. Sprievodca: „pridať test do over.py“ — ponúknuť znova.

## Spoločné — pozor
- Shopify Súbory (stagedUploadsCreate → curl POST → fileCreate) fungujú. `cdn.shopify.com`, živý web, lovdata.no, arbeidstilsynet.no, isokor.sk, brreg.no sú z cloudu blokované (proxy 403).
- Gmail konektor nevie stiahnuť prílohy. Mazanie pošty len po „áno“; dopyty klientov nemazať.
- Kalendár je v UTC; udalosti zadávať s pásmom Europe/Oslo.
- `shop.com`, `cloudflare-dns.com` z cloudu blokované; DNS čítať cez hlavičky e-mailu (Gmail RAW).
- Na konci okna VŽDY commit + push do `main` (z cloudu: vetva → PR → zlúčiť, Luk to schválil 28. 10.).
- **Pamäť po projektoch (6. 12.):** nové poznatky a úlohy zapisovať do `projekty/<projekt>.md`, nie sem. Sem len riadok v tabuľke. Iné okno, ktoré ešte píše po starom (dlhé body sem), presunie bod do projektu pri najbližšom `/odovzdaj`.

ĎALŠÍ KROK: otvor projekt (`/projekt <názov>`) — každý má svoj ĎALŠÍ KROK.
