# Ukens produkt — týždenná kampaň jedného produktu (−20 %, ne → pi)

**Kedy sa použije:** každý týždeň. Nedeľa ráno nyhetsbrev + štart, cez týždeň obsah o tom istom produkte, v piatok o polnoci koniec zľavy.
**Prvýkrát pripravené:** 2026-12-01 (Kjøleskapsrens, týždeň 6.–11. 12.) — `02_PRACA/ukens_produkt/`.

## Týždenný rytmus
| Kedy | Kto | Čo |
|---|---|---|
| **pondelok** | agent | výsledky minulého týždňa do `KAMPAN.md` (predaje so zľavou, e-mail, dosah) |
| do **stredy** | Luk | pošle video/fotky ďalšieho produktu (aj 10–15 s z mobilu stačí) |
| **štvrtok** | agent | nový priečinok + JSON → grafiky, karusel, Reel, `KAMPAN.md` s textami NO |
| **piatok/sobota** | Luk | „áno" / opravy |
| **sobota** | agent | zľava (automatická, plánovaná), Súbory, Metricool ne–pi |
| **sobota** | Luk | nyhetsbrev v Messaging → naplánovať ne 9:30 (`NEDELNY_EMAIL.md`) |
| **nedeľa** | — | beží samo; agent overí zverejnenie |

