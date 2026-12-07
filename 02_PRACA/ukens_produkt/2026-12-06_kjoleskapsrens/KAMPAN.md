# Ukens produkt č. 1 — Isokor Kjøleskapsrens · ne 6. 12. – pi 11. 12. 2026

*Pripravil agent 1. 12. 2026 (ut) · okno „Ukens produkt" · stav: ✅ **NAPLÁNOVANÉ 2. 12. (Luk „áno")** — zľava vytvorená, príspevky v Metricoole; ručne: e-mail (Messaging), anketa št.*
*Postup, ako to beží každý týždeň → `07_SCHEMY/UKENS_PRODUKT.md`*

## Produkt (overené cez Shopify API 1. 12.)
- **Isokor Kjøleskapsrens 500 ml** · https://isokor-skandinavia.no/products/isokor-kjoleskapsrens · `gid://shopify/Product/8399558049971`
- Cena 149 kr → **−20 % = 119,20 kr** · sklad **20 ks** · doprava podľa výšky objednávky (pod 400 kr = 99 kr)
- Bezpečnostný list: zmes **nie je klasifikovaná ako nebezpečná** (bez piktogramov) → „egnet der maten står" smieme.
- Kjøkkenpakken (349 kr s dopravou, obsahuje aj túto fľašu) ostáva bez zľavy — v e-maile ako P.S. (vyššia objednávka).

## Zľava — ako (návrh agenta)
**Automatická zľava 20 %, bez kódu**, len na tento produkt, sama sa zapne a vypne:
- `discountAutomaticBasicCreate` · názov „Ukens produkt – Kjøleskapsrens −20 %"
- začiatok **ne 6. 12. 00:00 Oslo** (`2026-12-05T23:00:00Z`) · koniec **pi 11. 12. 23:59 Oslo** (`2026-12-11T22:59:59Z`)
- `customerGets`: produkt 8399558049971, percentage 0.2 · nekombinovať s inými zľavami
- Prečo automatická a nie preškrtnutá cena: nedá sa zabudnúť vrátiť cenu — v piatok o polnoci skončí sama.
- ⚠️ Pasca: automatickú zľavu ukáže až košík/pokladňa, **produktová stránka ďalej ukazuje 149 kr**. Preto všetky texty hovoria „rabatten trekkes automatisk i kassen". Návrh: agent v nedeľu pridá navrch popisu produktu jeden riadok („Ukens produkt: 20 % rabatt t.o.m. fredag 11. desember – trekkes automatisk i kassen") a v sobotu ho zmaže (pripomienka nastavená).
- ⚠️ Nórske pravidlo o cenách: pri „před/før"-cene sa porovnáva s najnižšou cenou za 30 dní. Kjøleskapsrens bol 30 dní na 149 kr; Black Friday kód (27. 11., 15 %) bol len pre segment kupujúcich s kódom, nie verejná cena → „før 149 kr" považujem za v poriadku.

## Materiály → `grafika/`
| Súbor | Na čo |
|---|---|
| `ukens_kjoleskapsrens_portrait.jpg` 1080×1350 | hlavný príspevok FB/IG/Threads, Google |
| `ukens_kjoleskapsrens_square.jpg` 1080×1080 | e-mail, piatok, TikTok foto |
| `ukens_kjoleskapsrens_story.jpg` 1080×1920 | Story FB/IG, Snapchat |
| `ukens_kjoleskapsrens_karusell_1–6.jpg` 1080×1350 | návod „Slik vasker du kjøleskapet" (ut) |
| `ukens_kjoleskapsrens_reel_9x16.mp4` 17,4 s, **Linin hlas**, bez titulkov, na konci cenový panel | Reels, TikTok, YouTube Shorts (po) |
| `materialy/video_original_Luk.mp4` | Lukov originál (15 s) |
| `Kampanjeplan_Ukens_produkt_Kjoleskapsrens_NO.pdf` | **celý plán po nórsky pre kolegyňu** (7 strán; zdroj `dokument/kampanje_no.html`) |

