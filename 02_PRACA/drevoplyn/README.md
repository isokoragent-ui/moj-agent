# Drevoplynový generátor (woodgas) — Luk 2026-12-27

- Luk chce vyrobiť drevoplynový generátor vo viacerých veľkostiach: menší na domáce použitie, väčší na elektrocentrálu.
- **Dokumentácia (princíp, rez, rozmery, kusovník, postup, prevádzka):** https://claude.ai/artifact/NAKr9KyzHkDtAu9nNweVqp
- Výpočet: `python3 02_PRACA/drevoplyn/vypocet.py` (iný motor: `vypocet.py <cm3> <ot/min> <hrdlo mm> <trysky>`)

| | S | M | L |
|---|---|---|---|
| hrdlo / motor | 40 mm / 196 cm³ | 60 mm / 389 cm³ | 90 mm / 2,0 l pri 1500 |
| výkon | 8 kW tepla alebo ~1 kWe | ~2,5 kWe | ~8,5 kWe |

## Otvorené
- **⏸ Zadanie na neskôr (Luk 27. 12. večer): spraviť novú dokumentáciu na MENŠÍ generátor na pohon malých benzínových motorov** ako energetickú rezervu. Dreva má Luk veľmi veľa → palivo je drevo. Kniha na veľký agregát je roky požičaná, nepočítať s ňou.
  - Smer: vychádzať z veľkosti S (196 cm³, ~1 kWe); zvážiť aj dvojstupňovo: z dreva vypáliť uhlie → malý splyňovač na uhlie (takmer bez dechtu, no stratí sa veľká časť energie dreva; pri nadbytku dreva to nevadí).
  - Pred návrhom zistiť: aký motor/centrálu má (cm³, otáčky).
- Pred stavbou: DSB / brannvesen (výnimka pre domácu výrobu drevoplynu nenájdená), poisťovňa.
- Pred rezaním porovnať trysky s originálom tabuliek SERI (Table 5-2) — weby FAO a SERI sú z cloudu blokované, čítané len výňatky z vyhľadávania.
- Návrh prototypu, nič neodskúšané.
