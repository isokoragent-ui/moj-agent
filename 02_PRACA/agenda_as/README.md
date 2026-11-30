# Agenda firmy — Isokor - Skandinavia AS

*Založené 11. 11. 2026. Jedno miesto, kde vidno, ako firma ide: čo sa kúpilo,
predalo, najazdilo a urobilo — a z toho denné, týždenné a mesačné raporty.*

## Ako to funguje
1. **Luk diktuje** kedykoľvek počas dňa: „Kúpil som v Jule vysávač na dielňu za 1 249, firemnou kartou, bloček mám.“
2. **Agent zapíše** záznam do `zaznamy/RRRR-MM.json`, zopakuje ho jednou vetou a pri nejasnosti sa spýta (jedna otázka).
3. **Doklady:** Luk môže bloček poslať ako fotku (agent z nej prečíta obchod, dátum, sumu, MVA, položky) alebo nadiktovať. **Fotky sa neukladajú** — papierové bločky a faktúry (aj vytlačené vlastné faktúry) Luk fyzicky odovzdáva **Anne Sofie každé 2 mesiace** pri MVA priznaní. V zázname je len `"doklad": true/false` (papier mám / nemám). Agent sa pýta len na to, čo na bločku nie je: platba (firemná karta / súkromne) a pri nejasnom nákupe účel.
4. **Raporty:** `python3 _nastroje/agenda.py den|tyzden|mesiac|termin [dátum]` → `reporty/…`
   **Priebežná rozvaha:** `python3 _nastroje/agenda.py prehlad` → `reporty/ROZVAHA.md` (všetko od 6. 11. 2026 po dnes + koľko MVA sa zatiaľ nazbieralo v aktuálnom termíne).
5. Commit + push → vidno to v každom okne.

## Kam čo patrí (nič sa nezapisuje dvakrát)
| Čo | Kam | Raport to berie odtiaľ |
|---|---|---|
| Výdavky (nákupy, palivo, reklama, poplatky…) | `zaznamy/` typ `vydavok` | ✔ |
| Predaj v obchode Myra, Vipps/hotovosť za služby | `zaznamy/` typ `prijem` | ✔ |
| E-shop objednávky | `zaznamy/` typ `prijem`, kanál `eshop`, `zdroj: shopify:#číslo` — **agent ich stiahne zo Shopify**, Luk ich nediktuje | ✔ |
| Faktúry | `02_PRACA/faktury/` — **sem nie** | ✔ (príjem + nezaplatené) |
| Jazdy, km | `02_PRACA/kjorebok/` — **sem nie** | ✔ |
| Marketing, stretnutia, predajné aktivity | `zaznamy/` typ `aktivita` (náklad na reklamu zvlášť ako `vydavok` / `marketing`) | ✔ |

## Čo je v raporte
Príjmy a výdavky bez MVA, **výsledok**, MVA na odvod, km · porovnanie s predchádzajúcim obdobím
(deň → rovnaký deň pred týždňom, týždeň → minulý týždeň, mesiac → minulý mesiac) · príjmy podľa kanála
(e-shop / obchod / služby / faktúry) · výdavky podľa kategórie · aktivity · mesačne aj **% z cieľa 40–50 tis.**
· sekcia **Treba riešiť**: výdavky bez dokladu, zaplatené súkromne (firma dlhuje Lukovi), nezaplatené faktúry, jazdy bez km.

## Rytmus
- **Denne** (večer, keď Luk nadiktuje deň): denný raport, krátko v chate.
- **Týždenne** (nedeľa, spolu s `/tyzden`): týždenný raport + čo z toho plynie pre marketing na ďalší týždeň.
- **Mesačne** (1. deň mesiaca): mesačný raport + kjørebok PDF pre Anne Sofie.
- **Každé 2 mesiace** (MVA termín: jan–feb, mar–apr, máj–jún, júl–aug, sep–okt, nov–dec): termínový raport + kontrola, že ku každému výdavku je papierový doklad → Luk odovzdá Anne Sofie.
- **ROZVAHA.md** sa prepíše pri každom zápise — vždy aktuálna.

