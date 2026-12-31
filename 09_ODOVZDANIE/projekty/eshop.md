# Projekt: E-shop isokor-skandinavia.no

*Otvára sa príkazom `/projekt eshop`. Agent v tomto okne číta len tento súbor + spoločné pravidlá; do `09_ODOVZDANIE/AKTUALNE.md` zapisuje len jeden riadok stavu.*

## O projekte
- **Čo:** Web (Shopify): témy, úvodná stránka, produktové karty a metapolia, popisy, ceny, doprava, sklad, etikety, bezpečnostné listy (SDS), nebezpečné výrobky, Fera hodnotenia, AI chat, SEO, podmienky obchodu.
- **Súbory:** `02_PRACA/web_podstranky/`, `02_PRACA/web_uvod/`, `02_PRACA/etikety/`, `02_PRACA/sikkerhetsdatablad/`, `02_PRACA/zalohy/`, `02_PRACA/zalohy_temy/`, `02_PRACA/ESHOP_*.md`, `02_PRACA/SEO_ANALYZA_2026-10.md`, `02_PRACA/NAVRH_*.md`
- **Schémy:** `07_SCHEMY/ZVEREJNENIE_TEMY.md`, `07_SCHEMY/OBRAZKY_PRE_WEB.md`, `07_SCHEMY/ETIKETA_NA_FLASU.md`, `07_SCHEMY/AI_CHAT_SHOPIFY_INBOX.md`, `07_SCHEMY/ZALOHA_PRED_ZASAHOM.md`, `07_SCHEMY/NOVA_SLUZBA_NA_WEB.md`

## Stav
**Naposledy:** 2026-12-31 večer, okno „Novoročné želanie Nórsko“ — nová téma živá, balíčky bez Vianoc s celoročnými obrázkami.
Živá téma: **„Isokor – PO SVIATKOCH 2027 (s podstránkami)“** `…/156287566003` (od 31. 12. 2026). Vianočná „Isokor – JUL 2026 ceny + hviezdičky (24.11.)“ `…/156455600307` ostáva v knižnici na ďalšie Vianoce.

## Nedokončené — pokračovať tu
0. ⭐ **Muggfjerner — recenzie:** zbierať ďalšie (teraz 1,0 z 1, Benedicte); ak odpíše a bude spokojná → Fera „request_update“. ⏸ „Rist minst 5 sekunder“ zjednotiť na ostatných kartách — navrhnúť, meniť po „áno“.
1. 🛒 **Produktové karty 28/37 + Junior** → `02_PRACA/web_podstranky/README.md`. Zostáva: SW (H225), FVE (H318, 28 ks), FVP (0 ks), Wash-In (odstrániť „Oversetters merknad … Lotos Profi“), GreenGuard ⏸ jar, služby (Hytteservice, Gravsteinvask — šablóna ukazuje „På lager · levering“, nesedí), Feriepakken (koncept → presmerovať na Badepakken po „áno“). Postup: texty z etikety/SDS → Luk „áno“ → `metafieldsSet` → overiť.
   **Od Luka:** Fasaderens Plus 5 l (ADR 8) overiť s PostNord · SK etiketa SW EKO a Polisher · SDS Junior nahrať · SDS Multi Steinrens (= Gravsteinrens) a Peisglassrens · fotky pred/po (Fett- og flekkfjerner, LMS).
