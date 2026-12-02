# Banka 2026 — párovanie s dokladmi (Isokor - Skandinavia AS)

*Generuje `python3 _nastroje/banka.py 2026` z `banka/2026.json` — ručne neupravuj.*

Účet 2907.31.44580 (Agder Sparebank) · výpisy 9 (1. 1.–2. 12.) · pohybov 56 · spárované **53** · treba riešiť **3**

Zostatky sedia na všetkých výpisoch ✔

## Treba riešiť
- 2. 11. **10 000** — Fra: 2938 13 10130 (Lukas Hric Liten Husservice) — ❓ Zo živnosti do AS v deň platby depozitu — pôžička živnosti AS, alebo platba? (Luk)
- 11. 11. **2 000** — Fra: Lukas Hric (Brukskonto) — ❓ Od Luka do AS — splátka pôžičky (dlh 25 500)? (Luk)
- 16. 11. **1 500** — Fra: Lukas Hric (Brukskonto) — ❓ Od Luka do AS — splátka pôžičky (dlh 25 500)? (Luk)

## Doklady zaplatené z účtu, ktoré na výpisoch nie sú
- 1. 12. 1 313 — Vegårshei Eiendom 1 AS (`faktura:VegarsheiEiendom-184820056`)
- 2. 12. 77 — PostNord (`faktura:PostNord-4286400`)
- 2. 12. 77 — PostNord (`faktura:PostNord-4286417`)

## Pohyby podľa výpisov

### Výpis 1 · 1. 1.–31. 1. · zostatok 38 719 → 1 719

| Dátum | Pohyb | Suma | Doklad |
|---|---|---:|---|
| 7. 1. | Til: 2938.13.04599 | −25 000 | ✅ pôžička Lukovi z AS — Luk vráti do konca 2026 (Luk 30. 11.) |
| 26. 1. | Nettbank til: 2938.13.04599 | −12 000 | ✅ pôžička Lukovi z AS — Luk vráti do konca 2026 (Luk 30. 11.) |

### Výpis 2 · 1. 2.–28. 2. · zostatok 1 719 → 362

| Dátum | Pohyb | Suma | Doklad |
|---|---|---:|---|
| 3. 2. | Til: Registerenheten i Brønnøysund | −1 354 | ✅ agenda 3. 2. Brønnøysundregistrene |
| 28. 2. | Bankový poplatok: Mobilgiro m/kid | −3 | ✅ agenda 28. 2. Agder Sparebank |

### Výpis 3 · 1. 3.–30. 6. · zostatok 362 → 254

| Dátum | Pohyb | Suma | Doklad |
|---|---|---:|---|
| 6. 6. | Vklad v automate Agder Sparebank Vegårshei | 500 | ✅ Luk vložil hotovosť — vrátenie pôžičky (Luk 30. 11.) |
| 6. 6. | Til: Amili Collection AS | −535 | ✅ agenda 27. 4. RVO – Fondet for regionale ver |
| 30. 6. | Bankový poplatok: Innskudd i automat | −70 | ✅ agenda 30. 6. Agder Sparebank |
| 30. 6. | Bankový poplatok: Mobilgiro m/kid | −3 | ✅ agenda 30. 6. Agder Sparebank |

### Výpis 4 · 1. 7.–31. 7. · zostatok 254 → 3 554

| Dátum | Pohyb | Suma | Doklad |
|---|---|---:|---|
| 20. 7. | Fra: Audun Olimstad | 2 500 | ✅ Faktura 16 |
| 26. 7. | Fra: Svein Oddvar Nordberg | 800 | ✅ Faktura 17 |

### Výpis 5 · 1. 8.–31. 8. · zostatok 3 554 → 1 520,54

