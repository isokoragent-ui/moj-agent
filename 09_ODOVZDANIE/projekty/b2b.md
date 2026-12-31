# Projekt: Obchod B2B a kontakty

*Otvára sa príkazom `/projekt b2b`. Agent v tomto okne číta len tento súbor + spoločné pravidlá; do `09_ODOVZDANIE/AKTUALNE.md` zapisuje len jeden riadok stavu.*

## O projekte
- **Čo:** Oslovovanie firiem a partnerov: sklenárske firmy, Sunkost, Profilco, Halvor (GreenGuard), Smajli; follow-upy.
- **Súbory:** `02_PRACA/oslovovanie/` (**oslovovanie e-mailom po odvetviach** — README, zoznamy, dávky), `02_PRACA/emaily/` (B2B e-maily), `02_PRACA/LUDIA.md`, `02_PRACA/b2b_sameie/`
- **Schémy:** `07_SCHEMY/ODOSLAT_AKO_DOMENA.md`

## Stav
**Naposledy:** 2026-12-31 (št), okno „e-mailový marketing“ — **90 fitness centier oslovených** (28.–31. 12.), 70 adries pripravených. Reakcie (31. 12.): 9 automatických potvrdení, 3 nedoručené, od človeka nič. Denná dávka po–pi 9:17 beží sama v tomto okne; pripomienky od po 4. 1. (najviac 15 denne, majú prednosť pred novými).

**Predtým:** 2026-12-28 (po) — **štart fitness centrami, celé Nórsko.** 169 použiteľných adries (Brreg + weby firiem), 1 142 firiem bez e-mailu, 71 len s osobnou adresou (neposielať). Šablóna v3 a prvá dávka 10 (Agder) = **10 e-mailov ODOSLANÝCH 28. 12.** (2 Luk, 8 agent) → `02_PRACA/oslovovanie/davky/2026-12-28_1.md`. Rozhodnutie → `08_ROZHODNUTIA/2026-12-28_oslovovanie_fitness.md`.

**Predtým:** 2026-12-19 21:00 (so), okno „oslovovanie firiem“ — systém oslovovania po odvetviach postavený a otestovaný; doména overená a SPF zapnuté (spf/dkim/dmarc pass); šablóna sklenárstva schválená; hľadač smie brať aj zverejnené pracovné e-maily (so zdrojom). Nič neodoslané. Luk pokračuje cez týždeň v práci.

**Predtým:** 2026-12-15 14:45, okno „B2B pomocní agenti“ — bod C hotový: schránka **salg@isokor-skandinavia.no** prijíma (preposielanie → isokor.agent, štítok Salg) aj odosiela (Gmail „Odoslať ako“, predvolená, overené u príjemcu: Doručené, bez „cez gmail.com“). Registre firiem (brreg API, 1881, proff, gulesider) povolené v cloude. Segment pre hľadača klientov Luk vyberie neskôr. Pripravený návod pre Monikinho agenta (4 schránky → strihy.agent).