Reel (2. 12.) = **Linino ostré video s nahovoreným hlasom** (`materialy/video_Lina_hlas.mp4`) **bez titulkov** (Luk 2. 12.: titulky sa posúvali oproti hovorenému slovu) + na zábere fľaše cenový panel −20 % / 119,20 kr, posledný záber podržaný 2,5 s. Skript `reel_hlas.py`. **Fľaša s pôvodnou etiketou „Fridge Cleaner“ ostáva zámerne** (Luk 2. 12.: najprv dopredáme túto edíciu, nová nórska etiketa neskôr) — aj v grafikách je fotka tejto fľaše. Postup v textoch zjednotený s Linou: pretrepať, nastriekať, nechať pôsobiť 2–3 min, utrieť vlhkou handrou.
Zdroj grafík: `02_PRACA/grafika/zdroj/ukens_produkt/` (šablóna pre každý týždeň).

---

## Kalendár týždňa
| Deň | Čas (Oslo) | Čo | Kde | Robí |
|---|---|---|---|---|
| **ne 6. 12.** | 00:00 | zľava −20 % sa zapne | Shopify | automaticky |
| | 9:30 | **Nyhetsbrev** | e-mail, segment „E-postabonnenter" (27) | Luk v Messaging |
| | 10:30 | Príspevok „Ukens produkt" (portrait) | FB, IG, Threads, Google | Metricool |
| | 12:00 | Story s odkazom | FB, IG | Metricool |
| **po 7. 12.** | 19:00 | **Reel** (video) | IG + FB Reels, TikTok, YouTube Shorts | Metricool |
| **ut 8. 12.** | 10:30 | **Karusel – návod** 6 slajdov | FB, IG (Threads 4) | Metricool |
| **st 9. 12.** | 10:30 | Tip „3 steder" + odkaz na blog | FB, IG, Threads | Metricool |
| **št 10. 12.** | večer | Story anketa „Hvor ofte vasker du kjøleskapet?" | IG | Luk v appke (ankety Metricool nevie) |
| **pi 11. 12.** | 10:30 | „Siste dag" (square) + Story 12:00 | FB, IG, Threads | Metricool |
| | 23:59 | zľava končí | Shopify | automaticky |
| **po 14. 12.** | | výsledky: predaje s zľavou, e-mail, dosah | → sem do súboru | agent |

Na každý komentár odpovedať v prvých hodinách (Meta potom ukazuje príspevok viac ľuďom). Agent pripraví odpovede, keď Luk pošle komentár.

---

## 1) Nyhetsbrev — ne 6. 12. 9:30
**Príjemcovia:** segment **„E-postabonnenter"** (`gid://shopify/Segment/472639373491`, `email_subscription_status = 'SUBSCRIBED'`) — **27 ľudí** k 1. 12. (26 s nákupom + 1 len z okienka na webe). Text preto **neďakuje za nákup**.
**Predmet:** Ukens produkt: et rent kjøleskap før jul – 20 % rabatt
**Text náhľadu:** Kjøleskapsrens for 119,20 kr fram til fredag. Ingen kode – rabatten trekkes i kassen.
**Obrázok:** `ukens_kjoleskapsrens_square.jpg` → odkaz na produkt · alt „Isokor Kjøleskapsrens – ukens produkt, 20 % rabatt"
**Tlačidlo:** Se Kjøleskapsrens → https://isokor-skandinavia.no/products/isokor-kjoleskapsrens

```
Hei,

fra nå av har vi en fast ordning på søndager: hver uke løfter vi fram ett produkt, viser hvordan det brukes, og gir 20 % rabatt på det fram til fredag.

Denne uken er det Isokor Kjøleskapsrens.

Før julematen skal inn, trenger de fleste kjøleskap en skikkelig runde. Det er sjelden selve vaskingen som er problemet. Det er lukten av vaskemiddel rett ved siden av maten, og at man må skylle etterpå.

Kjøleskapsrensen er laget for akkurat dette. Du rister flasken, sprayer på hyller, vegger og dørlister, lar det virke i 2–3 minutter og tørker av med en fuktig klut. Ingen skylling – maten kan settes rett inn igjen. Den fjerner opptil 99,99 % av proteinforurensning – altså matrester og organisk smuss – avfetter uten striper og tar vond lukt. Den kan brukes i kjøleskap, fryser og kjøleboks, innvendig og utvendig, og på kjøkkenbenker, hyller og plast-, glass- og metalldeler på apparater.

Den er naturlig, biologisk nedbrytbar og sertifisert med V-Label.

Denne uken koster den 119,20 kr i stedet for 149 kr. Du trenger ingen kode – rabatten trekkes automatisk i kassen. Tilbudet gjelder til og med fredag 11. desember.

[ Se Kjøleskapsrens ]

Et lite tips: tørk også over gummilistene på døra. Der samler det seg mest, og det er ofte der lukten sitter.

Vil du ha med fettfjerneren til komfyren og kjøkkenviften, er Kjøkkenpakken fortsatt 349 kr med frakt inkludert.

Neste søndag kommer et nytt produkt.

Med vennlig hilsen,

Lukas
Isokor Skandinavia
www.isokor-skandinavia.no
```