| Dátum | Pohyb | Suma | Doklad |
|---|---|---:|---|
| 7. 8. | Minibank Agder Sparebank Vegårshei (výber hotovosti) | −2 000 | ✅ hotovosť pre Luka — pripočítané k pôžičke (Luk 30. 11.) |
| 12. 8. | Fra: Lukas Hric | 1 000 | ✅ Luk vracia pôžičku do AS (Luk 30. 11.) |
| 12. 8. | Til: 2821.58.08973 | −1 800 | ✅ agenda 4. 8. Dølemomarknaden |
| 25. 8. | Vipps utbetaling 2000001, Vippsnr 1141880 | 146,39 | ✅ agenda 25. 8. Vipps |
| 25. 8. | Vipps utbetaling 2000002, Vippsnr 1141880 | 623,15 | ✅ agenda 25. 8. Vipps |
| 31. 8. | Bankový poplatok: Mobilgiro m/meld | −3 | ✅ agenda 31. 8. Agder Sparebank |

### Výpis 6 · 1. 9.–30. 9. · zostatok 1 520,54 → 4 203,20

| Dátum | Pohyb | Suma | Doklad |
|---|---|---:|---|
| 8. 9. | Vipps utbetaling 2000005, Vippsnr 1141880 | 292,78 | ✅ agenda 8. 9. Vipps |
| 8. 9. | Vipps utbetaling 2000003, Vippsnr 1141880 | 683,82 | ✅ agenda 8. 9. Vipps |
| 8. 9. | Vipps utbetaling 2000004, Vippsnr 1141880 | 1 514,01 | ✅ agenda 8. 9. Vipps |
| 18. 9. | Vipps utbetaling 2000001, Vippsnr 1141874 | 192,05 | ✅ agenda 18. 9. Vipps |

### Výpis 7 · 1. 10.–31. 10. · zostatok 4 203,20 → 2 269,59

