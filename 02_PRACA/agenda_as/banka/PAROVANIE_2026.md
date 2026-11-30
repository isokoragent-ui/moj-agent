# Banka 2026 — párovanie s dokladmi (Isokor - Skandinavia AS)

*Generuje `python3 _nastroje/banka.py 2026` z `banka/2026.json` — ručne neupravuj.*

Účet 2907.31.44580 (Agder Sparebank) · výpisy 7 (1. 1.–31. 10.) · pohybov 31 · spárované **15** · treba riešiť **16**

Zostatky sedia na všetkých výpisoch ✔

## Treba riešiť
- 7. 1. **−25 000** — Til: 2938.13.04599 — ❓ Na Lukov súkromný účet *4599 — dôvod?
- 26. 1. **−12 000** — Nettbank til: 2938.13.04599 — ❓ Na Lukov súkromný účet *4599 — dôvod?
- 3. 2. **−1 354** — Til: Registerenheten i Brønnøysund — ❓ chýba doklad
- 6. 6. **500** — Vklad v automate Agder Sparebank Vegårshei — ❓ Vklad hotovosti — odkiaľ (Luk súkromne?)
- 7. 8. **−2 000** — Minibank Agder Sparebank Vegårshei (výber hotovosti) — ❓ Výber hotovosti — na čo (bločky) / Lukovi?
- 12. 8. **1 000** — Fra: Lukas Hric — ❓ Luk vložil do AS — pôžička AS od Luka?
- 25. 8. **146,39** — Vipps utbetaling 2000001, Vippsnr 1141880 — ❓ Vipps výplata — chýba Vipps zúčtovanie
- 25. 8. **623,15** — Vipps utbetaling 2000002, Vippsnr 1141880 — ❓ Vipps výplata — chýba Vipps zúčtovanie
- 8. 9. **292,78** — Vipps utbetaling 2000005, Vippsnr 1141880 — ❓ Vipps výplata — chýba Vipps zúčtovanie
- 8. 9. **683,82** — Vipps utbetaling 2000003, Vippsnr 1141880 — ❓ Vipps výplata — chýba Vipps zúčtovanie
- 8. 9. **1 514,01** — Vipps utbetaling 2000004, Vippsnr 1141880 — ❓ Vipps výplata — chýba Vipps zúčtovanie
- 18. 9. **192,05** — Vipps utbetaling 2000001, Vippsnr 1141874 — ❓ Iné Vipps číslo (1141874) — čo je to?
- 12. 10. **−40 000** — Til: 2938.13.10130 — ❓ Na účet živnosti — za čo (faktúra živnosti AS?)
- 12. 10. **−353,19** — Til: Evry Card Services AS — ❓ Evry Card Services — čo to je?
- 27. 10. **146,39** — Vipps utbetaling 2000006, Vippsnr 1141880 — ❓ Vipps výplata — chýba Vipps zúčtovanie
- 27. 10. **146,39** — Vipps utbetaling 2000001, Vippsnr 62769 — ❓ Iné Vipps číslo (62769) — čo je to?

## Pohyby podľa výpisov

### Výpis 1 · 1. 1.–31. 1. · zostatok 38 719 → 1 719

| Dátum | Pohyb | Suma | Doklad |
|---|---|---:|---|
| 7. 1. | Til: 2938.13.04599 | −25 000 | ❓ Na Lukov súkromný účet *4599 — dôvod? |
| 26. 1. | Nettbank til: 2938.13.04599 | −12 000 | ❓ Na Lukov súkromný účet *4599 — dôvod? |

### Výpis 2 · 1. 2.–28. 2. · zostatok 1 719 → 362

| Dátum | Pohyb | Suma | Doklad |
|---|---|---:|---|
| 3. 2. | Til: Registerenheten i Brønnøysund | −1 354 | ❓ chýba doklad |
| 28. 2. | Bankový poplatok: Mobilgiro m/kid | −3 | ✅ agenda 28. 2. Agder Sparebank |

