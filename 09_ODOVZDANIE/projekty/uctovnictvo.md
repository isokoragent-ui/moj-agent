# Projekt: Účtovníctvo (AS + živnosť)

*Otvára sa príkazom `/projekt uctovnictvo`. Agent v tomto okne číta len tento súbor + spoločné pravidlá; do `09_ODOVZDANIE/AKTUALNE.md` zapisuje len jeden riadok stavu.*

## O projekte
- **Čo:** Isokor Skandinavia AS a živnosť: agenda dokladov, faktúry, dodacie listy, banka a párovanie, Vipps, MVA, rozvaha, kniha jázd, pošta s dokladmi, raporty pre účtovníčku. ⚠️ Dve firmy nemiešať (KÓD #25).
- **Súbory:** `02_PRACA/agenda_as/`, `02_PRACA/zivnost/`, `02_PRACA/faktury/`, `02_PRACA/folgesedler/`, `02_PRACA/kjorebok/`, `02_PRACA/klienti/`; nástroje `_nastroje/agenda.py`, `faktura.py`, `banka.py`, `rozvaha.py`, `kjorebok.py`, `folgeseddel.py`, `firmy.py`, `klienti.py`
- **Schémy:** `07_SCHEMY/POSTNORD_KVITTERING_SHOPIFY.md` — PostNord kvittering → Shopify → agenda AS. **Robí sa samo bez pýtania** (Luk 8. 12.) pri `/rano` a pri otvorení tohto okna.

## Stav
**Naposledy:** 2026-12-18 (piatok) — #1053 (Birkeland, LMS rustfjerner, 248 s MVA, Vipps) spárovaná s PostNord 4353869 (17. 12., 77 kr), kvittering Na tlač. Predtým 15. 12.: #1052 (Hønefoss, 337,40) spárovaná s PostNord 4347041 (77 kr), kvittering Na tlač; F22 Vidas 5 200 **zaplatená** (hotovosť → Luk vložil na účet AS; vklad spárovať v mesačnom výpise, ktorý Luk pošle). Predtým 10. 12.: #1051 (Badepakken 349, Stokke, poplatok 8,98) spárovaná s PostNord 4322015 (16:46, 77 kr); predtým #1050 spárovaná s PostNord 4319494; do agendy AS Shopify 6. 12. (540,48, karta AS) a Entelios 5 671,28 (splatná 21. 12.). Pošta upratená (50 do koša, 15 dokladov Na tlač). Okno riešilo aj Fera 1★ Muggfjerner → zapísané v e-shope.
AS je v MVA od 6. 11. 2026 (25 %, termín každé 2 mesiace). Výpisy AS jan–nov spárované, december priebežne. Ďalšia faktúra AS = **č. 23**.

## Nedokončené — pokračovať tu
0n. ⏸ (po Novom roku) 🏠 **Nájom február 2027 — faktúra 184820067 CHYBNÁ** (prišla 14. 12., 15 375 kr, splatná 1. 2. 2027): rovnaká chyba ako január #7 (riadok „Husleie Næring 3 750“ navyše, chýba zľava). **Netlačiť, neevidovať, neplatiť** → Luk reklamuje (koncept agent pripraví po „áno“). **Luk 15. 12.:** januárovú reklamoval Edvardovi (majiteľ, s ním uzavretá zmluva) už 2× — sľúbil, že sa vráti, odpoveď nedošla. Faktúra = plný nájom 7 500 + polovičný 3 750 + spoločné 1 050 (+MVA); správne má byť len polovičný + spoločné = 6 000 kr s MVA. Chybnú na splatnosť nezaplatí, má doklady o reklamácii. Ak to neopravia: zvažuje odísť koncom februára (depozit 2 plné mesiace 21 375 kr). ⚠️ Pozor zo zmluvy (`02_PRACA/NAJOM_VEGARSHEI_ANALYZA_2026-11-01.md`): §21 zakazuje zadržať/započítať nájom, výpoveď najskôr od 1. 7. 2027 + 12 mes. → odchod vo februári bez ich podstatného porušenia = riziko, že si nárokujú nájom a podržia depozit. Agent navrhol: zaplatiť nesporných 6 000 kr na splatnosť + písomne poprieť zvyšok. **Luk 15. 12. (rozhodnutie): ⏸ rieši až po Novom roku.** Jeho postoj: dve reklamácie bez reakcie + ďalšia chybná faktúra = porušujú dohodu oni; odchod je páka, nie cieľ — chce, aby začali dodržiavať zmluvu. Po Novom roku: agent pripraví 3. písomnú reklamáciu po nórsky (výpočet §29, lehota, dobropis) → Luk schváli a pošle. Opravená januárová stále neprišla. (Nájom december 184820056 — 1 313 kr zaplatené 1. 12., Luk 15. 12.)
0p. 📦 **PostNord balík od Anne Kristin Torp Opseth** čaká na ESSO Vegårshei — vyzdvihnúť **do 26. 12.** (kód v e-maile 18. 12.).
0s. ✍️ **Signant / účtovník** — podpísané „Bank og autobankavtale“ stiahnuť a uložiť **do 13. 1. 2027** (odkaz v e-maile). 📅 v kalendári.
0. 🧾 **EHF od 1. 1. 2027** (Luk 10. 12.): bokføringspliktig firma musí posielať e-faktúru (EHF/Peppol) firmám, ktoré sú v registri ELMA (kommune, Esso, väčšie firmy) — PDF e-mailom tam už nestačí. Výnimka: obrat < 50 000 kr/rok (platí len ak systém EHF nevie). Prijímať povinne až od 2030. Náš `faktura.py` robí len PDF → **treba fakturačný systém s EHF** (Fiken, Tripletex, Conta…). Najprv zistiť, aký systém používa účtovníčka → potom faktúry AS (od č. 23) vystavovať tam; `faktura.py` ostáva pre zákazníkov mimo ELMA. Overiť aj živnosť (obrat, B2B zákazníci). Zdroj: skatteetaten.no „Plikt til å sende e-faktura fra 1. januar 2027“.
1. 📊 **Rozvaha AS** (`python3 _nastroje/rozvaha.py [dátum]` → `02_PRACA/agenda_as/reporty/ROZVAHA.md`): Luk pošle **ročnú závierku 2025** (aspoň akciový kapitál) → doplniť otváraciu súvahu v `02_PRACA/agenda_as/rozvaha.json`. Inventúra zásob k 31. 12. Pri každom doklade/výpise prepočítať.
2. 💰 **Platby a faktúry:** F21 Esso 400 kr — zaplatí neskôr (Luk hovoril 2. 12.) · F22 Vidas 5 200 ✅ zaplatená (15. 12., hotovosť vložená na účet) · **pripomienky nepripravovať** (Luk 2. 12.). F20 kommune: meno objednávateľa + EHF otvorené.
3. ⛽ **Esso — Følgeseddel 1** (15× Antifog, 750 kr s MVA): Luk vytlačí 2×, Esso podpíše „Varene mottatt“ → `python3 _nastroje/folgeseddel.py 1 --faktura` → PDF po „áno“. Pätičku (NO veta) Luk ešte neschválil.
4. 🏦 **Pôžička Lukovi 12 000** (AS → Luk) — vráti do konca 2026; ⚠️ pôžička akcionárovi = v Nórsku zdanená ako dividenda → Luk preberie s účtovníčkou pred 31. 12.
5. 🔁 **Faktúra živnosť → AS ~13 500** (november) — Luk vystaví → zapísať do oboch firiem.
6. 💶 **Google Workspace 16,20 € (živnosť, nov)** — v agende so sumou 0 NOK; Luk pošle screenshot sumy.
7. 📬 **Doklady na tlač** — štítok Faktúry/Na tlač = 17 vlákien (15. 12. +PostNord 4347041, 18. 12. +4353869) / 12 PostNord kvitteringov (prehľad `02_PRACA/agenda_as/DOKLADY_Z_POSTY.md` #1–#10): nájom 184820055 + 056, Shopify 6. 11. a 6. 12., Anthropic 17. 10. a 17. 11., Entelios, 11× PostNord kvittering. Luk povie „vytlačené“ → agent preloží do Faktúry/Vytlačené. Opravená faktúra 184820062 od Vegårshei — čakáme. Shopify už platí kartou AS (6. 12.) ✅. Bloček Jula 9. 11. → živnosť. Returlapp od Liny (9. 12.) = štítok na zásielku, tlačí Luk mimo faktúr.
7b. ⚡ **Entelios 5 671,28 splatná po 21. 12. 2026** (KID 20751897000100014, účet 1503 96 36422) — Luk zaplatí z účtu AS; po zaplatení nič meniť (zapísané ako firemny_ucet). Spotreba 1 529 kWh/mesiac pri 2,44 kr/kWh — skontrolovať zmluvu (cena vysoká). **17. 12. prepočet:** všetko spolu 3,71 kr/kWh s MVA (2,97 bez); benzínový agregát by stál ~12–19 kr/kWh (18–29 tis. kr/mes.) → nevýhodný. Úspora je v zmluve: kraft 2,44 kr/kWh je vysoká → Luk pošle zmluvu / Min side Entelios, agent porovná (strompris.no).
8. 🔨 **Živnosť** (`02_PRACA/zivnost/README.md`): ďalšia faktúra podľa Lukových údajov; raporty — nedeľa týždenný, 1. v mesiaci mesačný (`agenda.py … --firma zivnost`); rozpočet po 1. 1. 2027.
9. 🚗 **Kniha jázd** (`02_PRACA/kjorebok/`): Luk doplní km k 9. 11. (Arendal) a 11. 11. (Bamble + Larvik) podľa GPS; nové jazdy diktuje priebežne; 1. deň v mesiaci PDF za predošlý mesiac pre účtovníčku.
9a. 🚗 **Jazdy 22. 12.:** zapísané po 21. 12. Vegårshei ↔ Sandefjord, 266 km, stretnutie s klientom (AS); **chýba meno klienta** → doplniť `besokt`. **Pravidelné cesty domov ↔ Myra (dielňa/obchod) od začiatku novembra NEZAPÍSANÉ:** podľa README knihy jázd cesta z domu do práce do nej nepatrí; Luk ich chce evidovať (každý deň tam a späť, niektoré dni v týždni 2×, aj soboty) → čaká na to, čo na Myre robí a či ide o firemné jazdy, potom km a presné dni.
10. 📲 **Poplatok Vipps za #1048 a #1053** — príjem 248 kr zapísaný bez poplatku; po výplate Vipps (Luk pošle výpis/salgsrapport) doplniť záznam `vipps-poplatok`.
11. 🗓 **~8. 1. 2027 spýtať sa Luka**, či párovanie PostNord spraviť naplánovanou úlohou (ak dovtedy pôjde čisto).

## Pozor (čo by ďalšieho vypálilo)
- **Triedič pošty beží denne 8:46** (naplánovaná úloha, od 15. 12.): súhrn pošty do mobilu + termíny sám zapisuje do Google Kalendára. Nemaže ani neštítkuje — to robí okno po „áno“. Pravidlá sú v texte úlohy (nevidí repozitár) → `04_RUTINY/AUDIT_AUTOMATIZACII.md`.
- Gmail: vlákno, ktoré Gmail medzitým označil ako spam, sa nedá presunúť do koša (`trash_thread` → „can't use spam threads“) — nechať, zmizne samo.
- Prílohy z Gmailu sa dajú stiahnuť (`download_gmail_attachment`) → faktúry čítať z PDF (`pdftotext -layout`).
- **Dve firmy — nemiešať (KÓD #25):** živnosť = `--firma zivnost` (ORG.NR. 912689441, účet 2938 13 10130), bez prepínača = AS. Nejasné → „živnosť, alebo AS?“. Faktúra živnosti pre AS = príjem v živnosti **aj** výdavok v AS.
- **Karty:** AS *4580 = účet, *2133 = karta; *4599 súkromná; Visa *6155 živnosť. Dlhy medzi firmami: AS → Luk 940 (utlegg), AS → živnosť 530,93 (Shopify).
- **Agenda AS:** suma s MVA (ako na bločku); faktúry a jazdy do `agenda_as/` nezapisovať (počítajú sa z `faktury/` a `kjorebok/`); e-shop so `zdroj: shopify:#číslo` (duplicity). Objednávky pred 2. 12. 12:47 majú v Shopify daň 0 → MVA sa počíta v agende.
- **Vipps:** produktrapport nemá dátumy → MVA rozdeľovať podľa transakcií (`02_PRACA/agenda_as/vipps/transakcie_2026.json`); starý `Vipps_produktrapport_…pdf` netlačiť.
- **Meno účtovníčky nikdy do generovaných dokumentov** — len „účtovníčka“.
- PostNord od 1. 12. **77 kr** (predtým 75). Kvittering chodí e-mailom (noreply.no@postnord.no) → adresát a e-shop # sa dajú spárovať so Shopify.
- E-shop objednávka môže byť zaplatená cez **Vipps/MobilePay** (nie Shopify Payments) — over `transactions` (status SUCCESS); poplatok vtedy nie je v Shopify, ale vo výplate Vipps.

## Hotové (súhrn)
- **18. 12.:** #1053 ↔ PostNord 4353869 (Marcus Jansen, Birkeland; 248 kr Vipps, PostNord 77 kr) v agende AS.
- **15. 12. večer:** balík PostNord (od Torhild Johansen) vyzdvihnutý na ESSO Vegårshei ✅.
- **15. 12.:** #1052 (Christine Bjørnstad, Hønefoss; 2× Fett- og flekkfjerner, 337,40 s MVA, zľava 59,60, poplatok 8,75) ↔ PostNord 4347041 (15:56, 77 kr, sendingsnr. 70581500533746015) — v agende AS; kvittering štítok Faktúry/Na tlač (teraz 16 vlákien). F22 Vidas = 5 200 kr (4. 11., bez MVA) stále vystavená.
- **10. 12.:** #1051 ↔ PostNord 4322015; #1050 ↔ PostNord 4319494; Shopify 6. 12. a Entelios zapísané; pošta upratená — 50 vlákien v koši, v doručenej 39 (doklady, výplaty, Lina); Aker/PayPal/Ekra Luk vybavil.
- **8. 12.:** párovanie PostNord → Shopify bez pýtania (schéma + `/rano`). PostNord 77 kr (4312785) + e-shop #1049 (218,20 s MVA, zľava 20 % Ukens produkt) + poplatok Shopify 6,36.
- **7. 12.:** PostNord 77 kr (transakcia 4303884) + príjem e-shop #1048 (248 kr s MVA, Vipps) v agende AS.
- **11.–19. 11.:** agenda AS, faktúry AS (PDF v Lukovom vzhľade), živnosť oddelená (`--firma zivnost`), kniha jázd, dodacie listy, Faktura 20 (kommune) a 21 (Esso).
- **30. 11.–3. 12.:** výpisy AS jan–nov spárované (`banka.py`), Vipps rozpis podľa transakcií, Faktura 22 zapísaná, statusrapport pre účtovníčku (NO, PDF), PostNord bločky, e-shop objednávky #1041–#1047 so Shopify poplatkami, MVA v Shopify zapnutá a overená.
- **5. 12.:** rozvaha a výsledovka AS (`rozvaha.py`) — VI 39 895,18 k 5. 12.

ĎALŠÍ KROK: Luk povie „vytlačené“ → 17 vlákien z Faktúry/Na tlač preložiť do Faktúry/Vytlačené; Entelios zaplatiť do 21. 12.; Luk pošle mesačný výpis → spárovať (aj vklad Vidas 5 200); závierka 2025 → otváracia súvaha.
