# POSTNORD KVITTERING → SHOPIFY OBJEDNÁVKA → AGENDA AS

**Kedy sa použije:** v pošte je nový e-mail „Kvittering“ od noreply.no@postnord.no. Agent ho spáruje **sám, bez pýtania** (Luk 8. 12. 2026 → `08_ROZHODNUTIA/2026-12-08_postnord_parovanie_samo.md`). Spúšťa sa pri `/rano` a pri otvorení okna účtovníctva.
**Naposledy prešla:** 2026-12-10 (#1051, transakcia 4322015)

## Kroky
1. Gmail: `from:noreply.no@postnord.no subject:Kvittering newer_than:7d` → každý `get_thread`. Z tela: dátum + čas (`Betalt tidspunkt`), `Transaksjons-ID`, `Ordrenummer`, adresát (meno, PSČ, mesto), suma bez MVA / MVA / s MVA, `Betalingsmåte`.
2. Duplicita: `grep "PostNord-<transakcia>" 02_PRACA/agenda_as/zaznamy/RRRR-MM.json` — ak je, preskoč.
3. Sendingsnummer je v e-maile „Ordrebekreftelse“ s tým istým `Ordrenummer`.
4. Shopify: posledné objednávky (`orders sortKey: CREATED_AT reverse`) → zhoda podľa `shippingAddress.name` + `zip`. Vytiahni: `totalPrice`, `totalTax`, `totalDiscounts`, `shippingLines`, `lineItems`, `transactions` (gateway, status SUCCESS, `fees`).
5. Zápis do `02_PRACA/agenda_as/zaznamy/RRRR-MM.json` (vzor: záznamy #1047–#1049):
   - výdavok PostNord: `kategoria: doprava`, `mva: 25`, `platba: firemna_karta` (VISA), `zdroj: faktura:PostNord-<transakcia>`, v popise e-shop #, objednávka, transakcia, čas, sendingsnr.
   - príjem e-shop (ak ešte nie je `shopify:#<číslo>`): `kanal: eshop`, suma s MVA, zľava a doprava v popise.
   - poplatok Shopify Payments (ak `fees`): `kategoria: poplatky`, `mva: 0`, `zdroj: shopify-poplatok:#<číslo>`. Pri Vipps poplatok nie je v Shopify → bod do Nedokončené.
6. `python3 _nastroje/agenda.py kontrola RRRR-MM` → `agenda.py den <dátum>` → `agenda.py prehlad` → `python3 _nastroje/rozvaha.py`.
7. Riadok do denníka + `projekty/uctovnictvo.md` → commit → PR → zlúčiť do main.
8. Lukovi jednou-dvoma vetami: čo sa spárovalo (dátum, suma, #objednávky).

## Pasce — čo nás už vypálilo
- ⚠️ Nový kvittering môže prísť **do existujúceho vlákna** (Gmail ich spája podľa predmetu) — hľadať podľa správ, nie vlákien; meno v kvitteringu môže byť dlhšie (Betzy Helene Røisgård = Helene Røisgård) → rozhoduje PSČ + priezvisko.
- ⚠️ Kvittering **nemá** číslo e-shop objednávky — páruje sa len cez meno + PSČ adresáta. Keď nesedí na žiadnu objednávku (súkromná zásielka, B2B, vzorka) → **nezapisovať**, opýtať sa Luka: „AS, živnosť, alebo súkromné?“ (KÓD #25).
- ⚠️ Viac objednávok na to isté meno → vyber podľa dátumu a stavu FULFILLED; keď to nie je jednoznačné, opýtaj sa.
- ⚠️ Platba cez Vipps/MobilePay: v Shopify je aj neúspešný pokus kartou s poplatkom — rátať len transakciu `SUCCESS` (#1048).
- ⚠️ Objednávky pred 2. 12. 12:47 majú v Shopify daň 0 → suma s MVA, MVA počíta agenda.
- ⚠️ Cena PostNord: od 1. 12. 77 kr (predtým 75) — beri sumu z kvitteringu, nie z hlavy.
- Prílohy sa od 10. 12. dajú stiahnuť (`download_gmail_attachment`) — predtým nešlo. Údaje PostNord sú aj v tele e-mailu; PDF zostáva v pošte ako doklad (štítok Faktúry/Na tlač).

## Čo agent spraví sám / kde čaká na moje „áno"
- sám: čítanie pošty a Shopify, zápis do agendy AS, raporty, rozvaha, commit do main.
- čaká: nejasná zhoda (iná firma, súkromná zásielka, viac kandidátov), mazanie či presúvanie e-mailov.
