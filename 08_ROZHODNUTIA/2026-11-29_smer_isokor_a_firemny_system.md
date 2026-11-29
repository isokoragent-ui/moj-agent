# Smer: rozvíjať to, čo robíme + paralelne firemný systém na predaj

*Rozhodnuté: 2026-11-29 (Luk), okno „AI služby / možnosti príjmu“*

## Čo
1. **Príjem = to, čo už robíme.** Služby a produkty Isokoru sú priorita; rozvíjať, trpezlivo. Cieľ: medzinárodná firma (NO → DK/SE).
2. **Paralelne budovať firemný systém**, ktorý sa dá neskôr predávať iným malým firmám:
   faktúry, dodacie listy, klienti, sledovanie financií, priebežné raporty.
3. **Hranica:** dane, výpočty a účtovné uzávierky robí **účtovník**. Agent pripravuje podklady a priebežné raporty, nič nepodáva.
4. Odložené: AI produktový obsah ako samostatný biznis, Fanvue, prompty, appka, osobný agent
   (→ `02_PRACA/AI_OBSAH_SLUZBA_PREHODNOTENIE_2026-11-29.md`).

## Prečo
Isokor služby dávajú 1 333–1 900 kr/h, AI služby pre iných podľa čísel z konzultácie pod alebo na hrane hodinovky 1 120 kr/h.
Firemný systém už z veľkej časti existuje (`_nastroje/faktura.py`, `folgeseddel.py`, `agenda.py`, `kjorebok.py`, `firmy.py`
— už teraz oddelene pre 2 firmy) a jeho vývoj šetrí Lukov čas hneď, predaj je bonus.

## Čo to znamená pre agenta
- Nové časti systému stavať **pre ľubovoľnú firmu** (nastavenie cez `firmy.py`, nič natvrdo pre Luka), dokumentovať tak, aby to vedel použiť cudzí človek.
- Isokor má prednosť pred vývojom systému, keď sa zrazia.
- Prvý predajný prípad neskôr: Skredderstuen (firma manželky) / známi podnikatelia — až keď systém beží Lukovi bez chýb.