## 2) Ne 6. 12. 10:30 — príspevok „Ukens produkt" (portrait) · FB, IG, Threads (≤500 zn.), Google
```
Ukens produkt: Isokor Kjøleskapsrens – 20 % rabatt hele uken 🧊

Før julematen skal inn, trenger kjøleskapet en runde. Rist, spray på, la virke 2–3 minutter og tørk av. Ingen skylling.

Naturlig · Biologisk nedbrytbar · V-Label

Nå 119,20 kr (før 149 kr) til og med fredag 11. desember. Rabatten trekkes automatisk i kassen.
isokor-skandinavia.no/products/isokor-kjoleskapsrens

Hver søndag løfter vi fram ett nytt produkt.

#ukensprodukt #kjøleskap #julevask #isokor
```
*(všetky texty ≤ 500 znakov → sedia aj na Threads)* Google: rovnaký text bez hashtagov, tlačidlo „Bestill" → produkt.
**Story 12:00** (`story.jpg`): nálepka s odkazom na produkt, text nálepky „Se ukens produkt".

## 3) Po 7. 12. 19:00 — Reel · IG + FB Reels, TikTok, YouTube Shorts
```
Rist, spray, la virke 2–3 minutter og tørk av. Kjøleskapet klart til julematen, uten å skylle etterpå.

Ukens produkt: Isokor Kjøleskapsrens, 20 % rabatt t.o.m. fredag 11. desember.
isokor-skandinavia.no

#kjøleskap #julevask #rengjøringstips #renhold #isokor
```
YouTube názov: **Slik vasker du kjøleskapet uten å skylle etterpå | Isokor Kjøleskapsrens**
Vo videu hovorí Lina, bez titulkov; na konci cenový panel.

## 4) Ut 8. 12. 10:30 — karusel návod (6 slajdov) · FB, IG · Threads slajdy 1, 2, 4, 6
```
Slik vasker du kjøleskapet – uten å skylle etterpå 👇

1. Tøm hyllene og ta ut skuffene.
2. Rist flasken og spray på hyller, vegger og dørlister.
3. La det virke i 2–3 minutter.
4. Tørk av med en fuktig klut.
5. Sett maten rett inn. Ingen skylling.

Lagre innlegget til juleklargjøringen.

Denne uken: Isokor Kjøleskapsrens 119,20 kr (før 149 kr), t.o.m. fredag.
isokor-skandinavia.no/products/isokor-kjoleskapsrens

#kjøleskap #julevask #rengjøringstips #isokor
```

## 5) St 9. 12. 10:30 — tip + blog · FB, IG, Threads (obrázok: karusel_3 alebo square)
```
3 steder de fleste glemmer når de vasker kjøleskapet:

Gummilistene på døra – her samler det seg smuss, og det er ofte her lukten sitter.
Under grønnsaksskuffene – ta dem helt ut.
Det lille hullet i bakveggen – smeltevannet renner ut der. Er det tett, blir det vann og lukt i bunnen. En bomullspinne gjør jobben.

Mer om kjøleskapsvask på bloggen vår:
isokor-skandinavia.no/blogs/nyheter/slik-far-du-et-skinnende-rent-kjoleskap-helt-uten-kjemikalier

#kjøleskap #rengjøringstips #julevask
```
**Blog (existujúci článok 31. 7.):** ✅ **Luk 2. 12.: e-shop a blog ostávajú, ako sú** (text výrobcu). Pôvodný návrh agenta bol opraviť 3 vety — inak by sme v týždni posielali ľudí na tvrdenia, ktorým sa vyhýbame:
- „Fjerner opptil 99,99 % av proteinforurensning … eliminere usynlige bakterier" → **99,99 % proteinforurensning nechať** (je na etikete výrobcu, ide o čistenie — odstránenie zvyškov jedla a organickej špiny), ale **vyhodiť „bakterier“** (tvrdenie o baktériách = biocíd). Luk 2. 12.: nie je to dezinfekcia, odstraňuje proteínové znečistenie, zvyšky jedla, odmasťuje.
- „helt uten kjemikalier / kjemikaliefri" (aj v nadpise) → „med naturlige ingredienser" (všetko je chémia; Forbrukertilsynet také tvrdenie nemá rád). URL článku nechať, mení sa len text.
- „helt ufarlig" → „skånsom".
- navrch článku odkaz „Ukens produkt: 20 % t.o.m. 11. desember" (v sobotu zmazať).
To isté je aj v popise produktu — patrí to oknu „Produktové karty", tu len upozorňujem.

