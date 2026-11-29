# Služba AI produktového obsahu + Isokor — prehodnotenie zadania

*Agent Iso, 2026-11-29. Podklad: Lukovo „Zadanie pre agenta – AI produktový obsah a Isokor“ (29. 11. 2026, PDF).
Stav: návrh na rozhodnutie, nič nie je schválené.*

## 1. Čo zo sekcie „Doplniť“ už máme (≈ 70 % týždňa 1)
| Pole v zadaní | Kde to máme |
|---|---|
| Zoznam produktov, balenie, cena | Shopify (živý e-shop, ~37 produktov, bežná fľaša 149 kr) · `02_PRACA/PROJEKTY.md` |
| Zloženie | etikety NO (`02_PRACA/etikety/`), 31 bezpečnostných kariet (`02_PRACA/sikkerhetsdatablad/`) |
| Certifikáty | V-Label, „Naturlig produkt“, „Isokor® Green“ — od výrobcu (`08_ROZHODNUTIA/2026-10-28_vyrobca_prava_znacky.md`). **EU Ecolabel ani Svanemerket nemáme.** |
| Krajiny | predaj NO; plán DK/SE (Isokor Norge/Danmark/Sverige ⏸) |
| Kanály | e-shop, obchod (Esso Vegårshei, følgesedler), B2B montážnici skla, sameie ⏸ |
| Farby | tmavozelená #1f4d36, šalviová #eef3ec (web); etikety zelená C48 M5 Y99 K0 |
| Písmo | Assistant (web), Khand (etikety), Fraunces / DM Serif Display (kampane) |
| Logo | nové riadkové logo, vektor (`02_PRACA/etikety/zdroj/`) |
| Tón | `03_STYL/HLAS.md` — úprimne, bez tlaku, konkrétne fakty |
| Štýl fotiek | v praxi: skutočné Lukove fotky fliaš, vystrihnuté, svetlé pozadie, pred/po |

Chýba: konkurenti, „čo nikdy nepoužívať“, 1-vetová myšlienka značky.

## 2. Hlavný rozpor — tvrdenia (EmpCo) vs. naše rozhodnutia
- Na webe, v e-mailoch a SEO máme: **miljøvennlig, biologisk nedbrytbar, økologisk** (napr. `NAVRH_SEO_POPISY.md`,
  `KAMPAN_KJOKKENPAKKEN_JUL_2026.md`, e-mail Kjøkkenpakken 8. 11., etikety „Miljøvennlig“ pod BIO).
- **V-Label je vegánska značka, nie environmentálna** — „miljøvennlig“ nedokladá.
- `08_ROZHODNUTIA/2026-10-28_etikety_len_preklad.md` = etikety verne podľa výrobcu, neotvárať. Zadanie teraz chce opak
  (kontrolovať tvrdenia). **Treba rozhodnúť, či kontrola platí aj pre Isokor a pre čo** (web/marketing vs. etikety).
- **Nórsko:** smernica 2024/825 tam ešte neplatí — vláda ju zavádza (Prop. 38 LS 2025–2026, zmena markedsføringsloven).
  Ale už **dnes** Forbrukertilsynet podľa markedsføringsloven žiada pri všeobecných tvrdeniach („miljøvennlig“) dôkaz
  za celý životný cyklus. Takže to platí aj teraz, nie až po EmpCo.
- Pre službu je to kľúčové: **referencia na „kontrolu tvrdení“ nemôže mať sama greenwashing na webe.**
- Právne posúdenie: označiť pre právnika (zadanie bod 5).

## 3. Kalkulácia — čo v nej chýba
- Náklad 10 USD/fotka počíta len nástroj, **nie čas**: výber scén, generovanie viackrát, kontrola etikety, retuš,
  export do rozmerov. Reálne niekoľko hodín na balík 20 fotiek. Pri každej ponuke rátať aj hodiny.
- 8 000 USD/mes. = 10 klientov na mesačnom balíku — to je cieľový stav, nie 1. mesiac.
- Ceny v USD → pre NO trh v NOK, pre SK/CZ v EUR (kurz overiť v deň ponuky).

## 4. Čo vieme lepšie, než zadanie predpokladá
- **Vernosť etikety:** žiadny AI nástroj dnes spoľahlivo nevykreslí text etikety. Náš postup už funguje:
  skutočná fotka fľaše → vystrihnúť → nalepiť skutočnú etiketu (`07_SCHEMY/ETIKETA_NA_FLASU.md`) → AI len pozadie/scéna.
  To je odpoveď na otvorenú otázku „ktorý nástroj“ a zároveň predajný argument.
- Máme hotové šablóny grafiky (HTML → PNG/MP4), preklad etikiet vrátane CLP, bezpečnostné karty — to je viac než „fotky a texty“.
- **Možný klient č. 2: samotný výrobca** (SK) — potrebuje obsah pre ďalšie trhy, Luk ho pozná.

## 5. Kapacita (KÓD #10)
Bežiace veci: živnosť, Isokor e-shop a kampane, Hytteservice, šijacie stroje, agenda/faktúry. E-shop Isokor
zatiaľ 8 260 NOK čistých za 12 mesiacov. Nová služba dáva zmysel, lebo recykluje to, čo sme postavili —
ale skutočný test je týždeň 3–4 (oslovenie značiek). Týždeň 2 (balík pre Isokor) má hodnotu aj vtedy, keď služba neprejde.

