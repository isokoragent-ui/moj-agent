# Inventár — čo ide do produktu

✅ = všeobecné, dá sa preniesť · 🔧 = treba zovšeobecniť (sú v tom Lukove údaje) · ❌ = osobné, nikdy · ❓ = z kurzu — **smie sa inštalovať ďalej** (Luk 29. 11.), preniesť, len odstrániť Lukove úpravy

## Nástroje (`_nastroje/`) — naše
| Nástroj | Stav | Poznámka |
|---|---|---|
| `firmy.py` | ✅ v HUGSA | výborný základ: viac firiem oddelene; firmy presunúť do nastavovacieho súboru |
| `faktura.py` | ✅ v HUGSA | vzhľad podľa Lukovej šablóny, údaje firmy natvrdo → brať z nastavenia firmy |
| `folgeseddel.py` | ✅ v HUGSA | to isté; z podpísaného listu faktúra — silná funkcia |
| `agenda.py` | ✅ v HUGSA | príjmy/výdavky, raporty, oblasť + hodiny, rozpočet |
| `kjorebok.py` | ✖ | nórska kniha jázd — pre NO firmy |
| `tilsynslogg.py` | 🔧 | výklenok (chaty) — voliteľný modul |
| `klienti.py` | ✅ v HUGSA | postavený všeobecne 29. 11. — preniesť spolu s faktúrami |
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

## Prenos firemných nástrojov — 29. 11. 2026
V HUGSA nové, všeobecné verzie: `firmy.py` (priečinok na firmu), `doklady.py` (písmo pre Mac/Win/Linux, texty sk/no/en),
`klienti.py`, `faktura.py`, `dodaci_list.py` (= folgeseddel), `agenda.py` (obdobie DPH 1/2/3 mesiace, bez knihy jázd).
Lukove nástroje v `_nastroje/` ostávajú bez zmeny. Kniha jázd do HUGSA nepatrí (firmy majú GPS, účtovník dáta) — Luk 29. 11. Tilsynslogg = možno neskôr ako voliteľný modul.
**Ďalší doplnok: evidencia pracovného času** (začiatok/koniec, projekt, pauzy, raport).