## 6) Št 10. 12. — Story anketa (Luk v IG appke)
Anketa: **„Hvor ofte vasker du kjøleskapet?"** — „Hver måned" / „Før jul 🎄" / „Når det lukter 😅". Druhý Story: `story.jpg` s odkazom.
(Metricool ankety nevie, preto ručne — 1 minúta.)

## 7) Pi 11. 12. 10:30 — „Siste dag" (square) · FB, IG, Threads + Story 12:00
```
Siste dag med ukens pris 🧊

Isokor Kjøleskapsrens koster 119,20 kr (før 149 kr) ut i dag, fredag 11. desember. Rabatten trekkes automatisk i kassen.

På søndag kommer et nytt produkt.
isokor-skandinavia.no/products/isokor-kjoleskapsrens

#ukensprodukt #julevask #isokor
```
*(Nie je to falošná naliehavosť — zľava naozaj končí o polnoci.)*

---

## Čo spravím po tvojom „áno"
1. Vytvorím automatickú zľavu (parametre vyššie) a overím čítaním: stav SCHEDULED, správny produkt, správne dátumy.
2. Nahrám grafiky a Reel do Shopify Súborov (verejné odkazy pre Metricool).
3. Naplánujem v Metricoole ne–pi podľa kalendára; pošlem ti odkazy na plánovač.
4. Ty: e-mail v Messaging (postup `07_SCHEMY/NEDELNY_EMAIL.md`, segment **E-postabonnenter**), test na mobil, naplánovať ne 9:30.
5. Ne po 10:30 overím zverejnenie (PUBLISHED + odkaz); po 14. 12. výsledky sem.


## ✅ NAPLÁNOVANÉ 2. 12. 2026 (Luk „áno“)
**Zľava:** `gid://shopify/DiscountAutomaticNode/1280551387315` „Ukens produkt – Kjøleskapsrens −20 %“, automatická, len produkt Isokor Kjøleskapsrens, 0.2, ne 6. 12. 00:00 – pi 11. 12. 23:59 Oslo, kombinuje sa len s dopravou; stav **SCHEDULED** (overené čítaním).

**Shopify Súbory (verejné odkazy, `?v=1796222173`):** `cdn.shopify.com/s/files/1/0719/7389/6371/files/` + ukens_kjoleskapsrens_portrait.jpg · _square.jpg · _story.jpg · _karusell_1–5.jpg · _reel_9x16.mp4 (GenericFile, plná kvalita).