## Návrh poradia
1. Agent doplní sekcie zadania z repozitára (dnes, bez Luka).
2. Luk rozhodne o tvrdeniach (bod 2).
3. Test 3 produktov podľa nášho postupu (skutočná fľaša + AI scéna).
4. Až potom ponuka a zoznam 30 značiek.

## Zdroje
- regjeringen.no — EØS-notat grønnvaskingsdirektivet; Prop. 38 LS (2025–2026)
- DLA Piper Norway — miljøpåstander, dokumentácia „fra vugge til grav“
- Forbrukertilsynet — Veiledning om bruk av bærekraftspåstander

---

## Doplnok 2026-11-29 — skutočný cieľ (Luk)
Nejde len o službu AI obsahu. Cieľ: **vlastný príjem na financovanie Isokoru, bez investorov a pôžičiek**,
cez AI služby pre vlastné firmy aj pre iných. Prehodnotenie podľa toho, čo sme za 44 dní reálne postavili:

| Nápad | Čo už vieme (dôkaz v repozitári) | Za / proti |
|---|---|---|
| **A. Vstup na nórsky trh pre SK/CZ výrobcov** — preklad etikiet s CLP, bezpečnostné karty NO, texty a fotky, e-shop | 14 etikiet NO, 31 SDS, Shopify, grafika, Isokor ako živý príklad | + málo konkurencie, Luk hovorí SK a žije v NO, väčšia zákazka; to isté potrebuje Isokor pre DK/SE · − dlhší predaj, zodpovednosť za SDS/CLP (právnik) |
| **B. Digitálny pomocník pre malé firmy v Agderi** — siete, krátke videá, Google profil, e-shop, mesačne | Skredderstuen (Reel), Isokor siete cez Metricool, e-maily | + rýchle, Luk predáva osobne, opakovaný príjem · − menšie sumy, veľa malých klientov |
| **C. Pôvodné zadanie: AI fotky + texty pre ekoznačky v EÚ** | packshoty s nalepenou etiketou | − preplnený trh (Photoroom a pod. si spravia sami), predaj na diaľku cudzím |
| **D. Kancelária pre malé firmy** — faktúry, kniha jázd, dodacie listy, podklady pre účtovníka | všetko beží pre Luka | + reálna bolesť · − hranica s autorizovaným regnskapsførerom (overiť) |

Pomer práce: Luk = predaj a vzťahy, agent = výroba. Úzke hrdlo sú Lukove hodiny, nie nástroje.
Počty: 40 000 NOK/mes. = napr. 4 klienti × 10 000 alebo 10 × 4 000 (cieľ, nie overená cena trhu).
Odporúčanie agenta: **A ako hlavná (vyššia hodnota, nadväzuje na expanziu Isokoru), B ako rýchly príjem popri.**

---

## Doplnok 2 — celá konzultácia (Lukovo PDF „Zadanie pre agenta“, 9 strán, 29. 11.; v repozitári nie je)
Luk 29. 11.: **nič nie je rozhodnuté**, hľadá možnosti; viac projektov paralelne je OK, ale **produkty a služby Isokoru sú priorita**.

### Meradlo: Lukova hodinovka (`10_STUDIUM_MAJETOK/08_HODINOVKA.md`)
Minimum **~1 120 kr/h bez MVA**. Overené Isokor služby: Sandnes ≈ 1 900 kr/h, kamene v balíku 1 333–1 500 kr/h.
- AI agenti pre firmy, ceny Upwork (zo zadania): 37,96 USD zisku/h → 1 120 kr/h až pri kurze ≥ 29,5 NOK/USD. **Pod hranicou.**
- Agentúrne ceny: 95,09 USD/h → hranica pri kurze ≥ 11,8 NOK/USD. **Na hrane**, a len pri agentúrnej cene.
- Kalkulácie zo zadania nerátajú čas na získanie klienta.

### Hodnotenie projektov
| Projekt | Názor agenta |
|---|---|
| Isokor služby (Hytteservice, sklo B2B, sameie, kamene) | **Najrýchlejšie peniaze, nad hranicou hodinovky.** Rozbehnuté leady: Profilco, sklenárske firmy, Halvor, Sunkost. |
| AI produktový obsah | Samostatne slabší (preplnené). Pre Isokor nutný (fotky, tvrdenia). |
| AI agenti pre firmy | Jediný AI nápad s reálnym dôkazom: Lukov vlastný systém. Prvý prípad Skredderstuen. Lokálne Agder. |
| AI persona Fanvue | **Neodporúčam:** 70 % AI tvorcov < 1 000 USD/mes., denný chat, riziko pre meno v malej komunite, koncept s náboženským motívom = riziko nahlásení a rozpor so štúdiom v `10_STUDIUM_MAJETOK`. Agent explicitný obsah ani chaty nerobí. |
| Etsy/stock, prompty, appka, osobný agent | Odložiť (súhlas so zadaním). |

### Návrh portfólia (max. 3 dráhy)
1. **Isokor služby = motor príjmu teraz** (agent: ponuky, follow-upy, marketing; Luk: predaj a práca).
2. **Isokor produkty = rast** (B2B predajcovia, tvrdenia na webe, fotky).
3. **Jedna AI služba pre firmy = test**, Luk max. ~4 h/týždeň, jedna merateľná úloha, cena ≥ 1 120 kr za Lukovu hodinu. Rozhodnúť po 3 rozhovoroch.
