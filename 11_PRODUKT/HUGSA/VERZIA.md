# HUGSA — verzia 1.0 (návrh)

**Pripravené 29. 11. 2026.** Prvá verzia pre firmy.

## Čo je vnútri
- Pamäť agenta v priečinkoch `00`–`09`, pravidlá spolupráce s dôvodmi, kto je agent (`00_KODY/DUSA.md`)
- Príkazy `/nastav` `/rano` `/dennik` `/odovzdaj` `/schema` `/zlepsi` `/kontrola` `/tyzden` `/sprievodca`
- Strážcovia: tajomstvá nejdú do súborov ani do gitu, nebezpečné príkazy sú zablokované
- Nástroje na overovanie: `preveruj.sh`, `over.py`, `zaloha.sh`, `sprievodca.sh`

- **Firemné nástroje:** firmy (každá zvlášť), klienti, faktúry, dodacie listy, agenda a raporty
  (deň / týždeň / mesiac / obdobie DPH). Doklady v slovenčine, nórčine a angličtine, mena podľa firmy.
  Dane a priznania robí účtovník — agent pripravuje podklady.