2. 👀 **Nová téma** — Luk 31. 12. potvrdil, že v prehliadači funguje (v Opere visel náhľad vianočnej témy, vyriešil odkaz `?preview_theme_id=`). Zostáva: na mobile tlačidlo chatu prekrývalo spodnú lištu na kúpu (videné v náhľade) → chat posunúť vyššie; „Kunne ikke laste inn hentetilgjengelighet“ pri kúpe v náhľade — overiť naživo. Luk vytlačí balíčky do A5 stojana: `02_PRACA/grafika/pakker_hele_aret_butikk_2xA5_paa_A4.pdf` (100 %, na šírku, rozrezať v strede).
3. 🧹 **Luk zmaže staré kópie tém** (konektor nesmie): `…/156453994675`, `…/156454387891`, `…/156454813875`, `…/156455436467`, „Dawn – úprava úvodnej stránky 2026-10-18“.
4. 📉 **Konverzia** (`02_PRACA/ESHOP_KONVERZIA_2026-11-24.md`): agent pripraví e-mail s prosbou o recenziu a UTM odkazy pre príspevky; merať týždenne. Doprava ostáva (nenavrhovať znova).
5. 🤖 **AI chat** (živý od 29. 11.): Luk otestuje ako zákazník na mobile; rozhodne, či telefón v Kunnskapsbase; právnik k podmienkam (odporúčanie).
6. 🔎 **SEO** (`02_PRACA/SEO_ANALYZA_2026-10.md`): krok 1 = Luk nastaví Google Search Console + Bing Webmaster (agent vedie po jednom kroku), potom Hytteservice SEO, kategórie, názvy, sezónne články.
7. ⚠️ **Nebezpečné výrobky — Luk overí/rozhodne:** nálepky NO (piktogramy, H/P vety), UFI/PCN (FVE a FVP nemajú — vypýtať od výrobcu), Produktregisteret pri ≥ 100 kg/rok, doprava LQ (aj Badepakken s Kalkfjerner). Týka sa: horľavé SW, Polisher, Glass Profi, Lotos Standard, FVP · žieravé LMS, Kalkfjerner, EcoDescal, Fasaderens Plus, FPC, WhiteWood · oči SW EKO, SWB, Antidugg, FVE. Nórske limity v SDS 8.1 (Fasaderens Plus, FPC) neoverené (Lovdata blokovaná).
8. 📄 **SDS — zvyšok, keď Luk pošle SK PDF:** Multi Steinrens 5 l, Peisglassrens; GreenGuard až na jar (prírodný, nie biocíd — nepripomínať). Postup `02_PRACA/sikkerhetsdatablad/README.md`.
9. 🏷️ **Etikety NO** — ďalšie, keď Luk pošle SK PDF. Otvorené: EcoNeutral vektorový originál, Antidugg etanol vs. izopropanol, body v `02_PRACA/etikety/README.md`.
10. ✨ **Isokor Glosy** (novinka, 23. 11.): texty `02_PRACA/web_podstranky/NAVRH_Glosy.md`; od Luka SDS + údaje výrobcu + tovar → NO etiketa a produkt.
11. 🧾 **Popisy na rozhodnutie Luka:** Wash-In poznámka prekladateľa, Antidugg zvyšky HTML, Lotos Standard „helsemessig trygg“, FVP bez zmienky o horľavosti. (Biocídne tvrdenia výrobcu Luk schválil.)
12. 🌐 **Web audit — zvyšok:** pruh dopravy hore (zapína Luk) · vypredané FVP, Fasaderens Plus 5 l, SW 5 l — doobjednať/skryť · Om oss — fotky interiéru.
13. 💰 **Marža a ceny:** chýbajú nákupné ceny EcoNeutral 100 ml a súprav, reálna cena PostNord; Glass Profi a Polisher 500 ml lacnejšie než veľkoobchod s DPH (Luk opraví tabuľku); kurz 15 NOK/EUR overiť. Vyhodnotenie cien (objednávky vs. 27. 8.–26. 10.) ešte nespravené.
14. Drobnosti od Luka: #1027 (248 NOK) označiť ako zaplatené · Google firemný profil (adresa, hodiny, fotky) · odinštalovať **Lovable** (agent potom overí cez API, že zmizla aj predajný kanál) · vymeniť **API kľúč Fery** (bol v chate) a nový uložiť cez formulár.