| Dátum | Pohyb | Suma | Doklad |
|---|---|---:|---|
| 5. 10. | Fra: Lene Øglænd | 10 320 | ✅ Faktura 19 |
| 5. 10. | Fra: Lene Øglænd | 28 298 | ✅ Faktura 18 |
| 12. 10. | Til: 2938.13.10130 | −40 000 | ✅ čiastočná úhrada: Lukas Hric Liten Husservice (ž (52 000) |
| 12. 10. | Til: Evry Card Services AS | −353,19 | ✅ agenda 31. 8. EVRY Card Services AS (Tieto) |
| 19. 10. | Karta *2133 17.10 Anthropic Claude Sub | −183,20 | ✅ agenda 17. 10. Anthropic Ireland |
| 27. 10. | Vipps utbetaling 2000006, Vippsnr 1141880 | 146,39 | ✅ agenda 27. 10. Vipps |
| 27. 10. | Vipps utbetaling 2000001, Vippsnr 62769 | 146,39 | ✅ agenda 27. 10. Vipps |
| 27. 10. | Bankový poplatok: Årspris kort (Visa classic debet) | −300 | ✅ agenda 31. 10. Agder Sparebank |
| 31. 10. | Bankový poplatok: Mobilgiro m/kid | −3 | ✅ agenda 31. 10. Agder Sparebank |
| 31. 10. | Bankový poplatok: Mobilgiro m/meld | −3 | ✅ agenda 31. 10. Agder Sparebank |
| 31. 10. | Bankový poplatok: Visa varekjøp | −2 | ✅ agenda 31. 10. Agder Sparebank |

### Výpis 8 · 1. 11.–30. 11. · zostatok 2 269,59 → 812,77

| Dátum | Pohyb | Suma | Doklad |
|---|---|---:|---|
| 2. 11. | Fra: 2938 13 10130 (Lukas Hric Liten Husservice) | 10 000 | ❓ Zo živnosti do AS v deň platby depozitu — pôžička živnosti AS, alebo platba? (Luk) |
| 2. 11. | Til: Ragde Eiendom AS / Vegårshei Eiendom 1 AS — Depositum Vegårshei, leie av lokale | −11 000 | ✅ depozit za lokál Hovlandsveien 1, 1. časť (spolu 21 375) — záloha AS, nie náklad (Luk 2. 12.) |
| 9. 11. | Karta 9.11 JYSK N552 Arendal | −391 | ✅ agenda 9. 11. JYSK Arendal |
| 11. 11. | Fra: Lukas Hric (Brukskonto) | 2 000 | ❓ Od Luka do AS — splátka pôžičky (dlh 25 500)? (Luk) |
| 11. 11. | Karta 11.11 JYSK N607 Bamle Stathelle | −782 | ✅ agenda 11. 11. JYSK Stathelle (Bamble) |
| 12. 11. | Karta 11.11 JYSK N557 Larvik | −1 173 | ✅ agenda 11. 11. JYSK Larvik |
| 16. 11. | Karta 13.11 JYSK N552 Arendal | −777,40 | ✅ agenda 13. 11. JYSK Arendal |
| 16. 11. | Fra: Lukas Hric (Brukskonto) | 1 500 | ❓ Od Luka do AS — splátka pôžičky (dlh 25 500)? (Luk) |
| 16. 11. | Til: Ragde Eiendom AS / Vegårshei Eiendom 1 AS | −1 313 | ✅ agenda 4. 11. Vegårshei Eiendom 1 AS |
| 18. 11. | Vipps utbetaling 2000007, Vippsnr 1141880 | 1 984,50 | ✅ čiastočná úhrada: Vipps kasa (2 019,85) |
| 18. 11. | Karta *2133 17.11 Anthropic Claude Sub | −183,20 | ✅ agenda 17. 11. Anthropic Ireland |
| 23. 11. | Karta 20.11 JULA Arendal | −677 | ✅ agenda 20. 11. JULA Arendal |
| 23. 11. | Karta 20.11 Kjosavik AS (NorEngros) Arendal | −996,76 | ✅ agenda 20. 11. NorEngros Kjosavik Arendal |
| 25. 11. | Karta *2133 24.11 PostNord AS | −75 | ✅ agenda 24. 11. PostNord |
| 26. 11. | Fra: 9750 06 14955 FILIAL AF BANKING CIRCLE (Shopify Payments) | 340,02 | ✅ čiastočná úhrada: E-shop #1041 (349) |
| 26. 11. | Karta *2133 25.11 PostNord AS | −75 | ✅ agenda 25. 11. PostNord |
| 27. 11. | Fra: 9750 06 14955 FILIAL AF BANKING CIRCLE (Shopify Payments) | 340,02 | ✅ čiastočná úhrada: E-shop #1042 (349) |
| 30. 11. | Bankový poplatok: Mobilgiro m/meld | −3 | ✅ agenda 30. 11. Agder Sparebank |
| 30. 11. | Bankový poplatok: Mobilgiro m/kid | −3 | ✅ agenda 30. 11. Agder Sparebank |
| 30. 11. | Bankový poplatok: Visa varekjøp 5 trans. | −10 | ✅ agenda 30. 11. Agder Sparebank |
| 30. 11. | Bankový poplatok: Varekjøp 6 trans. | −12 | ✅ agenda 30. 11. Agder Sparebank |
| 30. 11. | Karta *2133 28.11 PostNord AS | −75 | ✅ agenda 28. 11. PostNord |
| 30. 11. | Karta *2133 28.11 PostNord AS | −75 | ✅ agenda 28. 11. PostNord |

### Výpis 9 · 1. 12.–2. 12. · zostatok 812,77 → 15 644,85

| Dátum | Pohyb | Suma | Doklad |
|---|---|---:|---|
| 1. 12. | Fra: Vegårshei kommune | 14 350 | ✅ Faktura 20 |
| 2. 12. | Betaling (Shopify Payments, výplata #1043 + #1044) | 482,08 | ✅ čiastočná úhrada: E-shop #1043 (248) |
