# Automatizačný audit

*(vyplnené pri `/nastav` 2026-10-17; dopĺňa `/zlepsi` každý týždeň)*
*Minúty a úspory sú **odhady agenta** — Luk ich opraví, keď nesedia.*

Zoradené podľa času, ktorý vráti agent za mesiac.

| # | Činnosť | Minút / Ako často | Nástroje | Treba môj úsudok? | Riskantné? | Skupina | Vráti agent / mes. |
|---|---|---|---|---|---|---|---|
| 1 | Kontrola pošty a komunikácia so zákazníkmi — priebežne, niekedy sa k tomu vôbec nedostanem → odpoveď mešká | ~45 / denne | **e-mail (najdôležitejší)**, Messenger, SMS, telefón | áno (odpovede) / nie (triedenie) | stredne | B | ~8 h |
| 2 | Opakované texty: ponuky, odpovede klientom, oslovenia a follow-upy partnerov | ~30 / 3+× týž. | e-mail, Messenger | áno (cena, termín) | stredne | B | ~3 h |
| 3 | Podklady pre účtovníčku — **najviac ma otravuje**; dnes narýchlo raz za 1–2 mesiace → chaos | ~4 h / mes. | e-mail, fotky, Excel | nie (triedenie) / áno (kontrola) | vysoké pri chybe | B | ~2,5 h |
| 4 | Týždenná + mesačná uzávierka — **CHCEM ZAVIESŤ**; presné čísla: čo funguje, čo nie | dnes nárazovo / → 20 min týž. | Excel, ? | áno (rozhodnutia) / nie (zber čísel) | stredne | B | ~2 h |
| 5 | FB komentáre: nájdem otázku na problém, ktorý Isokor rieši, a odpoviem s odkazom na produkt | ~20 / 3+× týž. | Facebook | čiastočne (výber, tón) | nízke | B | ~2 h |
| 6 | Videá a prezentácia produktov a služieb Isokor | ~30 / 3+× týž. | FB, IG, X | áno (natáčam ja) / nie (popisy, plán) | nízke | A/B | ~2 h |
| 7 | Ukončenie zákaziek (odovzdanie, faktúra, fotky) | ~20 / 3+× týž. | e-mail, Excel | čiastočne | stredne (peniaze) | B | ~1 h |
| 8 | Objednávka z e-shopu → ručne prepisujem kontakt do PostNord app | ~5 / objednávku | e-shop, PostNord | nie | nízke (preklep) | A | ~0,5 h |
| 9 | Faktúry ručne v Exceli (len pár) | podľa zákaziek | Excel | čiastočne | stredne | B | ~0,5 h |
| 10 | **NOVÉ — zatiaľ nerobím:** poďakovanie po zákazke, sviatočné e-maily, pripomienka obnovy impregnácie | 0 → agent | e-mail | nie (šablóna) / áno (odoslanie) | nízke | A/B | nový príjem, nie čas |

**Beží automaticky:**
- **#1 Pošta — denne o 8:46 (Oslo)** naplánovaná úloha „Triedič pošty“ (`trig_01ANtKFHKZn89oFStHCG6YuU`, od 15. 12. 2026): prejde poštu za 24 h (len čítanie), **termíny zapíše do Google Kalendára** (celodenné, Europe/Oslo, bez duplikátov — Luk povolil 15. 12.), súhrn ako upozornenie do mobilu. Mazanie/štítky po „áno“ v okne. Konektory Gmail + Kalendár pridané (Luk). ⚠️ **Úloha nevidí repozitár** → pravidlá triedenia sú celé v texte úlohy; pri zmene pravidiel v `.claude/agents/triedic-posty.md` upraviť aj úlohu (`update_trigger`).

**Skupiny:**
- **A) Preberá agent hneď** — bez rizika, netreba úsudok: príprava údajov pre PostNord, šablóny poďakovaní, plán a popisy k videám
- **B) Agent pripraví, ja odkliknem** — všetko, čo ide ku klientovi, peniaze, verejnosť (podľa Hraníc v `AGENT.md` je to väčšina)
- **C) Zostáva mne** — natáčanie, ceny, osobné stretnutia, rozhodnutia, ručná práca na zákazkách

**Odhad vrátených hodín mesačne:** **~20 h** (približne pol pracovného týždňa).

## Poznámky z rozhovoru
- **Hlavná téma posledného týždňa:** ako zabezpečiť rodinu efektívnejšie — nielen tvrdou fyzickou prácou — a mať hlavu pokojnú.
- **Čo sa pokazí, keď zabudnem:** zmeškaný termín → nepríjemnosť; nezaplatená faktúra → penále; **neodpovedaný klient → najhoršie**, moment je preč.
- **Za čo by som zaplatil:** človeku, ktorý firmu naplánuje, rozbehne, dostane do čísel a vezme zodpovednosť — za podiel zo zisku, nie od hodín. → Agent preberá plán, systém, čísla, prípravu; zodpovednosť a rozhodnutia ostávajú Lukovi.
- **Rozhodnutie:** integráciu e-shop ↔ PostNord riešiť až pri desiatkach objednávok denne.
- **Čas:** viac hodín netreba — 24 h využiť efektívne: rodina + zarábanie + čo ma baví.

## Čo už agent prebral
| Od kedy | Čo | Ako (schéma / skript) | Úroveň (L1 navrhne · L2 pripraví · L3 beží, kontrolujem · L4 samo) | Číslo, ktoré hýbe |
|---|---|---|---|---|
| 2026-10-17 | Šablóna poďakovania po zákazke | `03_STYL/SABLONY_SPRAV.md` | L2 | počet odporúčaní / opakovaných zákaziek |
