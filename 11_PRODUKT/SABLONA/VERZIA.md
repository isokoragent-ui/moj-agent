# FIREMNÝ MOZOG — verzia 1.0 (návrh)

**Pripravené 29. 11. 2026.** Prvá verzia pre firmy.

## Čo je vnútri
- Pamäť agenta v priečinkoch `00`–`09`, pravidlá spolupráce s dôvodmi, kto je agent (`00_KODY/DUSA.md`)
- Príkazy `/nastav` `/rano` `/dennik` `/odovzdaj` `/schema` `/zlepsi` `/kontrola` `/tyzden` `/sprievodca`
- Strážcovia: tajomstvá nejdú do súborov ani do gitu, nebezpečné príkazy sú zablokované
- Nástroje na overovanie: `preveruj.sh`, `over.py`, `zaloha.sh`, `sprievodca.sh`

## Čo príde v ďalšej verzii
- Firemné nástroje: zoznam klientov, faktúry, dodacie listy, agenda príjmov a výdavkov, priebežné raporty
  (dane a uzávierky robí účtovník — agent pripravuje podklady)