## Kroky agenta (štvrtok)
1. Produkt z API: cena, sklad (≥ ~10), `availableForSale`, handle, popis; SDS oddiel 2 (piktogramy? → či smieme „trygg/der maten står").
2. `mkdir 02_PRACA/ukens_produkt/<nedela>_<produkt>/{grafika,materialy}`; Lukove video do `materialy/`.
3. Snímky z videa: `ffmpeg -ss <t> -i video -frames:v 1 foto/<produkt>_f<t>.jpg` → pozrieť kontaktný hárok, vybrať 1 hlavnú + 4 na kroky.
4. `uker/<nedela>_<produkt>.json` (skopírovať minulý, zmeniť texty, ceny, fotky, `pos` = výrez snímky) → `node render.js …`.
5. Reel: `python3 reel.py --povodny-zvuk video.mp4 <koniec_klipu> story.jpg out.mp4 "0-3:…" …` — koniec klipu pred záberom so starou/anglickou etiketou.
6. `KAMPAN.md` — skopírovať minulý, prepísať. Všetky texty ≤ 500 znakov (Threads) — prepočítať skriptom.

## Zľava (po „áno")
`discountAutomaticBasicCreate`: produkt, `percentage: 0.2`, `startsAt` ne 00:00 Oslo, `endsAt` pi 23:59:59 Oslo (v zime UTC+1, v lete UTC+2!), bez kombinácie. Overiť čítaním: SCHEDULED, produkt, dátumy.

## Pasce
- ⚠️ **Automatickú zľavu produktová stránka neukáže** (vidno 149 kr, zľava až v košíku) → v textoch vždy „rabatten trekkes automatisk i kassen" + riadok navrch popisu produktu v ne, zmazať v so.
- ⚠️ **−20 % zo 149 = 119,20 kr** — písať presne, nezaokrúhľovať (cena v pokladni musí sedieť s reklamou).
- ⚠️ **Cena „før"** = najnižšia verejná cena za posledných 30 dní (nórske pravidlá). Ak bol produkt v akcii, „før"-cenu neuvádzať, len „20 % rabatt".
- ⚠️ Nyhetsbrev ide segmentu **„E-postabonnenter"** (aj ľudia z okienka na webe, ktorí nenakúpili) → **nikdy „takk for at du handlet"**.
- ⚠️ Tvrdenia: „fjerner opptil 99,99 % av proteinforurensning" (matrester, organisk smuss) **smieme** — je na etikete a ide o čistenie, nie dezinfekciu (Luk 2. 12.); nikdy ho nespájať s baktériami. Žiadne „uten kjemikalier" / „ufarlig".
- ⚠️ Balíky (Badepakken, Kjøkkenpakken) do zľavy nedávať — majú vlastnú cenu s dopravou; v e-maile môžu byť ako P.S.
- ⚠️ Ankety v Story Metricool nevie → Luk ručne v appke. TikTok foto len JPEG. Metricool nevie mazať príspevky.

## Čo agent spraví sám / kde čaká na „áno"
- sám: výber snímok, grafiky, video, texty, výsledky.
- čaká: výber produktu, zľava, Metricool, zmena popisu produktu/blogu; e-mail zadáva Luk.

## Anketa v Story na tablete (Instagram) — prešli sme s Lukom 1. 12. 2026 na skúšku
1. Profil → **+ v ľavom paneli** (pod srdiečkom). ⚠️ NIE malé + pri profilovej fotke — to otvorí „Poznámku“ (zavrieť X, nič nepísať).
2. Otvorí sa „Nový reel“ → dole v lište ťuknúť **PRÍBEH**.
3. Hláška o kamere a mikrofóne → **ignorovať** (netreba), ťuknúť štvorček galérie vľavo dole.
4. Vybrať video/fotku chladničky. ⚠️ Lukovo video končí záberom fľaše so starou anglickou etiketou „FRIDGE CLEANER“ → radšej fotku/snímku zo začiatku videa (prípadne `foto/kjol_f0.4.jpg` poslať do tabletu).
5. Hore ikona nálepky (štvorček so smajlíkom) → **ANKETA**.
6. Otázka „Hvor ofte vasker du kjøleskapet?“ → možnosti „Hver måned“ / „Før jul 🎄“ / „Når det lukter 😅“ (pole „Pridajte ďalšiu možnosť“ pre tretiu).
7. Hotovo (✓) → zdieľať do **Váš príbeh** — až vo štvrtok večer.
Zrušiť bez zverejnenia: X vľavo hore → „Zahodiť“.
Agent vedie po jednom kroku podľa Lukových snímok obrazovky (KÓD #7).

## Reel z videa s nahovoreným hlasom (od 2. 12. 2026)
`python3 02_PRACA/grafika/zdroj/ukens_produkt/reel_hlas.py video.mp4 out.mp4 --cena-od=<s> --zmrazit=2.5 "--cena=−20 %|119,20 kr|før 149 kr|t.o.m. fredag …|isokor-skandinavia.no" "0-3.9:…" … "12-99:…@top"`
Celé video + hlas ostáva, titulky dole (`@top` = hore), cenový panel na zábere produktu, posledný záber podržaný, zvuk sa na konci stlmí.
⚠️ Videá posielať **cez Google Drive / priamo súbor, nie cez Messenger** (Messenger rozmaže). Lina robí dve verzie (s hlasom a s textom) → hlasovú zobrať **bez titulkov** (titulky odhadom sa posúvajú oproti hlasu — Luk 2. 12.; prepis reči tu nevieme spraviť).
⚠️ Fľaša s pôvodnou etiketou „Fridge Cleaner" sa zatiaľ ukazuje zámerne (dopredávame edíciu). Grafiky: `flaske_foto` v JSON = fotka fľaše v rámčeku namiesto výrezu (rembg tu nie je).

## Pasce z 11. 12. 2026 (č. 2 Fett- og flekkfjerner)
- ⚠️ Shopify API: `productByHandle` už nejde → `productByIdentifier(identifier:{handle:…})`; `productCreateMedia` už nejde → `productUpdate(product:{id}, media:[…])` (pridá médium, staré ostanú).
- ⚠️ Lina môže poslať verziu s **vpálenými titulkami** → grafiky zo snímok orezať nad titulky (`crop=1080:1240:0:0`), Reel bez vlastných titulkov; preklepy v jej titulku prekryť pásom (`drawbox`, nepriehľadný) + opravený text. Čierny koniec videa odstrihnúť (`select=gt(scene,0.2)` nájde strihy).
- ⚠️ Sklad v Shopify nemusí sedieť so skutočnosťou (Fett: 9 vs. 40–45 ks) → pred kampaňou overiť s Lukom, inak sa produkt po pár predajoch „vypredá“.
- Pri ukážke karuselu posielať Lukovi **všetkých 6 slajdov**, nie výber (11. 12. myslel, že karusel chýba).

## Pasce z 28. 12. 2026 (č. 4 Lotos Standard)
- ⚠️ **Výrobok s klasifikáciou (SDS oddiel 2)** → do každého príspevku, e-mailu aj Story obrázka vety o nebezpečenstve; v JSON pole `advarsel`. Skontrolovať video: horľavý výrobok nesmie stáť pri sviečke/ohni.
- `reel_hlas.py --cena-y=190` dá cenový panel hore (keď sú dole vpálené titulky). Emoji v titulkoch videa nejdú (štvorček).
- Logo CapCut v rohu → orezať `crop=536:952:20:72` (zdroj 576×1024).