## Pozor (čo by ďalšieho vypálilo)
- **Živá téma:** meniť len po Lukovom „áno“. Od 31. 12. `theme_bash` → `theme_commit` → `theme_publish` funguje; na živej téme je commit vidno až po publish. Nástroje tém majú limit (čakať ~1 min medzi volaniami, screenshot často odmietne). Názov témy max 50 znakov. „Na webe vidím inú verziu“ = náhľad → `?preview_theme_id=`.
- **Metapolia produktov idú online hneď** → vždy najprv „áno“. `faq.a` sa vypisuje ako HTML. Popis: `productUpdate` prepíše celý text → overiť SHA-256 (`translatableResource` → `body_html`). Výmena PDF cez `fileUpdate` mení `?v=` → upraviť aj odkaz.
- **Tvrdenia:** len z etikety/SDS; pri H314/H225 varovanie v „Ikke bruk“, nikdy „trygg/skånsom/ufarlig“. Biocídne tvrdenia výrobcu Luk schválil (Baderomsrens, Muggfjerner, Clinic, Universalrens). LMS a kov: nepropagovať pozinkované/hliník (SDS 10.5), vetu „laget med sitron-, vin- og melkesyre“ nepoužívať.
- **Fera:** hodnotenia vkladá app embed (nie sekcia) — presun skriptom nefunguje; zmeny cez API Fery idú hneď naživo; záloha `02_PRACA/zalohy_temy/fera_widgety_PRED_2026-11-24.json`.
- **Shopify API pasce:** `inventorySetQuantities` potrebuje `@idempotent` + `changeFromQuantity` · alt texty cez `fileUpdate` · `menuUpdate` nahrádza celé menu (záloha!) · `collectionCreate(collection:)` · produkt bez `requiresShipping` nejde do doručovacieho profilu · `publishablePublish` s budúcim dátumom berie len Online Store + Google · `updatedAt` posunuté o +12 h · predvolená šablóna `page.json` má galériu náhrobkov → `templateSuffix: tjenester`/`sertifikater`.
- Ceny: zmena = najprv záloha do `02_PRACA/zalohy/`, potom overiť čítaním. Badepakken má vlastný sklad (20) — predaj neodráta fľaše, stráži Luk. SDS na webe bez „på norsk“. SK originály: tabuľky sú často obrázky.
- Web, `cdn.shopify.com` a Fera dokumentácia sú z cloudu blokované → zobrazenie overuje Luk na mobile.

- **Popis Badepakken nechať bez zmeny** (Luk 31. 12.) — neotvárať znova.

## Hotové (súhrn)
- **31. 12.:** ✅ téma PO SVIATKOCH 2027 živá: sekcie produktu, 10 šablón, Junior v „Populært“, „Få ukens tilbud på e-post“, hodnotenia pod blogom, Inbox chat zapnutý (Cwill vypnutý), Metricool kód v `theme.liquid` overený. Badepakken + Kjøkkenpakken: celoročné obrázky, „Fordelspakke“, vianočné texty preč (záloha `02_PRACA/zalohy/balicky_vianocne_texty_PRED_2026-12-31.md`); web 349 kr, obchod 249 kr.
- 2026-12-15: „Isokor SW treimpregnering“ pridaný do kolekcie *Rengjøring av fasade, tak, belegningsstein og treverk* (menu „Fasade, tak, belegningsstein og treverk“, ručná kolekcia, teraz 8 produktov). SW EKO tam už bol.
- **10. 12.:** Fera 1★ Muggfjerner (#1045, overená, nedá sa zmazať) → Luk poslal e-mail + verejná odpoveď obchodu na Fera (`POST /v3/private/reviews/<id>/reply`); karta Muggfjerner: pretrepať min. 5 s, FAQ silikón + tmavé škvrny (záloha `02_PRACA/zalohy/produkt_Muggfjerner_PRED_2026-12-10.json`).
- **Okt 2026:** audit webu, nórske názvy a SEO produktov, nová doprava podľa výšky objednávky, Universalrens (ex Cleaner Home) s presmerovaním, 12 nórskych etikiet, bezpečnostné listy NO na webe, práva značky a licencie od výrobcu vybavené.
- **17.–19. 11.:** nový dizajn webu a vianočná úvodná stránka, jedna šablóna produktu pre všetkých 37, produktové karty 28/37, nový produkt Junior, Baderomssett 1 199 kr.
- **24. 11.:** stránka produktu v samostatných sekciách, hodnotenia Fera dole (produkty aj úvodná).
- **29. 11.:** podmienky obchodu a angrerett opravené, AI chat (Shopify Inbox) živý.
- **2. 12.:** formulár na úvodnej stránke „Få ukens tilbud på e-post“; MVA 25 % v Shopify zapnutá (pozri účtovníctvo).
ĎALŠÍ KROK: produktové karty — FVE (texty zo SDS a popisu) → Luk „áno“ → zapísať; potom SW, Wash-In, FVP. (15. 12.: SW treimpregnering už je v kategórii fasáda/treverk.)
ĎALŠÍ KROK: produktové karty — FVE (texty zo SDS a popisu) → Luk „áno“ → zapísať; potom SW, Wash-In, FVP.
