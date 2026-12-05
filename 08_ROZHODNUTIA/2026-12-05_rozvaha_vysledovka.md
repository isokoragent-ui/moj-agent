# 2026-12-05 — Rozvaha (súvaha) ako hlavný pohľad na AS, výsledovka orientačne

**Rozhodnutie (Luk):** Firmu Isokor - Skandinavia AS sledujeme cez **rozvahu** — kompletnú, k ľubovoľnému dňu, aj do budúcna. Výsledovka je len orientačná (presnú robí účtovníčka).

**Ako:** `python3 _nastroje/rozvaha.py [dátum]` → `02_PRACA/agenda_as/reporty/ROZVAHA.md`; `rozvaha.py vysledovka` → `VYSLEDOVKA.md`.
Rozvaha sa skladá z existujúcich dát (výpisy, faktúry, agenda) — nič sa nezapisuje dvakrát. Ručne len `02_PRACA/agenda_as/rozvaha.json` (otváracia súvaha, akciový kapitál, zápočty, inventúra zásob). Každá rozvaha má kontrolu: VI na začiatku + výsledok = VI zo súvahy.

**Prečo:** výsledovka ukáže len zisk; rozvaha ukáže, kde peniaze reálne sú — pôžička Lukovi, depozit, peniaze na ceste v Shopify/Vipps, dlhy (MVA, dodávatelia, utlegg). Pre firmu na začiatku je to dôležitejšie než zisk.

**Zmena názvu:** starý `agenda.py prehlad` (príjmy/výdavky od 6. 11.) zapisoval do `ROZVAHA.md`, hoci súvaha nebol → teraz `reporty/PREHLAD.md`.

**Otvorené:** otváracia súvaha k 1. 1. 2026 je zatiaľ len banka 38 719 → doplniť z ročnej závierky 2025 (účtovníčka) vrátane akciového kapitálu.