## Pasce
- **Meno účtovníčky nikdy do raportov, PDF ani iných generovaných dokumentov** (Luk 11. 11.) — vždy len „účtovníčka“. Doklady AS a živnosti idú v **oddelených obálkach**.
- **Suma sa zapisuje VRÁTANE MVA** (ako je na bločku); skript si MVA vyráta. Sadzba podľa kategórie (`nastavenie.json`); `strava` má 0 (väčšinou bez odpočtu).
- **MVA od 6. 11. 2026.** Nákupy a predaje pred týmto dňom sa rátajú bez MVA. Obdobie do 5. 11. (aj Faktura 19) má účtovníčka; **od 19. 11. Luk chce evidovať aj doklady AS z roku 2026 pred MVA** → do `zaznamy/RRRR-MM.json` podľa dátumu faktúry, `mva` podľa dokladu (väčšinou 0). ROZVAHA (od 6. 11.) ich nezapočíta, mesačné raporty áno.
- **Zaplatené súkromne** (`platba: sukromne`) = utlegg — firma to musí Lukovi vrátiť.
- **Bez papierového dokladu** Anne Sofie výdavok neuzná → agent pripomína v každom raporte, kým Luk nepovie, že papier má.
- **Bloček z fotky: `zdroj` = `blocek:<obchod>-<číslo bločku>`** (napr. `blocek:JYSK-0052-2514`) — musí byť unikátny, inak `kontrola` hlási duplicitu. Platba AS = **jedna karta, jeden účet** (Luk 24. 11.): *2133 = koniec čísla karty AS, *4580 = koniec čísla účtu AS (BankAxept ho tlačí na bloček, napr. „******4580-1“). Neznáme *5802 na bločku JULA 20. 11. — platba odišla z účtu AS, berie sa ako AS. Ďalej: *4599 = súkromná, Visa *6155 = živnosť (Luk 19. 11.). Shopify patrí od 19. 11. AS (doteraz platené kartou živnosti *6155).
- E-shop: pred zápisom skontrolovať `zdroj` (číslo objednávky) — `agenda.py kontrola` hlási duplicity.
- Výsledok v raporte je **pred daňou a pred Lukovou mzdou** — nie je to „čisté do vrecka“.
- Agent nemá a nežiada prístup do banky — čísla sú len z diktovania, Shopify a faktúr.

## Oblasť a hodiny pri príjmoch (od 2026-11-20, Luk „áno“)
- K príjmu v agende **aj k faktúre** (`02_PRACA/faktury/data/<č>.json`, najvyššia úroveň) sa dajú pridať 2 nepovinné polia: `oblast` (zoznam v `nastavenie.json` → `oblasti`) a `hodiny` (spolu práca + cesta, všetci ľudia).
- Raport týždeň/mesiac/prehľad potom ukáže **„Príjmy podľa oblasti“ so zárobkom na hodinu** a porovná ho s hranicou `hranica_kr_h` (1 119 kr/h bez MVA, `10_STUDIUM_MAJETOK/08_HODINOVKA.md`).
- Platí rovnako pre živnosť (`--firma zivnost`). Agent sa pri zápise príjmu zo služby spýta na oblasť a hodiny, ak ich Luk nepovie.

## Banka — výpisy a párovanie (od 2026-11-30)
- Výpisy z účtu AS (Agder Sparebank 2907.31.44580) sa prepisujú do `banka/<rok>.json` (fotky sa neukladajú).
- `python3 _nastroje/banka.py 2026` → overí, že zostatky sedia (začiatok + pohyby = koniec), a spáruje každý pohyb s dokladom → `banka/PAROVANIE_<rok>.md` so zoznamom **Treba riešiť**.
- Pole `par`: `faktura:<č.>` (naša faktúra), `zdroj` záznamu v agende (napr. `faktura:RVO-924994`), `regnskapsbilag:<mesiac>` (bankové poplatky — sú aj v agende ako `poplatky`), `vysvetlene:<text>` (Luk vysvetlil, napr. prevod).
- Pasca: na výpise sa líši **Rentedato** a **Bokført** — zapisuje sa Bokført.
- **E-shop pred 6. 11. 2026 = príjem živnosti** (výplaty Shopify šli na účet živnosti); výplatný účet Shopify prepnutý na AS 10. 11. 2026 (prvá výplata na AS po 14. 11.). Do agendy AS sa e-shop berie až od 6. 11. (Luk 30. 11.).
