# Pamäť po projektoch — každé okno = jeden projekt

*Rozhodnuté: 2026-12-06 (Luk), návrh agenta*

## Čo
- `09_ODOVZDANIE/AKTUALNE.md` je už len **rozcestník**: tabuľka projektov (1 riadok stavu) + spoločné veci.
- Stav každého projektu je v `09_ODOVZDANIE/projekty/<projekt>.md`: O projekte (čo, súbory, schémy), Stav, Nedokončené, Pozor, Hotové, ĎALŠÍ KROK.
- Projekty: `eshop`, `marketing`, `uctovnictvo`, `hytteservice`, `b2b`, `hugsa`, `skredderstuen`, `majetok`.
- Luk na začiatku okna povie, čoho sa týka (alebo `/projekt <názov>`) → agent číta a zapisuje len ten projekt. `/odovzdaj` zapíše do projektu + 1 riadok do rozcestníka. `/rano`, `/tyzden`, `/kontrola` čítajú všetky projekty.

## Prečo
- Pri štarte každého okna sa načítavalo ~60 kB (celý AKTUALNE.md 65 kB) — drahé a pomalé, väčšina sa netýkala témy okna. Teraz ~3 kB + jeden projekt.
- Menej miešania tém (KÓD #25) a menej prepisovania cudzích bodov pri viacerých oknách naraz.

## Zavrhnuté
- Samostatný GitHub repozitár na každý projekt — pravidlá, schémy, nástroje a profil by sa museli kopírovať a rozchádzali by sa.

## Ako sa to robilo
- Celý pôvodný súbor rozdelený skriptom, každý riadok priradený práve jednému projektu, kontrola „nič nechýba“ prešla. Originál: `09_ODOVZDANIE/archiv/AKTUALNE_2026-12-06_pred_projektami.md`.
