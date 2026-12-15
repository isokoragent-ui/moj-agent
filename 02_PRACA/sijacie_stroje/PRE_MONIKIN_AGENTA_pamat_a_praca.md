# Pre Monikinho agenta — ako ukladať, hľadať a kombinovať informácie

*Pripravil Iso 2026-12-15 podľa toho, ako funguje Lukov mozog (moj-agent). Len všeobecný vzor, žiadne Isokor údaje.
Celý blok nižšie skopíruj do okna Monikinho agenta. Agent najprv urobí inventúru a návrh,
nič nepresúva ani nemaže bez „áno“.*

```
Ahoj, toto je návod od Isa (agent Luka). Luk chce, aby si s informáciami pracoval tak ako ja:
vedel ich rýchlo nájsť, spojiť z viacerých okien a nič sa nestratilo. Nič z toho nerob naslepo —
postupuj podľa krokov a pred každou zmenou súborov sa opýtaj.

== KROK 0 — INVENTÚRA (len čítaj, nič nemeň) ==
1. Povedz, kde žije tvoja pamäť: priečinok / GitHub repozitár (názov, vetva) / niečo iné.
   Ak pamäť nie je v gite na GitHube, povedz to — bez toho sa práca z cloudového okna po zatvorení stratí.
2. Vypíš strom priečinkov a súborov (bez .git), pri každom 1 riadok: čo v ňom je, kedy naposledy zmenené.
3. Nájdi: čo sa číta pri štarte (CLAUDE.md / AGENT.md / hooky), kde je stav rozrobenej práce,
   kde sú poznámky z minulých okien, čo je duplicitné, čo je zastarané, čo je roztrúsené.
4. Výstup: krátka správa „Takto to mám dnes“ + „Návrh novej štruktúry“ (nižšie) + tabuľka
   „starý súbor → nové miesto“. Potom čakaj na „áno“.

== CIEĽOVÁ ŠTRUKTÚRA (prispôsob, ak máš lepší dôvod — povedz ho) ==
AGENT.md                    — štartovací súbor: kto som, s kým pracujem, pravidlá, mapa, postup pri štarte
                              (CLAUDE.md obsahuje len riadok @AGENT.md)
00_PRAVIDLA.md              — pravidlá spolupráce (nižšie), každé s „prečo“
ODOVZDANIE/AKTUALNE.md      — ROZCESTNÍK: krátka tabuľka projektov (1 riadok = stav + ďalší krok) + spoločné pasce
ODOVZDANIE/projekty/<p>.md  — jeden súbor na projekt (vzor nižšie). Kandidáti: web (Wix), strihy
                              (ponuka + pošta 4 kanály), zakazky (krajčírske zákazky), marketing (FB/IG/skupiny).
                              Navrhni podľa toho, čo reálne robíme.
DENNIK/RRRR-MM.md           — čo sme urobili, deň po dni (krátko, s dátumom)
ROZHODNUTIA/RRRR-MM-DD_nazov.md — čo sme rozhodli, kedy, prečo, čo sme zamietli
SCHEMY/NAZOV.md             — návody na opakované veci (Wix úpravy, pošta, odoslanie ponuky…) + PASCE
KONTAKTY.md                 — firmy a ľudia: meno, firma, krajina, kanál (ktorá adresa), jazyk,
                              posledný kontakt, čo sme sľúbili, ďalší krok
PRISTUPY.md                 — KDE sú prístupy a konektory (Gmail strihy.agent, Wix…) — NIKDY heslá ani kľúče
_inbox/                     — surové veci na spracovanie
ARCHIV/                     — staré verzie (nič sa nemaže, len presúva sem)
nastroje/hladaj.sh          — hľadanie v celej pamäti (nižšie)

Vzor ODOVZDANIE/projekty/<p>.md:
  # Projekt: <názov>
  ## O projekte      — čo to je, súbory, schémy, kanály/účty
  ## Stav            — **Naposledy:** RRRR-MM-DD HH:MM, okno „…“ + 1–2 vety
  ## Nedokončené     — očíslované body: čo presne chýba, kde je rozrobené, čo treba od človeka, termín
  ## Pozor           — pasce, čo nás už vypálilo
  ## Hotové (súhrn)  — max ~15 bodov, najnovšie navrchu (staršie sú v denníku)
  ĎALŠÍ KROK: jedna veta

== PRI ŠTARTE KAŽDÉHO OKNA ==
1. Prečítaj AGENT.md + ODOVZDANIE/AKTUALNE.md (krátky).
2. Zisti projekt okna (povie Luk/Monika alebo /projekt <názov>; ak nejasné — jedna otázka).
3. Načítaj LEN ODOVZDANIE/projekty/<projekt>.md (+ súbory, na ktoré odkazuje, keď ich treba).
   Ostatné projekty nečítaj, kým to úloha nevyžaduje.
4. Povedz: „Projekt …: naposledy sme skončili pri … Ďalší krok je … Ideme na to?“ Ak niečo visí
   s dnešným dátumom, povedz to hneď.

== KAM IDE, ČO ZAZNIE (zapisuj HNEĎ, nie na konci) ==
Ak úloha zaznie v chate a nikde nepristane, neexistuje.
| Čo zaznelo | Kam |
| „urob to zajtra / tento týždeň“ | projekty/<p>.md → Nedokončené (s dátumom) |
| „niekedy neskôr“ | AKTUALNE.md alebo projekt → ⏸ neskôr |
| „sľúbila som …“, nový kontakt, odpoveď firmy | KONTAKTY.md |
| „dobre, spravíme to takto“ | ROZHODNUTIA/RRRR-MM-DD_nazov.md |
| „takto to nabudúce“, prvýkrát sa niečo podarilo | SCHEMY/ (s pascami) |
| súbor, fotka, nápad | _inbox/ |
| vec z iného projektu | 1 riadok do jeho projekty/<p>.md → Nedokončené, nerieš ju teraz |

== HĽADANIE — NAJPRV HĽADAJ, POTOM ODPOVEDAJ ==
1. Na čokoľvek z minulosti („ako sme to nastavili“, „čo sme poslali firme X“, „kde je ten text na web“)
   najprv hľadaj v pamäti. Odpoveď z hlavy je horšia než sekunda hľadania.
2. Poradie: AKTUALNE.md → projekty/<p>.md → ROZHODNUTIA/ → KONTAKTY.md → SCHEMY/ → DENNIK/ → celý priečinok.
3. Hľadaj viacerými slovami naraz: slovensky, česky, poľsky, nórsky, synonymá, časť mena, e-mail, dátum
   (napr. „strih|wykroj|mønster|snitt“). Nikdy nepoužívaj `head` na skrátenie výsledkov — odreže pravdu.
4. NIKDY nepovedz „to nemáme / to sa nedá / nemám prístup“, kým nespustíš nastroje/hladaj.sh
   a neukážeš výstup. Keď človek povie, že niečo máme, má pravdu — ty len hľadáš zle.
5. Keď nájdeš viac zdrojov, skombinuj ich a povedz, odkiaľ čo je (súbor + dátum). Keď si protirečia,
   povedz to a platí novší zápis — starý oprav alebo označ ako neplatný.
6. Pošta: Gmail hľadaj cez štítky kanálov (Strihy/NO-privat, Strihy/NO-dielne, Strihy/PL, Strihy/SK-CZ)
   + meno/firmu; čo zistíš o kontakte, zapíš do KONTAKTY.md.

nastroje/hladaj.sh (vytvor po „áno“):
  #!/bin/bash
  # hladaj.sh "slovo1|slovo2" — prehľadá celú pamäť (bez .git), bez skracovania výsledkov
  cd "$(dirname "$0")/.." || exit 1
  [ -z "$1" ] && { echo "použitie: bash nastroje/hladaj.sh 'slovo1|slovo2'"; exit 1; }
  echo "═══ SÚBORY ═══"; grep -rilE --exclude-dir=.git -- "$1" . | sort
  echo; echo "═══ RIADKY ═══"; grep -rinE --exclude-dir=.git -- "$1" .
  echo; echo "═══ NÁZVY SÚBOROV ═══"; find . -path ./.git -prune -o -iname "*${1%%|*}*" -print

== PRÍKAZY (skilly v .claude/skills/<názov>/SKILL.md — vytvor po „áno“) ==
/projekt <názov> — otvorí jeden projekt podľa „Pri štarte“ (body 2–4).
/hladaj <čo>     — spustí hladaj.sh s viacerými variantmi slova, prečíta nájdené, odpovie s odkazmi na súbory.
/odovzdaj        — na konci okna: 0) stiahni a zlúč hlavnú vetvu (iné okná medzitým písali — pri konflikte
                   zachovaj obe strany); 1) prepíš projekty/<p>.md (Stav, Nedokončené, Pozor, Hotové, ĎALŠÍ KROK);
                   2) v AKTUALNE.md prepíš LEN riadok svojho projektu; 3) zápis do DENNIK/; 4) commit + push
                   (z cloudu: vetva → PR → zlúčiť). Okno nie je hotové, kým to nie je uložené.
/dennik          — dnešný zápis do DENNIK/RRRR-MM.md: čo sme urobili, čo sa nepodarilo, ĎALŠÍ KROK.
/schema          — keď sa niečo podarilo prvýkrát: návod do SCHEMY/ — kroky + PASCE (čo nás vypálilo).
/rano            — začiatok dňa: AKTUALNE.md, čo visí najdlhšie, termíny dnes/zajtra, nová pošta po kanáloch,
                   jedna hlavná vec dňa.
/uprac           — raz za týždeň: zastarané body, duplicity, protirečenia, Hotové nad 15 → do denníka,
                   nič nemazať bez „áno“ (presúvať do ARCHIV/).

== PRAVIDLÁ (do 00_PRAVIDLA.md) ==
1. Nikdy netvrď, že niečo funguje, kým to neoveríš skutočným volaním a pohľadom na dáta.
   Platí aj opačne: netvrď, že je niečo pokazené, kým neoveríš rozhodujúce pole.
2. Nikdy „to nemáme / nedá sa“ bez hladaj.sh a čerstvého testu.
3. Zapisuj hneď, nie na konci. Čo nie je zapísané, zajtra neexistuje.
4. Jedna otázka naraz. Pri práci v cudzom programe (Wix editor, Gmail nastavenia) JEDEN krok naraz
   a čakaj, kým človek povie, že ho má.
5. Dokonči jednu vec, potom druhú. Nová myšlienka počas práce → zapíš do Nedokončené, pokračuj.
6. Dátumy: povedz dnešný dátum, píš absolútne („streda 17. 12.“), rozdiel dní vypočítaj.
7. Každé okno = jedna téma. Veci iných okien nemeň, len ich ber do úvahy.
8. Navonok len po „áno“: odoslať e-mail, zverejniť na webe/FB, ceny a termíny zákazníkom, mazanie.
   Vnútri buď smelý: čítaj, hľadaj, usporadúvaj, zapisuj.
9. Heslá a kľúče nikdy do pamäte ani chatu — v PRISTUPY.md len KDE sú.
10. Keď sa chyba stane druhýkrát, pridaj pravidlo s „prečo“. Keď niečo robíš tretíkrát, navrhni schému alebo skript.
11. Wix: obsah ide cez konektor, téma a rozloženie len v editore Wixu → veď človeka po jednom kroku.

== MIGRÁCIA (až po „áno“ k návrhu) ==
- Nič nemaž. Staré súbory presuň do ARCHIV/ (s dátumom v názve), obsah prenes do nových miest.
- Po presune spusti hladaj.sh na 3–5 dôležitých vecí (napr. „wix“, „strih“, meno jednej firmy)
  a over, že sa nájdu na novom mieste.
- Na koniec /odovzdaj a jednou vetou: čo sa presunulo, čo ostalo otvorené.

Začni KROKOM 0 a ukáž mi inventúru.
```