## Nedokončené — pokračovať tu
03. 🏢 **Ročné zmluvy sameie/borettslag + obce (návrh z Plánu 2027):** čaká na Lukovo „áno“ → zoznam výborov do ~45 min od Vegårshei + nórska ponuka na schválenie. Register funguje, 707 subjektov v 6 obciach. Ponuka patrí do jan–feb. → `02_PRACA/PLAN_2027.md`, `02_PRACA/b2b_sameie/`
02. 🧴 **Plnička fliaš 100/500 ml (Luk 29. 12.)** → `02_PRACA/plnicka/README.md`: návrh hotový, netlačiť. Luk st 30. 12. pošle rozmery fliaš; rozhodne, či otočiť kolíky do strán a upevniť základňu.
00. 📧 **OSLOVOVANIE E-MAILOM (Luk 19. 12.)** → `02_PRACA/oslovovanie/README.md` · `08_ROZHODNUTIA/2026-12-19_oslovovanie_firiem.md`
   - Odvetvia: sklenarstva · treningove_centra · upratovacie_firmy · airbnb_prenajom (zapnuté), spravcovia_nehnutelnosti (vypnuté). Stav: `python3 _nastroje/oslovovanie.py prehlad`.
   - **Čaká na Luka:** šablóny pre ďalšie odvetvia (upratovacie_firmy, airbnb_prenajom, potom pohrebné služby a výrobcovia náhrobkov); sklenarstva ✅ a treningove_centra ✅ hotové.
   - **Doplniť:** nová adresa pre Fitness24Seven (info@ neexistuje, veľká sieť); ďalšie fitness adresy, keď bude pripravených menej ako 30.
   - **Tempo:** 30. 12. išlo 40 namiesto 10 → odporúčanie vrátiť sa na denný limit z `nastavenie.json`.
   - **Doména overená 19. 12.:** DKIM ✅, DMARC ✅ (p=REJECT), **SPF ✅ zapnuté 19. 12. 19:31** (štandard One.com `include:_custspf.one.com ~all`, cez Aida) → **overené 19:53: spf=pass, dkim=pass, dmarc=pass** — doména pripravená. Detail → README „Doména“.
   - **28. 12. — zistenia:** WebSearch e-maily nevracia; sieť je už otvorená, čítajú sa priamo weby firiem (`najdiweb`, `weby`). Sklenári s e-mailom v registri: celé Nórsko ~46 → pri nich tiež čítať weby. Ekra Glass: 23. 11. automatická odpoveď = Luk im už asi písal → overiť.
   - **TRVALÝ SÚHLAS (Luk 29. 12.):** fitness E1, text v3, denný limit → agent každý pracovný deň pripraví aj odošle bez schvaľovania dávky, pauzy 1–2 min. Naplánovaná úloha po–pi 9:17 Oslo v okne b2b. Pripomienky E2 od po 4. 1. tiež automaticky (Luk 29. 12. schválil), v rámci denného limitu. Podmienky a STOP → README krok 4 a Pravidlá.
   - **2. dávka 28. 12.** (Luk chcel navyše, spolu 20 za deň namiesto plánovaných 10): **ODOSLANÁ** → `davky/2026-12-28_2.md`.
   - **3. dávka ut 29. 12.: 10 ODOSLANÝCH** (Luk: pripraviť a rovno pomaly posielať) → `davky/2026-12-29_1.md`. **4. dávka ten istý deň: ďalších 10** (Luk chcel navyše) → `_2.md`. **5. dávka st 30. 12.: 10** (automaticky, prvý beh úlohy) → `davky/2026-12-30_1.md`. Spolu 50; 1 vrátený (CrossFit Horten, doména neexistuje) → `davka` odteraz vopred overuje domény, 9 nefunkčných adries vyradených. **6. dávka st 30. 12.: 10 navyše** → `_2.md`. **7. dávka o 13:00: 10** → `_3.md`. **8. dávka o 15:00: 10** → `_4.md`. (30. 12. spolu 40, na Lukovo želanie nad plán 10/deň). **9. dávka št 31. 12.: 10** (automaticky) → `davky/2026-12-31.md`. Spolu 90, nedoručené 3 (3,3 %) — všetky z registra Brreg, žiadna z webu firmy.
   - **Databáza (Luk 28. 12.):** jediný zdroj pravdy, odoslanú poštu neprehľadávať. Prehľad `02_PRACA/oslovovanie/DATABAZA.md`, „písali sme im?“ → `oslovovanie.py najdi`, odpovede → `odpoved <e-mail> zaujem|dialog|nezaujem|odhlaseny|bounce|autoodpoved`, po každom e-maile hneď `odoslane <orgnr>:<vlákno>`. Riadky sa nemažú.
   - **Atletix (Vegårshei + Tvedestrand) neoslovovať** — Luk ich pozná osobne; stav `mimo`. Nahradené Søgne Active.
   - **Luk 28. 12.:** hotové e-maily chce ako **koncepty v Gmaile** agenta (isokor.agent) + databáza s vyhodnotením odpovedí (pozitívna / negatívna / pokračovať) — stavy už vie `oslovovanie.py odpoved`.
   - **PÔVODNÝ PLÁN (WebSearch neúčinný, viď vyššie):** pustiť `hladac-klientov` → doplniť e-maily k 164 firmám v stave `doplnit` (WebSearch, so zdrojom) + pridať firmy zo starého zoznamu 15 sklenárov. Brreg má e-mail len pri ~15–20 %.
   - **Zdroj adries (Luk 19. 12.):** aj osobné pracovné e-maily zverejnené na weboch firiem (so zdrojom URL + meno/rola). Weby firiem sú z cloudu blokované → hľadač ide cez WebSearch.
   - Starý zoznam 15 sklenárov (`02_PRACA/emaily/2026-11-23_sklenarske_firmy_ZOZNAM.md`) — firmy mimo kódu 43.340 doplniť do `odvetvia/sklenarstva` ručne (hľadač).
