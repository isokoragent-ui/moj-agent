# Denník učenia produktu

*Sem agent zapíše každú všeobecnú vec, ktorá vznikne pri práci pre Isokor. Jeden riadok.*
*Stav: ⏳ čaká na prenos · ✅ prenesené do `11_PRODUKT/HUGSA/` · ✖ nepatrí do produktu (dôvod)*

| Dátum | Čo sme sa naučili / postavili | Odkiaľ | Stav |
|---|---|---|---|
| 2026-11-11 | Viac firiem oddelene: jedno miesto s cestami, prepínač `--firma` | `_nastroje/firmy.py` | ⏳ |
| 2026-11-24 | Z podpísaného dodacieho listu rovno kostra faktúry | `_nastroje/folgeseddel.py` | ⏳ |
| 2026-11-20 | Agenda s oblasťou a hodinami → raport kr/h podľa oblasti | `_nastroje/agenda.py` | ⏳ |
| 2026-11-29 | Hranica: agent robí podklady a raporty, dane a uzávierky účtovník | `08_ROZHODNUTIA/2026-11-29_smer_isokor_a_firemny_system.md` | ⏳ |
| 2026-11-29 | Roly agentov + odovzdávanie cez „→ Rola:“ v AKTUALNE | `00_KODY/ROLE/` | ⏳ (Luk zatiaľ neschválil) |
| 2026-10-18 | Pasca: „nedá sa kúpiť“ overiť cez `availableForSale`, nie sklad | KÓD #4 | ⏳ |
| 2026-11-29 | Zoznam klientov na firmu; doklad si ukladá kópiu adresy + `klient_id`; história a nezaplatené na jeden príkaz | `_nastroje/klienti.py` | ⏳ |
| 2026-11-29 | Mozog prenesený do šablóny bez kurzu a bez Lukových dát; prázdne súbory musia mať „(zatiaľ nevyplnené)“, inak sprievodca a `/kontrola` hlásia hotové | `11_PRODUKT/SABLONA/` | ✅ |
| 2026-11-29 | Firemné nástroje v HUGSA: priečinok na firmu, texty dokladov sk/no/en, mena a obdobie DPH z nastavenia | `11_PRODUKT/HUGSA/_nastroje/` | ✅ |
| 2026-11-29 | Pasca: faktúra z nepodpísaného dodacieho listu a „podpísaný“ prepísal „fakturovaný“ — v HUGSA opravené (u Luka zatiaľ len varovanie) | `dodaci_list.py` | ✅ |
| 2026-11-29 | Faktúra podľa fotky: vzhľad v `firma.json → vzhlad` (farba, nadpis, riadky platby a päty); schéma s pascami (čísla z fotky potvrdiť, posledné číslo sa pýtať) | `11_PRODUKT/HUGSA/07_SCHEMY/FAKTURA_PODLA_FOTKY.md` | ✅ |
| 2026-11-29 | Hlas: Claude Code nečíta nahlas; čítanie obrazovky v telefóne funguje s pamäťou agenta; režim „šoférujem“ = krátke odpovede bez tabuliek | `07_SCHEMY/CITANIE_NAHLAS_ANDROID.md` | ⏳ |
| 2026-11-29 | Pasca: pri ručnom vkladaní do cudzieho rozhrania (nórske názvy) vždy uviesť aj slovenský preklad a po uložení overiť cez API, KDE sa to uložilo | Shopify politiky | ⏳ |
| 2026-11-29 | AI chat na Shopify (Inbox agent + Kunnskapsbase) s kontrolou tvrdení — kandidát na službu/modul HUGSA | `07_SCHEMY/AI_CHAT_SHOPIFY_INBOX.md` | ⏳ |
- 2026-11-30 · `_nastroje/banka.py` — výpisy z banky ako JSON + kontrola zostatkov + párovanie pohyb ↔ doklad (faktúra, agenda, regnskapsbilag) → zoznam „treba riešiť“. Všeobecné, pre každú firmu (`--firma`).
- 2026-12-01 · Týždenná kampaň „produkt týždňa": JSON → grafiky (feed/story/karusel) + Reel z videa s titulkami, rytmus ne–pi, automatická zľava s dátumom, pasce (zľava neviditeľná na produktovej stránke, „før"-cena 30 dní). `07_SCHEMY/UKENS_PRODUKT.md`, `02_PRACA/grafika/zdroj/ukens_produkt/`
- 2026-12-02 · E-shop v účtovníctve: výplaty Shopify Payments chodia od „Banking Circle“ (niekedy len „Betaling“), suma = objednávky − poplatok (2 % + 2 kr) → párovať výplatu na objednávky cez Shopify API, poplatok zapísať zvlášť (MVA 0). Daň v Shopify overiť `draftOrderCalculate` (nič neuloží) — zapnutie výberu MVA pre krajinu cez API nejde, len v admine.
- 2026-12-05 · `_nastroje/rozvaha.py` — rozvaha (súvaha) k ľubovoľnému dňu poskladaná z výpisov + faktúr + agendy (bez dvojitého zápisu): banka = začiatok + pohyby, pohľadávky/záväzky párované cez `par` = `zdroj`, Shopify/Vipps ako „peniaze na ceste“ (predaj + , poplatok − , výplata −), utlegg podľa `platba`, MVA výstup − vstup; ručne len otváracia súvaha, zápočty, inventúra. Kontrola VI + výsledok = VI zo súvahy. + orientačná výsledovka s odhadom dane. Všeobecné pre každú AS.
- 2026-12-06 · Pamäť po projektoch: rozcestník + `projekty/<projekt>.md` + skill `/projekt` — šetrí kontext pri štarte (65 kB → 3 kB), vhodné aj pre HUGSA (firma s viacerými oblasťami). `08_ROZHODNUTIA/2026-12-06_pamat_po_projektoch.md`
- 2026-12-08 · schéma · Párovanie dokladu prepravcu (e-mailový kvittering) s e-shop objednávkou cez meno + PSČ adresáta → automatický zápis dopravy, príjmu a poplatku; nejasná zhoda = otázka. (`07_SCHEMY/POSTNORD_KVITTERING_SHOPIFY.md`)
- 2026-12-10: Gmail konektor už vie stiahnuť prílohy (`download_gmail_attachment`, PDF → pdftotext) — faktúry dodávateľov sa dajú čítať priamo z PDF, nie len z tela e-mailu.
- 2026-12-15 Gmail preposielanie: overiť Spam v cieľovej schránke; filter „nikdy do spamu“ podľa Komu (všeobecné, pre firemné preposielanie) → 07_SCHEMY/EMAIL_NEDORUCI_NA_GMAIL.md
- 2026-12-15 · schéma · Firemná schránka u poskytovateľa → Gmail agenta: preposielanie + filter/štítok + „Odoslať ako“ (SMTP poskytovateľa, predvolená adresa, lebo konektor nevie zvoliť odosielateľa). Cloud nemá IMAP/SMTP. → `07_SCHEMY/ODOSLAT_AKO_DOMENA.md`
- 2026-12-19 · nástroj · B2B oslovovanie po odvetviach: verejný register firiem (NACE kód) → zoznam per odvetvie → denná dávka so zahrievaním schránky → 1 pripomienka → archív „bez odpovede“ (nikdy dvakrát). Len právnické osoby (§ 15 / GDPR). → `_nastroje/oslovovanie.py`, `02_PRACA/oslovovanie/README.md`
- 2026-12-19 · pasca · SPF na koreni domény: pred zapnutím over v hlavičkách, kto posiela s akou envelope doménou (Shopify používa vlastnú poddoménu mailer…, root SPF ho neovplyvní). AI asistent registrátora (One.com Aida) vie zapnúť štandardný záznam, ale je opatrný bez dôkazov.
- 2026-12-25 · schéma · Zadanie pre cudzieho agenta, ktorý si úlohy mení po svojom: čo je rozhodnuté + dôvody, čo je neoverené, poradie práce, rozsah („urob to, o čo ťa požiadali, nápad až na koniec jednou vetou“), prvý krok; vložiť v novom rozhovore. Fungovalo na prvý raz. → `02_PRACA/sijacie_stroje/PRE_MONIKIN_AGENTA_etsy.md`
- 2026-12-28 · pasca · Zber firemných e-mailov: WebSearch adresy nevracia (15 firiem → 0). Treba čítať priamo weby firiem — sieť prostredia overiť pred sľubom zákazníkovi.
- 2026-12-28 · nástroj · Weby firiem dohľadať podľa názvu (<nazov>.no) a uznať len pri zhode org. čísla/názvu na stránke, potom vytiahnuť všeobecnú adresu z kontaktnej stránky. Výsledky vždy prejsť očami (parkované domény).
- 2026-12-28 · pasca · Nórsko § 15: reklamný e-mail na meno@firma.no je zakázaný aj v B2B, post@firma.no povolený (usmernenie Forbrukertilsynet 2.4).
- 2026-12-28 · pasca · Gmail konektor prerába adresy webov v koncepte na google.com/url odkazy → doménu rozdeliť cez <span>.
- 2026-12-28 · schéma · Databáza oslovených kontaktov: riadok sa nikdy nemaže, stav firmy + samostatný denník odoslaných = dve nezávislé poistky; zápis po každom e-maile; druhý zápis v ten istý deň sa odmietne. → `_nastroje/oslovovanie.py`
- 2026-12-29 · trh Česko · Fakturoid má oficiálny MCP konektor, Pohoda a ABRA Flexi len komunitné; na dokladoch chýba čeština a výstup pre kontrolné hlásenie. Prvá otázka každému záujemcovi: aký účtovný program používate.
- 2026-12-30 · pasca · Adresa z registra firiem môže mať zaniknutú doménu → pred odoslaním overiť MX záznam (dns.google), inak sa e-mail vráti a kazí povesť odosielateľa. → `_nastroje/oslovovanie.py domeny`