**Metricool (autoPublish):**
| Kedy (Oslo) | Čo | Siete | Plánovač |
|---|---|---|---|
| ne 6. 12. 10:30 | príspevok „Ukens produkt“ (portrait) | FB, IG, Threads | [odkaz](https://app.metricool.com/planner/calendar?blogId=7484747&openWithPostUuid=-4522798093556758427) |
| ne 6. 12. 10:35 | Google publikácia (square) | Google | [odkaz](https://app.metricool.com/planner/calendar?blogId=7484747&openWithPostUuid=-5597787110003947290) |
| ne 6. 12. 12:00 | Story | FB, IG | [odkaz](https://app.metricool.com/planner/calendar?blogId=7484747&openWithPostUuid=515531481283971256) |
| po 7. 12. 19:00 | Reel (Linin hlas) | FB Reel, IG Reel, TikTok, YouTube Short | [odkaz](https://app.metricool.com/planner/calendar?blogId=7484747&openWithPostUuid=-7317287902562071274) |
| ut 8. 12. 10:30 | karusel 6 | FB, IG | [odkaz](https://app.metricool.com/planner/calendar?blogId=7484747&openWithPostUuid=-2973185268591933026) |
| ut 8. 12. 10:30 | karusel 4 | Threads | [odkaz](https://app.metricool.com/planner/calendar?blogId=7484747&openWithPostUuid=125253297259825126) |
| st 9. 12. 10:30 | tip „3 steder“ + blog | FB, IG, Threads | [odkaz](https://app.metricool.com/planner/calendar?blogId=7484747&openWithPostUuid=2560072823125197797) |
| pi 11. 12. 10:30 | „Siste dag“ (square) | FB, IG, Threads | [odkaz](https://app.metricool.com/planner/calendar?blogId=7484747&openWithPostUuid=4736678417848746544) |
| pi 11. 12. 12:00 | Story | FB, IG | [odkaz](https://app.metricool.com/planner/calendar?blogId=7484747&openWithPostUuid=-1166105884072917494) |

**Ručne (Luk):** e-mail v Messaging na ne 6. 12. 9:30 — texty na kopírovanie `02_PRACA/emaily/2026-12-06_nyhetsbrev_Ukens_produkt_Kjoleskapsrens.md` (+ obrázok `ukens_kjoleskapsrens_email_foto.jpg` bez play → odkaz na produkt) (segment E-postabonnenter, obrázok `ukens_kjoleskapsrens_square.jpg` je už v Shopify Súboroch) · št 10. 12. večer anketa v IG Story (agent povedie) · Story odkaz-nálepka na IG sa cez Metricool nedá → ak chceš klikací odkaz v Story, pridaj ho ručne v appke.

**Video na stránke produktu (2. 12., Luk):** Linina verzia s hudbou (`materialy/video_Lina_hudba.mp4` → H.264 `grafika/kjoleskapsrens_produktvideo.mp4`) pridaná k produktu Kjøleskapsrens ako 2. médium (`gid://shopify/Video/34236532261043`, READY). Shopify ho zmenší na 606×1080 — na stránke produktu to stačí.


### ✅ Overené ne 6. 12. 12:15 (agent)
- Zľava **ACTIVE** (použitá 0× k 12:15).
- 10:30 FB [príspevok](https://facebook.com/122216737250920172/posts/122227317440920172) · IG [príspevok](https://www.instagram.com/p/DgmiYQJCFMa/) · Threads [príspevok](https://www.threads.com/@isokor_skandinavia/post/DgmibxVDVUS) — PUBLISHED
- 10:35 Google [publikácia](https://local.google.com/place?id=5296335594512313323&use=posts&lpsid=CAIQACoeChxtc3BfaDp3eU82RmFicEhJTFZfTmQtUzBvUWh3) — PUBLISHED
- 12:00 Story FB [odkaz](https://facebook.com/122216737250920172/posts/2540899663085113) · IG [odkaz](https://www.instagram.com/stories/isokor_skandinavia/4046119239026263124) — PUBLISHED
- E-mail (Messaging) agent overiť nevie (nemá API) — či odišiel o 9:30, vidí Luk v Messaging.


### ✅ Reel overený po 7. 12. 19:46 (agent)
Video sa zverejňovalo ~30 min (o 19:20 ešte PUBLISHING) — pri videu normálne.
- FB [Reel](https://facebook.com/reel/1475720973951619) · IG [Reel](https://www.instagram.com/reel/DgqF7KDPYSI/) · TikTok [video](https://www.tiktok.com/@isokorskandinavia/video/7716633735973637409) · YouTube [Short](https://www.youtube.com/shorts/rhdZaAniHFw) — PUBLISHED

## Popis produktu pre kampaň (Luk 2. 12.)
Do nórskeho PDF pridaná sekcia „Om produktet – fra produktbeskrivelsen“: čo to je, čo odstraňuje a výsledok, na čo sa používa, postup (pretrepať, nastriekať, 2–3 min, vlhká handra, bez oplachovania, ~100 ml/m²), tip Isokor Polish, skladovanie — z popisu produktu na webe (preklad výrobcu). Vynechané len „og bakterier“.

## Výsledky (po 14. 12.)
*(doplní agent)*