01. 💰 **VEĽKOOBCHODNÝ CENNÍK PRE FIRMY (Luk 28. 12.)** — **čaká na Lukovu tabuľku nákupných cien** (mala prísť 29. 12.) + faktúru za dopravu a clo → agent hneď prepočíta náklady až po koncovú cenu a navrhne veľkoobchodné ceny; schvaľuje Luk.
   - Ceny sa budú meniť: Luk má s výrobcom niečo dohodnuté; od januára ceny **za liter**, dovoz v **25 l bandaskách**. Prvá skúška v januári: **Descaling 25 l**, podľa nej sa zariadi zvyšok.
   - Spraviť **dva výpočty**: A) dnešné hotové fľaše, B) 25 l + vlastné plnenie (liter + doprava/clo + prázdna fľaša a rozprašovač + etiketa + čas plnenia + straty).
   - Vychádzať z `02_PRACA/ANALYZA_CIEN_2026-10.md`: nákup EUR × 15 → veľkoobchod × 1,468 → + 25 % MVA. Známe chyby: Glass Profi a Polisher 500 ml majú veľkoobchod s MVA drahší než e-shop; pri viacerých ostáva predajcovi len 11–21 %. Treba dve úrovne: vlastná spotreba firmy × ďalší predaj (polica vo fitness).
   - Chýba: doprava a clo na kus, skutočný kurz, EcoNeutral 100 ml, súpravy, PostNord.
   - Pri stáčaní overiť PRED spustením: povinnosti toho, kto plní a označuje (CLP etiketa, UFI/PCN, Produktregisteret), vhodné obaly pre kyslé výrobky.
   - Kým nie je cenník: kto prejaví záujem, dostane informácie o produktoch a že ponuku pošleme; **žiadne čísla**.
0. 🤖 **PROJEKT DŇA 16. 12. — pomocní agenti na získavanie klientov** (Luk 15. 12. v noci: „postavíme, otestujeme, potom roztiahneme aj do Monikinho agenta na ponuku strihov pre krajčírstva“).
   - **A) Hľadač klientov + oslovenie** (začíname týmto — najbližšie k zákazkam): nájde firmy na webe, zistí čo robia, pripraví osobné oslovenie, zapíše do zoznamu kontaktov. Odošle sa až po „áno“.
   - **B) Marketing na sociálnych sieťach**: cez Metricool (FB, IG, TikTok, Google profil) — analytika, najlepší čas, návrhy príspevkov ako koncept; zverejniť až po „áno“.
   - **Stav 15. 12. popoludní:** ✅ schránka **salg@isokor-skandinavia.no** založená (One.com, spamový filter tam vypnutý) · ✅ preposielanie do isokor.agent overené (test z litenhusservice dorazil; padol do spamu → Luk „nie je spam“) · ✅ registre povolené v cloude (data.brreg.no — API vracia e-mail/telefón/web, filter podľa odboru a obce; 1881, proff, gulesider) · ✅ Metricool pripojený (FB, IG, TikTok, Threads, GBP, YouTube).
     ✅ **Odosielanie hotové (15. 12. 14:38):** filter `to:salg@` → nikdy spam + štítok **Salg**; „Odoslať ako“ salg@ (send.one.com 587 TLS) = **predvolená**; test odišiel ako `Isokor-Skandinavia AS <salg@isokor-skandinavia.no>`. Agent posiela cez Gmail konektor po „áno“. Návod → `07_SCHEMY/ODOSLAT_AKO_DOMENA.md`.
     Pasca: test poslaný z isokor.agent na salg@ sa nevráti do Doručenej (Gmail skryje vlastnú správu) — testovať z inej adresy.
   - **C) Odosielanie z domény** = prístup, nie agent: Luk založí na One.com schránku (návrh `salg@isokor-skandinavia.no`, vystupuje „Iso, asistent Isokor“) → v Gmaile isokor.agent „Odoslať ako“ → posiela Gmail konektor. Každý e-mail po „áno“; max 10–20 osobných správ denne (nová doména = riziko spamu).
   - **Ďalej:** A) hľadač klientov — postaviť, keď Luk vyberie segment; B) marketing (Metricool) — týždenný prehľad + koncepty.
   - **Otvorená otázka pre Luka (ako prvá):** ktorý segment hľadať najprv — správcovia nehnuteľností / hytte-firmy, alebo iný (sklenári, upratovacie firmy, pohrebníctva pre Gravsteinvask)?
   - **Potom:** rovnaký vzor do Monikinho agenta (Skredderstuen — ponuka strihov krajčírstvam). Monikin agent je samostatný; prenášať len všeobecný vzor, nie Isokor údaje.
   - Pasca: weby firiem bývajú z cloudu blokované (proxy) → overiť hneď na začiatku, čo agent reálne prečíta; čo nie, dodá Luk.