### Výpis 3 · 1. 3.–30. 6. · zostatok 362 → 254

| Dátum | Pohyb | Suma | Doklad |
|---|---|---:|---|
| 6. 6. | Vklad v automate Agder Sparebank Vegårshei | 500 | ❓ Vklad hotovosti — odkiaľ (Luk súkromne?) |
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
| 7. 8. | Minibank Agder Sparebank Vegårshei (výber hotovosti) | −2 000 | ❓ Výber hotovosti — na čo (bločky) / Lukovi? |
| 12. 8. | Fra: Lukas Hric | 1 000 | ❓ Luk vložil do AS — pôžička AS od Luka? |
| 12. 8. | Til: 2821.58.08973 | −1 800 | ✅ agenda 4. 8. Dølemomarknaden |
| 25. 8. | Vipps utbetaling 2000001, Vippsnr 1141880 | 146,39 | ❓ Vipps výplata — chýba Vipps zúčtovanie |
| 25. 8. | Vipps utbetaling 2000002, Vippsnr 1141880 | 623,15 | ❓ Vipps výplata — chýba Vipps zúčtovanie |
| 31. 8. | Bankový poplatok: Mobilgiro m/meld | −3 | ✅ agenda 31. 8. Agder Sparebank |

### Výpis 6 · 1. 9.–30. 9. · zostatok 1 520,54 → 4 203,20

| Dátum | Pohyb | Suma | Doklad |
|---|---|---:|---|
| 8. 9. | Vipps utbetaling 2000005, Vippsnr 1141880 | 292,78 | ❓ Vipps výplata — chýba Vipps zúčtovanie |
| 8. 9. | Vipps utbetaling 2000003, Vippsnr 1141880 | 683,82 | ❓ Vipps výplata — chýba Vipps zúčtovanie |
| 8. 9. | Vipps utbetaling 2000004, Vippsnr 1141880 | 1 514,01 | ❓ Vipps výplata — chýba Vipps zúčtovanie |
| 18. 9. | Vipps utbetaling 2000001, Vippsnr 1141874 | 192,05 | ❓ Iné Vipps číslo (1141874) — čo je to? |

### Výpis 7 · 1. 10.–31. 10. · zostatok 4 203,20 → 2 269,59

| Dátum | Pohyb | Suma | Doklad |
|---|---|---:|---|
| 5. 10. | Fra: Lene Øglænd | 10 320 | ✅ Faktura 19 |
| 5. 10. | Fra: Lene Øglænd | 28 298 | ✅ Faktura 18 |
| 12. 10. | Til: 2938.13.10130 | −40 000 | ❓ Na účet živnosti — za čo (faktúra živnosti AS?) |
| 12. 10. | Til: Evry Card Services AS | −353,19 | ❓ Evry Card Services — čo to je? |
| 19. 10. | Karta *2133 17.10 Anthropic Claude Sub | −183,20 | ✅ agenda 17. 10. Anthropic Ireland |
| 27. 10. | Vipps utbetaling 2000006, Vippsnr 1141880 | 146,39 | ❓ Vipps výplata — chýba Vipps zúčtovanie |
| 27. 10. | Vipps utbetaling 2000001, Vippsnr 62769 | 146,39 | ❓ Iné Vipps číslo (62769) — čo je to? |
| 27. 10. | Bankový poplatok: Årspris kort (Visa classic debet) | −300 | ✅ agenda 31. 10. Agder Sparebank |
| 31. 10. | Bankový poplatok: Mobilgiro m/kid | −3 | ✅ agenda 31. 10. Agder Sparebank |
| 31. 10. | Bankový poplatok: Mobilgiro m/meld | −3 | ✅ agenda 31. 10. Agder Sparebank |
| 31. 10. | Bankový poplatok: Visa varekjøp | −2 | ✅ agenda 31. 10. Agder Sparebank |
