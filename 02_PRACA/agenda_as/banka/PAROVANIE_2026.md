# Banka 2026 — párovanie s dokladmi (Isokor - Skandinavia AS)

*Generuje `python3 _nastroje/banka.py 2026` z `banka/2026.json` — ručne neupravuj.*

Účet 2907.31.44580 (Agder Sparebank) · výpisy 7 (1. 1.–31. 10.) · pohybov 31 · spárované **28** · treba riešiť **3**

Zostatky sedia na všetkých výpisoch ✔

## Treba riešiť
- 6. 6. **500** — Vklad v automate Agder Sparebank Vegårshei — ❓ Vklad hotovosti — odkiaľ (Luk súkromne?)
- 7. 8. **−2 000** — Minibank Agder Sparebank Vegårshei (výber hotovosti) — ❓ Výber hotovosti — na čo (bločky) / Lukovi?
- 12. 10. **−40 000** — Til: 2938.13.10130 — ❓ Úhrada faktúry živnosti → AS na 40 000 (Luk 30. 11.). Faktúru živnosti treba nájsť a zapísať (agenda AS výdavok + faktúry živnosti).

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
| 12. 10. | Til: 2938.13.10130 | −40 000 | ❓ Úhrada faktúry živnosti → AS na 40 000 (Luk 30. 11.). Faktúru živnosti treba nájsť a zapísať (agenda AS výdavok + faktúry živnosti). |
| 12. 10. | Til: Evry Card Services AS | −353,19 | ✅ agenda 31. 8. EVRY Card Services AS (Tieto) |
| 19. 10. | Karta *2133 17.10 Anthropic Claude Sub | −183,20 | ✅ agenda 17. 10. Anthropic Ireland |
| 27. 10. | Vipps utbetaling 2000006, Vippsnr 1141880 | 146,39 | ✅ agenda 27. 10. Vipps |
| 27. 10. | Vipps utbetaling 2000001, Vippsnr 62769 | 146,39 | ✅ agenda 27. 10. Vipps |
| 27. 10. | Bankový poplatok: Årspris kort (Visa classic debet) | −300 | ✅ agenda 31. 10. Agder Sparebank |
| 31. 10. | Bankový poplatok: Mobilgiro m/kid | −3 | ✅ agenda 31. 10. Agder Sparebank |
| 31. 10. | Bankový poplatok: Mobilgiro m/meld | −3 | ✅ agenda 31. 10. Agder Sparebank |
| 31. 10. | Bankový poplatok: Visa varekjøp | −2 | ✅ agenda 31. 10. Agder Sparebank |