1. 🪟 **Fermin Bjerke Rodriguez – Profilco** (follow-up po Boligmesse odoslaný 23. 11.): termín 4. 12. prešiel → **agent navrhne follow-up** (po „áno“ odošle Luk). `02_PRACA/emaily/2026-11-23_Fermin_Profilco_oppfolging_messe.md`
2. 🦟 **Halvor – GreenGuard po sezóne** (e-mail 23. 11.): termín 4. 12. prešiel → **navrhnúť follow-up**. Na stretnutí: predaj z 12 ks, zvyšok späť, ponuka 2027 (GreenGuard + Cleaner, Kjøleskapsrens, EcoNeutral, Sofarens, feriepakker). `02_PRACA/emaily/2026-11-23_Halvor_GreenGuard_etter_sesong.md`
3. 🧪 **Sklenárska firma chce fľaše na test:** Luk pošle 2–3 produkty, odpoveď pýta adresu (`02_PRACA/emaily/2026-11-26_sklo_odpoved_testovanie.md`); doplniť, ktorá firma.
4. 🪟 **Sklenárske firmy – prvé oslovenie:** návrh e-mailu čaká na Lukovu kontrolu (`…/2026-11-23_sklenarske_firmy_prve_oslovenie.md`); zoznam 15 firiem (`…_ZOZNAM.md`) — chýbajú e-maily a mená majiteľov.
5. 🌿 **Sunkost** (odoslané 26. 11.): **odpísali — zatiaľ nemajú záujem** (preposlané Line; zistené 15. 12.) → skúsiť znova o pol roka; mať po ruke INCI, dermatologické správy, V-Label certifikáty.
6. ✉️ **Smajli** (e-mail 29. 10.): odpoveď neznáma — Luk povie, či odpísal; inak follow-up.

## Pozor (čo by ďalšieho vypálilo)
- **Adresy z registra Brreg bývajú zastarané:** k 31. 12. sa vrátili 3 z 30, z webov firiem 0 zo 60. Nedoručenky kontrolovať aj hneď po dávke.
- **Zlučovanie do `main`:** viac okien píše v ten istý deň do denníka → konflikt; nechať oba zápisy.
- **Gmail konektor niekedy skryje správu** (`omittedContent`, SUSPICIOUS_CONTENT) — môže to byť odpoveď firmy → požiadať Luka o snímku štítku Salg.
- **Naplánovaná dávka beží v tomto okne** — okno nemazať ani nearchivovať, inak sa zastaví.
- **Push zoznamov kontaktov** môže zablokovať automatická kontrola (citlivé údaje) → Luk ho povolí jednorazovo.
- **Oslovovanie:** max 2 e-maily na firmu; kto sa neozve ani po pripomienke, má stav `bez_odpovede` a už nikdy znova. Firmy aj ENK, ale len všeobecné adresy (post@…), nie meno@ ani gmail. Zahrievanie 10→30/deň po týždňoch.
- **Oslovenia idú zo salg@** (predvolená v isokor.agent) — všetko, čo agent odošle z Gmailu, ide ako salg@. Fitness E1 a E2 majú trvalý súhlas, všetko ostatné po „áno“; denný limit podľa `nastavenie.json`. Odpovede: `label:salg`. Návod a pasce → `07_SCHEMY/ODOSLAT_AKO_DOMENA.md`.
- Cloud nemá prístup na IMAP/SMTP (len HTTPS) → schránky len cez Gmail, nikdy heslo do cloudu.
- Odpovede konkrétnym ľuďom, ceny a nové texty: agent pripraví, odošle sa až po Lukovom „áno“.

## Hotové (súhrn)
- **28.–30. 12. Fitness:** text v3 (E1+E2) schválený, 80 oslovených, databáza s ochranou proti dvojitému odoslaniu, overovanie domén pred dávkou, denná úloha po–pi 9:17.
- **19. 12. Oslovovanie e-mailom:** zložka `02_PRACA/oslovovanie/`, nástroj `oslovovanie.py`, agent `hladac-klientov`; SPF zapnuté na One.com (Aida) a overené; šablóna sklenárstva ✅ (podpis Lukas Hric).
- **Aker Solutions (M. Yoga, 20. 11.):** dopyt cez kontaktný formulár e-shopu — chceli úpravu kvality vody (nie čistenie vodného kameňa). Luk odpísal a preposlal známemu s filtračnými systémami na vodu; odpoveď od nich neprišla. Uzavreté (Luk 10. 12.).
- **Ekra & Voie (sklenári):** nová adresa post@ekraglass.no (stará post@ekra-voie.no nefunguje) — Luk vie.
- **Okt–nov 2026:** oslovení Smajli, Profilco (Fermin), Halvor (GreenGuard), Sunkost; šablóna pre sklenárske firmy; zoznam 15 sklenárskych firiem.

ĎALŠÍ KROK: po 4. 1. 2027 9:17 — odpovede a pripomienky (najviac 15); pi 1. 1. sviatok, neposiela sa. Veľkoobchodný cenník, keď Luk pošle tabuľku. Pripomienky prvej dávky od po 4. 1. 2027. Popri tom follow-up Fermin a Halvor.
