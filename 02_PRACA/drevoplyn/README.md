# Drevoplynový generátor (woodgas) — Luk 2026-12-27

- Luk chce vyrobiť drevoplynový generátor vo viacerých veľkostiach: menší na domáce použitie, väčší na elektrocentrálu.
- **Dokumentácia (princíp, rez, rozmery, kusovník, postup, prevádzka):** https://claude.ai/artifact/NAKr9KyzHkDtAu9nNweVqp
- Výpočet: `python3 02_PRACA/drevoplyn/vypocet.py` (iný motor: `vypocet.py <cm3> <ot/min> <hrdlo mm> <trysky>`)

| | S | M | L |
|---|---|---|---|
| hrdlo / motor | 40 mm / 196 cm³ | 60 mm / 389 cm³ | 90 mm / 2,0 l pri 1500 |
| výkon | 8 kW tepla alebo ~1 kWe | ~2,5 kWe | ~8,5 kWe |

## Otvorené
- Luk 27. 12.: má knihu na stavbu agregátu na drevoplyn (veľký, dá sa pripojiť aj na auto); **chce niečo menšie**. Agent navrhol: S, alebo na malú elektrinu splyňovač na drevené uhlie (skoro bez dechtu). Čaká: kúrenie alebo elektrina? + fotky strán s rozmermi z knihy na porovnanie.
- Odporúčanie agenta: prvý postaviť M. Luk ešte nerozhodol; aj to, či S má kúriť, alebo robiť elektrinu.
- Pred stavbou: DSB / brannvesen (výnimka pre domácu výrobu drevoplynu nenájdená), poisťovňa.
- Pred rezaním porovnať trysky s originálom tabuliek SERI (Table 5-2) — weby FAO a SERI sú z cloudu blokované, čítané len výňatky z vyhľadávania.
- Návrh prototypu, nič neodskúšané.
