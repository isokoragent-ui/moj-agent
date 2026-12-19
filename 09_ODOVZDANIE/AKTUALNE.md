# Kde sme skončili — rozcestník projektov

*Krátky prehľad. Detail každého projektu je v `09_ODOVZDANIE/projekty/<projekt>.md`. Na začiatku okna Luk povie, čoho sa týka (alebo `/projekt <názov>`) → agent načíta len ten súbor. `/odovzdaj` zapíše detail do projektu a sem len jeden riadok.*

**Naposledy:** 2026-12-19 (sobota), okno „B2B oslovovanie firiem“ → systém oslovovania po odvetviach postavený; Pre Isa: 3 body pre marketing prevzaté.

## Projekty
| Projekt | Otvor | Stav / najbližší krok |
|---|---|---|
| 🛒 E-shop | `/projekt eshop` | 15. 12.: SW treimpregnering pridaný do kategórie Fasade/tak/belegningsstein/treverk · produktové karty 28/37 (zostáva FVE, SW, Wash-In, FVP); po Novom roku téma PO SVIATKOCH 2027; SEO krok 1 |
| 📣 Marketing | `/projekt marketing` | 18. 12.: **Metricool Starter cez web** (rozhodnuté, Luk kupuje; +značka Skredderstuen) · Ukens produkt č. 3 **Sofarens ne 20. 12.** — čaká Linino video (dnes) → pripraviť a naplánovať; č. 4 Antidugg 27. 12.; video v galérii na 2. miesto čaká „áno“; ⏸ organický dosah |
| 🧾 Účtovníctvo (AS + živnosť) | `/projekt uctovnictvo` | spor o nájom Vegårshei ⏸ po Novom roku (3. reklamácia; jan. faktúra splatná 1. 1.) · 18. 12. #1053 ↔ PostNord 4353869 spárované; **Entelios 5 671 splatná 21. 12.**; 17 dokladov Na tlač; pošta upratená (15. 12.: ďalších 6 do koša; nájom dec. zaplatený, PayPal OK); rozvaha čaká na závierku 2025 |
| 🏡 Hytteservice | `/projekt hytteservice` | beží od 29. 10.; overiť ceny vzhľadom na MVA; Luk rozdistribuuje reklamu |
| 🤝 Obchod B2B | `/projekt b2b` | 19. 12.: **oslovovanie e-mailom postavené** (`02_PRACA/oslovovanie/`, odvetvia zvlášť, nástroj + hľadač klientov; 33 firiem s e-mailom, 164 na doplnenie) · čaká: Luk schváli šablóny + štart (návrh po 4. 1.); doména: DKIM+DMARC OK, **SPF chýba** (Luk pridá v One.com) · follow-up Fermin a Halvor |
| 🧩 HUGSA (firemný agent) | `/projekt hugsa` | Luk premýšľa — moduly nestavať; otvorené otázky a)–c) |
| 🧵 Skredderstuen | `/projekt skredderstuen` | Luk zmeria dutinku cievky a čelo stola (Gmail preposielanie + filter proti spamu ✅ 15. 12.) |
| 📚 Štúdium majetku | `/projekt majetok` | zapisovať oblasť + hodiny pri príjmoch; B2B zoznam sameie ⏸ |

## Spoločné — nedokončené
13. Luk prejde `02_PRACA/PLAN.md` a dodá čísla pre Krok 0.
19. Higgsfield: kľúč z chatu zrušiť. Sprievodca: „pridať test do over.py“ — ponúknuť znova.

## Spoločné — pozor
- **Most chat → Iso (15. 12.):** v chate claude.ai „pre Isa: …“ → bod v dokumente „Pre Isa“ → okno ho pri štarte a `/rano` zaradí do pamäte (`07_SCHEMY/PRE_ISA.md`). Test OK.
- **Autopilot krok 1 (15. 12.):** naplánovaná úloha „Triedič pošty“ denne 8:46 Oslo — číta poštu, termíny zapíše do Google Kalendára, súhrn do mobilu; nič nemaže. Pomocný agent v oknách: `triedic-posty` („uprac poštu“). Pri zmene pravidiel upraviť aj úlohu.
- **Staré PR upratané (15. 12.):** 13 nezlúčených PR (#4–#54) prenesených do `main` v #270 a zatvorených; návrhové videá z #47 (~400 MB) ostali vo vetve `ccr-59849eec-ocwgzz`. Staré okná vľavo sa dajú mazať — pamäť je v repozitári.
- Shopify Súbory (stagedUploadsCreate → curl POST → fileCreate) fungujú. `cdn.shopify.com`, živý web, lovdata.no, arbeidstilsynet.no, isokor.sk, brreg.no (web) sú z cloudu blokované (proxy 403); **povolené 15. 12.: data.brreg.no (API), 1881.no, proff.no, gulesider.no**.
- Gmail: prílohy sa od 10. 12. dajú stiahnuť (`download_gmail_attachment`). Mazanie pošty len po „áno“; dopyty klientov nemazať.
- Kalendár je v UTC; udalosti zadávať s pásmom Europe/Oslo.
- `shop.com`, `cloudflare-dns.com` z cloudu blokované; DNS čítať cez hlavičky e-mailu (Gmail RAW).
- Na konci okna VŽDY commit + push do `main` (z cloudu: vetva → PR → zlúčiť, Luk to schválil 28. 10.).
- **Pamäť po projektoch (6. 12.):** nové poznatky a úlohy zapisovať do `projekty/<projekt>.md`, nie sem. Sem len riadok v tabuľke. Iné okno, ktoré ešte píše po starom (dlhé body sem), presunie bod do projektu pri najbližšom `/odovzdaj`.

ĎALŠÍ KROK: otvor projekt (`/projekt <názov>`) — každý má svoj ĎALŠÍ KROK.
