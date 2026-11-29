# HUGSA — plán: osobný agent + firma so zamestnancami (návrh 2026-11-29)

*Lukova predstava z 29. 11., spracovaná agentom. Nič nie je rozhodnuté. Ceny overiť pred ponukou.*

## 1. Jeden základ, viac modulov
Neštavať tri produkty, ale **jedno jadro + moduly**:
- **Jadro (už máme):** pamäť v súboroch, pravidlá s dôvodmi, schémy s pascami, rozhodnutia, odovzdanie, `/nastav`.
- **Moduly:** firemné doklady (hotové) · **čas a projekty** (ďalší) · osobné financie · kalendár a pripomienky.
- Produkt = jadro + vybrané moduly: **HUGSA Firma**, **HUGSA Tím** (so zamestnancami), **HUGSA Osobný**.

## 2. Firma so zamestnancami (Lukova predstava)
```
 zamestnanec 1 (telefón) ─┐
 zamestnanec 2 (telefón) ─┼─► schránka zamestnanca ─► CENTRÁLNY AGENT ─► výkazy na zamestnanca
 zamestnanec 3 (telefón) ─┘    (jeho zložka)          (počítač firmy)   ─► výkazy na projekt → faktúra
                                                                         ─► výdavky, mzdové podklady
```
- Zamestnanec zapíše: príchod, odchod, pauzy, projekt, čo robil, výdavky (+ fotka bločku), otázky.
- Každý zamestnanec má **svoju zložku**; vidí len svoje.
- Centrálny agent: triedi, kontroluje (chýba odchod? projekt neexistuje?), robí výkazy
  **na zamestnanca** (hodiny, projekty, výdavky — podklad pre mzdy) a **na projekt** (hodiny × sadzba + materiál → faktúra cez `faktura.py`).
- Učenie: pravidlá firmy v pamäti (napr. ako sa rátajú pauzy, sadzby, kto smie čo) — firma ich mení, agent sa nimi riadi.

### Ako sa zamestnanec napojí — tri možnosti
| | A: vlastný Claude pre každého | B: jednoduchý kanál (formulár / správa) | C: kombinácia |
|---|---|---|---|
| Zamestnanec | Claude v telefóne, pýta sa, zapisuje | vyplní krátky formulár alebo pošle správu | väčšina B, vedúci A |
| Cena | Claude Team ~20–25 USD/mes. za zamestnanca (overiť) | ~0 | Claude len pre pár ľudí |
| Vie sa pýtať agenta | áno | nie (len zapisuje) | vedúci áno |
| Neoverené | či Claude v telefóne vie zapisovať priamo do firemnej zložky (overiť pred sľubom) | — | — |
| Návrh agenta | drahé pri 5–10 ľuďoch | najlacnejší pilot | **odporúčam na štart** |

### Pozor
- Evidencia času zamestnancov = osobné údaje (GDPR) → zamestnanec musí vedieť, čo sa zbiera a prečo. Overiť s právnikom.
- Nórsko: zamestnávateľ má viesť evidenciu odpracovaného času (arbeidsmiljøloven) — overiť presné znenie; môže byť predajný argument.
- Mzdy počíta účtovník / mzdový program. Agent dodá podklady.

## 3. Osobný agent (súkromné osoby)
- Moduly: osobné financie (príjmy, výdavky, rozpočet, dlhy — základ z Lukovho systému financií, zovšeobecniť),
  kalendár a pripomienky (Google Kalendár, naplánované úlohy), plány a ciele, domácnosť (poistky, zmluvy, termíny).
- **Úprimne:** v konzultácii 29. 11. bol odložený — lacná konkurencia, malá úspora, bezpečnosť. Súkromná osoba
  Claude Code nainštaluje ťažko. Platí sa predplatné Claude (~20 USD/mes.) + naše nastavenie.
- Návrh: **najprv Firma/Tím** (platia viac, majú jasný problém), Osobný neskôr — aj ako bonus pre zamestnancov a majiteľov.

## 4. Poradie (návrh)
1. Modul **čas a projekty** v HUGSA (dáta: `firmy/<kľúč>/zamestnanci/<id>/`, `projekty/<id>/`; výkazy; projekt → faktúra).
2. Pilot s jednou malou firmou (tesári / prevádzka), kanál B.
3. Podľa pilotu: Claude pre vedúceho (C), potom osobný modul.
