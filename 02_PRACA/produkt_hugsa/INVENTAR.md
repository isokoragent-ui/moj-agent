# Inventár — čo ide do produktu

✅ = všeobecné, dá sa preniesť · 🔧 = treba zovšeobecniť (sú v tom Lukove údaje) · ❌ = osobné, nikdy · ❓ = z kurzu — **smie sa inštalovať ďalej** (Luk 29. 11.), preniesť, len odstrániť Lukove úpravy

## Nástroje (`_nastroje/`) — naše
| Nástroj | Stav | Poznámka |
|---|---|---|
| `firmy.py` | 🔧 | výborný základ: viac firiem oddelene; firmy presunúť do nastavovacieho súboru |
| `faktura.py` | 🔧 | vzhľad podľa Lukovej šablóny, údaje firmy natvrdo → brať z nastavenia firmy |
| `folgeseddel.py` | 🔧 | to isté; z podpísaného listu faktúra — silná funkcia |
| `agenda.py` | 🔧 | príjmy/výdavky, raporty, oblasť + hodiny, rozpočet |
| `kjorebok.py` | 🔧 | nórska kniha jázd — pre NO firmy |
| `tilsynslogg.py` | 🔧 | výklenok (chaty) — voliteľný modul |
| `klienti.py` | ✅ | postavený všeobecne 29. 11. — preniesť spolu s faktúrami |
| `sameie_agder.py` | ❌ | Lukov obchodný zoznam |
| `preveruj.sh`, `over.py`, `zaloha.sh`, `najdi_mozog.sh` | ❓ | z kurzu |

## Pravidlá a roly
| Časť | Stav |
|---|---|
| `00_KODY/ROLE/` (Účtovníctvo, Marketing, E-shop, Obchod) | 🔧 návrh, odkazuje na Lukove cesty |
| `00_KODY/KODY_SPOLUPRACE.md`, `DUSA.md` | ❓ základ z kurzu; naše doplnky (napr. pasca Shopify v KÓDE #4) ✅ |
| Hranica „dane robí účtovník“ | ✅ |

## Schémy (`07_SCHEMY/`)
| Schéma | Stav |
|---|---|
| `ZALOHA_PRED_ZASAHOM.md`, `ZVEREJNENIE_TEMY.md`, `OBRAZKY_PRE_WEB.md` | 🔧 Shopify — všeobecné postupy, Lukove ID odstrániť |
| `PRISPEVOK_SOCIALNE_SIETE.md`, `NEDELNY_EMAIL.md`, `OVERENIE_DOMENY_EMAIL.md` | 🔧 |
| `NAPLANOVANA_ULOHA.md`, `NOVY_PRISTUP.md`, `UPRAVA_VIDEA.md` | 🔧 |
| `ETIKETA_NA_FLASU.md`, `NOVA_SLUZBA_NA_WEB.md` | ❌/🔧 špecifické pre Isokor |

## Nikdy do produktu
`01_JA/`, `02_PRACA/` (dáta), `05_PRISTUPY/`, `06_DENNIK/`, `08_ROZHODNUTIA/` (Lukove), `09_ODOVZDANIE/`, `10_STUDIUM_MAJETOK/`, `_inbox/`.
