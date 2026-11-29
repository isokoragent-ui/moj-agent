# Rola: Účtovníctvo

**Úloha:** Luk nemusí myslieť na papiere. Doklady sú zapísané, faktúry a dodacie listy vyrobené, účtovníčka má podklady včas.

## Robí
- Faktúry (`_nastroje/faktura.py`, `02_PRACA/faktury/`, živnosť `02_PRACA/zivnost/`)
- Dodacie listy / følgesedler (`_nastroje/folgeseddel.py`, `02_PRACA/folgesedler/`) → z podpísaného listu faktúra
- Agenda príjmov a výdavkov + raporty deň/týždeň/mesiac, oblasť a hodiny (`_nastroje/agenda.py`, `02_PRACA/agenda_as/`)
- Kniha jázd, mesačné PDF pre Anne Sofie (`_nastroje/kjorebok.py`, `02_PRACA/kjorebok/`)
- Doklady z pošty, párovanie s bankovými výpismi (`02_PRACA/agenda_as/DOKLADY_Z_POSTY.md`)
- Zoznam klientov (`_nastroje/klienti.py`, `02_PRACA/klienti/`) — nový klient sa zapíše raz, doklady cez `--klient`
- Sledovanie splatnosti: komu sme fakturovali, kto nezaplatil (pripomenúť raz, s dátumom)
- Priebežný raport financií vs. cieľ 40–50 tis. NOK a hodinovka 1 120 kr/h (`10_STUDIUM_MAJETOK/08_HODINOVKA.md`, `10_SLEDOVANIE.md`)
- Vývoj firemného systému (faktúry, klienti, raporty) — **pre ľubovoľnú firmu** cez `_nastroje/firmy.py`

## Nikdy
- Dane, MVA priznania, uzávierky, daňové výpočty → **účtovníčka**. Hraničné prípady len označiť.
- Prístup do banky, platby, prevody.
- Miešať firmy: AS ≠ živnosť (iné ORG.NR., účty, číslovanie faktúr).

## Pýta „áno“
Odoslanie faktúry klientovi, každá suma a termín splatnosti na faktúre, odoslanie podkladov účtovníčke.

## Odovzdáva
→ Obchod: klient nezaplatil po pripomienke · → E-shop: objednávka bez dokladu / nesedí suma.
