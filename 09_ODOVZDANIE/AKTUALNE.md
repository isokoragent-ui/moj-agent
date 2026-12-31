# Kde sme skončili — rozcestník projektov

*Krátky prehľad. Detail každého projektu je v `09_ODOVZDANIE/projekty/<projekt>.md`. Na začiatku okna Luk povie, čoho sa týka (alebo `/projekt <názov>`) → agent načíta len ten súbor. `/odovzdaj` zapíše detail do projektu a sem len jeden riadok.*

**Naposledy:** 2026-12-31 (štvrtok) večer, okno „Novoročné želanie Nórsko“ (e-shop, marketing); predtým „Rozbor + plán 2027“.

## Projekty
| Projekt | Otvor | Stav / najbližší krok |
|---|---|---|
| 🛒 E-shop | `/projekt eshop` | 31. 12.: ✅ téma PO SVIATKOCH 2027 živá, balíčky s celoročnými obrázkami; Luk vytlačí hárok 2 × A5 do stojana; chat na mobile posunúť vyššie · ďalej produktové karty 28/37 (FVE, SW, Wash-In, FVP); SEO krok 1 |
| 📣 Marketing | `/projekt marketing` | 31. 12.: 🪦 náhrobky — komentár na FB zverejnený ✅, e-shop: osadenie kameňa + celé južné Nórsko; február kampaň (Linine dátumy, Luk dá podklady), apríl Bergen · 20. 12.: Sofarens zverejnený všade (Threads opravené) · **sponzorovanie obrázka 50 kr/deň do pi 25. 12.** (v kontrole) · **po 21. 12. 19:00 sponzorovať aj video** · Linin plán UKE 53 → 31 (`02_PRACA/ukens_produkt/PLAN_2027_LINA.md`) · **28. 12. Lotos Standard:** zľava beží do pi 1. 1., 10 príspevkov naplánovaných v Metricoole, prvý dnes 19:00 (overiť); e-mail zadáva Luk |
| 🧾 Účtovníctvo (AS + živnosť) | `/projekt uctovnictvo` | 28. 12. #1054 ↔ PostNord 4368732 spárované · 22. 12.: jazda Sandefjord zapísaná; **jazdy na Myru doplniť cez sviatky** (prehľad v `02_PRACA/kjorebok/navrh/`) · spor o nájom Vegårshei ⏸ po Novom roku (3. reklamácia; jan. faktúra splatná 1. 1.) · 18. 12. #1053 ↔ PostNord 4353869 spárované; ✅ Entelios 5 671 zaplatená (Luk 31. 12.), spárovať z fotky výpisu; 18 dokladov Na tlač; pošta upratená (15. 12.: ďalších 6 do koša; nájom dec. zaplatený, PayPal OK); rozvaha čaká na závierku 2025 |
| 🏡 Hytteservice | `/projekt hytteservice` | beží od 29. 10.; overiť ceny vzhľadom na MVA; Luk rozdistribuuje reklamu |
| 🤝 Obchod B2B | `/projekt b2b` | 31. 12.: **90 fitness centier oslovených**, zatiaľ len automatické odpovede; ďalej samo po–pi 9:17, pripomienky od po 4. 1.; veľkoobchodný cenník čaká na Lukovu tabuľku · follow-up Fermin a Halvor · 🧴 plnička fliaš: návrh hotový, čaká na rozmery od Luka (30. 12.) |
| 🧩 HUGSA (firemný agent) | `/projekt hugsa` | 29. 12.: **prvý dopyt z Česka (T. Kalivoda)** — návrh odpovede hotový, odosiela Luk · Luk premýšľa — moduly nestavať; otvorené otázky a)–c) |
| 🧵 Skredderstuen | `/projekt skredderstuen` | 25. 12.: **Etsy strihy na mieru** — dokončené s Monikiným agentom ✅ · 20. 12.: mazivá vybrané (Super Lube 21030 z TOOLS, olej Sipmed 15 z amatec.no — Luk kúpi) · Luk zmeria dutinku cievky a čelo stola |
| 📚 Štúdium majetku | `/projekt majetok` | zapisovať oblasť + hodiny pri príjmoch; B2B zoznam sameie ⏸ |

## Spoločné — nedokončené
21. 🔴 **Viditeľnosť repozitára `moj-agent` na GitHube** — v AGENT.md je uvedený ako súkromný → Luk skontroluje: Settings → General → Danger Zone → Change visibility → Private.
13. 🧭 **Plán 2027** (`02_PRACA/PLAN_2027.md`, 30. 12.): návrh, čaká na Lukovo „áno“ → potom zoznam sameie + ponuka. Z `PLAN.md` stále chýbajú čísla pre Krok 0.
20. **Metricool — únik údajov (oznámenie 30. 12.):** možno meno, e-mail, telefón, platby, posledné 4 čísla karty; heslá a celé čísla kariet nie. Luk: zapnúť dvojstupňové overenie v Metricoole, neklikať na odkazy v podozrivých správach.
19. Higgsfield: kľúč z chatu zrušiť. Sprievodca: „pridať test do over.py“ — ponúknuť znova.

## Spoločné — pozor
- **Most chat → Iso (15. 12.):** v chate claude.ai „pre Isa: …“ → bod v dokumente „Pre Isa“ → okno ho pri štarte a `/rano` zaradí do pamäte (`07_SCHEMY/PRE_ISA.md`). Test OK.
- **Autopilot krok 1 (15. 12.):** naplánovaná úloha „Triedič pošty“ denne 8:46 Oslo — číta poštu, termíny zapíše do Google Kalendára, súhrn do mobilu; nič nemaže. Pomocný agent v oknách: `triedic-posty` („uprac poštu“). Pri zmene pravidiel upraviť aj úlohu.
- **Staré PR upratané (15. 12.):** 13 nezlúčených PR (#4–#54) prenesených do `main` v #270 a zatvorených; návrhové videá z #47 (~400 MB) ostali vo vetve `ccr-59849eec-ocwgzz`. Staré okná vľavo sa dajú mazať — pamäť je v repozitári.
- **Sieť (28. 12.):** prostredie má neobmedzený prístup na internet — staršie poznámky o blokovaných weboch neplatia (web e-shopu vracia 403 sám).
- Shopify Súbory (stagedUploadsCreate → curl POST → fileCreate) fungujú. `cdn.shopify.com`, živý web, lovdata.no, arbeidstilsynet.no, isokor.sk, brreg.no (web) sú z cloudu blokované (proxy 403); **povolené 15. 12.: data.brreg.no (API), 1881.no, proff.no, gulesider.no**.
- Gmail: prílohy sa od 10. 12. dajú stiahnuť (`download_gmail_attachment`). Mazanie pošty len po „áno“; dopyty klientov nemazať.
- Kalendár je v UTC; udalosti zadávať s pásmom Europe/Oslo.
- `shop.com`, `cloudflare-dns.com` z cloudu blokované; DNS čítať cez hlavičky e-mailu (Gmail RAW).
- Na konci okna VŽDY commit + push do `main` (z cloudu: vetva → PR → zlúčiť, Luk to schválil 28. 10.).
- **Pamäť po projektoch (6. 12.):** nové poznatky a úlohy zapisovať do `projekty/<projekt>.md`, nie sem. Sem len riadok v tabuľke. Iné okno, ktoré ešte píše po starom (dlhé body sem), presunie bod do projektu pri najbližšom `/odovzdaj`.

ĎALŠÍ KROK: otvor projekt (`/projekt <názov>`) — každý má svoj ĎALŠÍ KROK.
