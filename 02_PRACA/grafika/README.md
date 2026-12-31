# Grafika — zásobník návrhov

*Hotové grafiky pre web a siete. Zdroj je HTML, PNG sa prerenderuje: `node zdroj/render.js` (Playwright).*

## Doprava podľa výšky objednávky (2026-10-26)
Text: „Frakt i hele Norge · Jo mer du handler, jo billigere frakt“ — under 400 kr 99 kr · fra 400 kr 49 kr (halv frakt) · fra 700 kr 0 kr (gratis frakt) · „Sendes med PostNord · Alle priser inkl. mva“ · isokor-skandinavia.no.
Farby: šalviová #eef3ec, tmavozelená #1f4d36; písmo Assistant (ako téma webu).

| Súbor | Rozmer | Na čo | Stav |
|---|---|---|---|
| `frakt_banner.png` | 2000 × 640 | úvodná stránka (počítač) | |
| `frakt_square.png` | 1080 × 1080 | vyskakovacie okno, Facebook | |
| `frakt_mobile.png` | 1080 × 1350 | mobil, Instagram | |

- 2026-10-26: Luk jeden z nich použil sám (ktorý a kde — doplniť, keď povie). Zvyšné nechať v zálohe, vrátime sa k nim.
- Pri zmene cien dopravy (hranice 400/700, sadzby 99/49) treba grafiky prerenderovať — upraviť `zdroj/frakt.html`.

## Badepakken — vianočná ponuka (2026-10-26)
„Julepakke · Julen starter med et rent bad“ — LM Descaling + Bath Cleaner, **begge for 349 kr inkl. frakt**, „hver for seg 397 kr med frakt – du sparer 48 kr“ (2 × 149 + 99). Pred/po: dvere sprchy s vodným kameňom → čisté (Lukove fotky). Fľaše = Lukove fotky, pozadie odstránené (rembg isnet, zvyšok činelu ručne vymazaný).
Farby: ihličnatá zelená #0f3326, zlatá #d9b56b; písmo Fraunces + Assistant. Starý návrh („Gjør kupp på Badepakken!“, AI fľaše) nahradený.

| Súbor | Rozmer | Na čo |
|---|---|---|
| `badepakken_jul_portrait.png` | 1080 × 1350 | Instagram/Facebook feed |
| `badepakken_jul_square.png` | 1080 × 1080 | feed, vyskakovacie okno, produktová fotka |
| `badepakken_jul_story.png` | 1080 × 1920 | Story / Reels |

Zdroj: `zdroj/badepakken_jul/` → `node render.js` (výstup do `02_PRACA/grafika/`).

**Verzia do obchodu (A4 na tlač):** `badepakken_butikk_a4.pdf` (210 × 297 mm) + `badepakken_butikk_a4.png` (300 dpi) — „Begge for 249 kr“, „Julepris“, „Kjøp begge sammen her i butikken“, bez dopravy; v rohoch nórska výzdoba (smrekové vetvičky, šišky, jarabina, pletené srdiečko julekurv — vektor, kreslí funkcia `pynt()`). Render: `node render.js ../.. butikk a4` (bez `a4` = mobilné formáty).
⚠️ Produkt „Isokor Badepakken“ (349 kr) je v Shopify **DRAFT** a pri cene 349 by sa pripočítala doprava 99 kr → treba vyriešiť „inkl. frakt“, kým sa grafika zverejní.

### Video Story Badepakken (2026-10-26)
`badepakken_jul_story.mp4` — 13 s, 1080 × 1920, 30 fps, **bez zvuku** (hudbu pridá Luk v Instagrame/TikToku).
Scény: „Før – Kalk på dusjdøra?“ (0–3 s) → stierka na „Etter – Blank igjen, uten harde kjemikalier“ (3–6 s) → fľaše + „Julen starter med et rent bad“ + „Begge for 349 kr inkl. frakt“ + „spar 48 kr“ + isokor-skandinavia.no (6–13 s). Sneží celý čas.
Zdroj: `zdroj/badepakken_jul/video.html` + `frames.js` (snímky) → `ffmpeg -framerate 30 -i frames/f%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 18`.

### Video na šírku Badepakken (2026-10-27)
`badepakken_jul_wide.mp4` — 13 s, 1920 × 1080, bez zvuku, na web (úvodná stránka / produkt). Rovnaký príbeh ako Story: fotka vľavo v rámčeku, text vpravo → fľaše vpravo, nadpis + cena + adresa vľavo.
Zdroj: `zdroj/badepakken_jul/video_wide.html` + `frames_wide.js`.

## Kjøkkenpakken — vianočná ponuka (2026-10-30)
„Julepakke · Julen starter med et rent kjøkken" — Kjøleskapsrens + Fett- og flekkfjerner, **begge for 349 kr inkl. frakt**, „hver for seg 397 kr med frakt – du sparer 48 kr". Rovnaký dizajn ako Badepakken (séria). Dole namiesto pred/po tri ikony: Kjøleskap · Fryser · Komfyr og benk.
Fľaše = Lukova fotka Cleaner, vystrihnutá, **nalepené nové nórske etikety** (schéma `07_SCHEMY/ETIKETA_NA_FLASU.md`).

| Súbor | Rozmer | Na čo |
|---|---|---|
| `kjokkenpakken_jul_portrait.png` | 1080 × 1350 | Instagram/Facebook feed |
| `kjokkenpakken_jul_square.png` / `.jpg` | 1080 × 1080 | feed, hlavná fotka produktu (JPEG pre TikTok) |
| `kjokkenpakken_jul_story.png` | 1080 × 1920 | Story / Reels |
| `kjokkenpakken_produkt.jpg` | 2048 × 2048 | produktová fotka (obe fľaše, svetlé pozadie) |

Zdroj: `zdroj/kjokkenpakken_jul/` → `node render.js` (grafika), `python3 packshot.py` (fotka), `python3 nalep.py` (fľaše).

### Kjøkkenpakken — nórska verzia (2026-10-30, Luk chcel „viac nórske, chytľavé, iná farba")
„Ribbe eller pinnekjøtt? *Rent kjøleskap uansett.*" — vtip na večný nórsky spor o vianočné jedlo. Julerød #b3202d + krémová #fbf3e4, pletený pás so **selburose** (nórsky vzor z vianočných svetrov) hore a dole, cenovka ako vianočná visačka „Begge for 349,- · Frakt inkludert" (nórsky zápis ceny „349,-"), fľaše na krémovom tanieri. Písmo DM Serif Display + Assistant.

| Súbor | Rozmer |
|---|---|
| `kjokkenpakken_norsk_portrait.png` | 1080 × 1350 |
| `kjokkenpakken_norsk_square.png` / `.jpg` | 1080 × 1080 |
| `kjokkenpakken_norsk_story.png` | 1080 × 1920 |

Zdroj: `zdroj/kjokkenpakken_jul/norsk.html` → `node render_norsk.js`.

**Verzia do obchodu (stôl):** `kjokkenpakken_butikk_story.png` / `_portrait` / `_square` — „Begge for 249,-“, „Julepris“, bez dopravy a bez PostNord. Render: `node render_norsk.js ../.. butikk` (prepínač `?v=butikk`).
**A4 na tlač:** `kjokkenpakken_butikk_a4.pdf` (210 × 297 mm, bez okrajov) + `kjokkenpakken_butikk_a4.png` (2480 × 3508 px = 300 dpi). Render: `node render_norsk.js ../.. butikk a4`. Pasca: plátna (pletenina, sneh) sa kreslia podľa `?dpr=` / devicePixelRatio, inak sú pri 2× rozmazané. Pletenina sa kreslí v canvase z bitmapy `ROSE` (13 × 13 očiek).
✅ Luk 30. 10. vybral **červenú nórsku verziu** — hlavná fotka produktu Kjøkkenpakken, príspevok pi 6. 11., e-mail ne 8. 11. Zelená ostáva v zálohe.

### Video Kjøkkenpakken — nórska verzia (2026-10-30)
`kjokkenpakken_norsk_story.mp4` (1080×1920) a `kjokkenpakken_norsk_wide.mp4` (1920×1080) — 14 s, s hudbou (`hytteservice/hudba.py`, hracia skrinka). Scény: „Ribbe – eller pinnekjøtt?" → „Uansett: kjøleskapet trenger en vask før julematen" → fľaše na tanieri, visačka 349,- spadne a zahojdá sa, „du sparer 48,-", isokor-skandinavia.no. Pletený pás sa posúva, sneží.
Zdroj: `zdroj/kjokkenpakken_jul/video_norsk.html` (`?f=wide` pre šírku) + `frames_norsk.js` (`OUT=…`, `WIDE=1`).
## Video Cleaner — „Fra naturen til kjøkkenbenken“ (2026-11-15)
> ⚠️ Návrhové videá (`cleaner_natur_*.mp4`, `econeutral_*.mp4`, ~400 MB) nie sú v `main` — ležia vo vetve `ccr-59849eec-ocwgzz` (PR #47). Skripty a postup sú tu. (presunuté 15. 12.)
`cleaner_natur_story.mp4` — 15 s, 1080 × 1920, 30 fps, s hudbou (vlastná, `zdroj/cleaner_natur/hudba.py`). Produkt: **Isokor Fett- og flekkfjerner** (SK: Cleaner). Štýl: decentný, prírodný, skoro luxusný — krémový papier, tmavozelená, zlatá; písmo Cormorant Garamond + Jost.
Scény: rastliny zo zloženia sa samy nakreslia — Appelsin, Sitron, Mandel, Seder („Det begynner i naturen“) → zlaté kvapky oleja z nich stečú do jednej („Ekte planteoljer · Dråpe for dråpe“) → kvapka padne do fľaše („Samlet i én flaske“) → zelená kamenná linka s mastnotou, sprej, utretie, lesk („Fettet løsner. Benken skinner.“) → fľaša + rastlinky, „Naturlig · Miljøvennlig · Biologisk nedbrytbar“, isokor-skandinavia.no.
Tvrdenia len z etikety (oleje: appelsin, sitron, mandel, seder sú v zložení). Stav: 🟡 návrh v1 — čaká na Lukovu kontrolu.
Zdroj: `zdroj/cleaner_natur/video.html` + `frames.js` (`OUT=…`, `KONTROLA=1.0,5.5` = len vybrané časy) → `ffmpeg -framerate 30 -i f%04d.jpg -i hudba.wav -c:v libx264 -pix_fmt yuv420p -crf 18 -af loudnorm=I=-16 -c:a aac`.

### Video Cleaner v2 — realistické (2026-11-15)
`cleaner_natur_v2_story.mp4` — 15 s, 1080 × 1920, 30 fps, s hudbou. Luk: „koncept veľmi dobrý, ale realistickejšie“. Fotky vygeneroval Luk v Gemini podľa `zdroj/cleaner_natur/PROMPTY_GEMINI.md` (`zdroj/cleaner_natur/in/1–6`), agent ich rozpohyboval a vložil **skutočnú fľašu** (`kjokkenpakken_jul/flaska_fett.png`).
Scény: sad s pomarančmi, ranný opar („Det begynner i naturen“) → suroviny na kameni, záblesky na kvapkách oleja („Ekte planteoljer · Appelsin, sitron, mandel og seder“) → zlatá kvapka sa odtrhne od cédra a padá („Dråpe for dråpe“) → fľaša zostúpi na travertínový podstavec, prebehne svetlo („Samlet i én flaske“) → kuchyňa: fľaša prilieta, **2× strikne z hubice** šikmo na mastnotu, kvapôčky na linke, stieranie odkryje čistú linku (obrázok 6), lesk („Fettet løsner. Benken skinner.“) → záver na podstavci: „Fett- og flekkfjerner · Naturlig · Miljøvennlig · Biologisk nedbrytbar“ + isokor-skandinavia.no.
Stav: 🟡 návrh v2 — čaká na Lukovu kontrolu.
Zdroj: `node texty.js` (texty → PNG) → `python3 video2.py PRIECINOK [časy]` (snímky; s časmi len kontrolné) → `python3 hudba.py hudba.wav 15 5.95 10.35,10.85` → `ffmpeg -framerate 30 -i f%04d.jpg -i hudba.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -preset slow -af loudnorm=I=-16 -c:a aac`. Potrebuje `pip install opencv-python-headless`. Render celého videa ~3 min.

### Video Cleaner v3 — jednoduchšie, BEZ ZVUKU (2026-11-15) ✅ aktuálna verzia
`cleaner_natur_v3_story.mp4` — 12 s, 1080 × 1920, 30 fps, **bez zvukovej stopy** (Luk: hudbu si pridá sám ručne). Luk: kuchyňa so striekaním zbytočná → preč; fľaša väčšia, bez podstavca, medzi surovinami.
Scény: sad („Det begynner i naturen“) → suroviny („Ekte planteoljer · Appelsin, sitron, mandel og seder“) → kvapka padá („Dråpe for dråpe“) → veľká fľaša jemne dosadne na ľan pred pomaranč, list, céder a mandle, svetlo zľava, prebehne odlesk („Samlet i én flaske“) → „Fett- og flekkfjerner · Naturlig · Miljøvennlig · Biologisk nedbrytbar“ + isokor-skandinavia.no.
Obrázok bez podstavca: Luk v Gemini (`in/4b_bez_podstavca.jpg`, prompt 4b). Zdroj: `zdroj/cleaner_natur/video3.py` → `ffmpeg -framerate 30 -i f%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 20 -preset slow -an`.
- 2026-11-15 (neskôr): **fľaša vymenená za Lukovu novú fotku s etiketou CLEANER** (nové logo Isokor) — `zdroj/cleaner_natur/in/flasa_cleaner_nova_foto.jpg` → `python3 vystrihni_flasu.py` (rembg isnet + očistenie odrezkov kartónu, spúšť bez hnedého nádychu) → `flasa_cleaner_nova.png`; v scéne +8 % jas (fotka bola v šere). Záver: „Isokor · **Cleaner** · *Fett- og flekkfjerner*“ (na fľaši je CLEANER, v e-shope „Isokor Fett- og flekkfjerner“, v popise „Isokor Cleaner“).
- 2026-11-15: **verzia s Lukovou hudbou** `cleaner_natur_v3_story_hudba.mp4` — skladba „Sunlight on the Floor“ (Luk dodal, `zdroj/cleaner_natur/in/hudba_Sunlight_on_the_Floor.mp3`, 60,7 s, 120 BPM). `python3 hudba_strih.py hudba.wav`: začiatok skladby (1,70–8,01 s) → strih na úder taktu → záver skladby (52,01–57,70 s); posledný akord udrie vo videu v 8,31 s (fľaša dosadla, „Samlet i én flaske“), doznie pod záverečným textom. Mux: `-c:v copy -af loudnorm=I=-14:TP=-1.5 -c:a aac`. Bez zvuku ostáva `cleaner_natur_v3_story.mp4`.
- 2026-11-15: **predĺžené na 18 s** (Luk: zábery príliš rýchle, treba čas na čítanie). Sad 4,2 s · suroviny 3,8 s · kvapka 3,6 s (pád v jemnom spomalení) · fľaša + záver 7,6 s (záverečný text 3,4 s). `video3.py`: SCENES majú nový aj pôvodný čas, pohyb sa spomalí úmerne. Hudba: `hudba_strih.py` (predvolené 18 s) — strih na takt v 10,31 s pri prechode na fľašu, posledný akord v 14,31 s so záverečným textom. Oba súbory (`cleaner_natur_v3_story.mp4` bez zvuku, `…_hudba.mp4`) prepísané na 18 s.
- 2026-11-15 (neskôr): **späť na fľašu s nórskou etiketou FETT- OG FLEKKFJERNER** (Luk) a záverečný nadpis „Fett- og flekkfjerner“ → `08_ROZHODNUTIA/2026-11-15_Cleaner_etiketa_vo_videu.md`. Fotka s „CLEANER“ len záloha.

### Video Cleaner v3 — na šírku pre web (2026-11-15)
1920 × 1080, 18 s, rovnaké zábery a časovanie ako 9:16. Rozloženie: **vľavo krémový panel 800 px s textami** (čitateľné, nič neprekrývajú), **vpravo zábery** (fotky sú na výšku → výrez s väčším zoomom, fľaša na šírku menšia, aby bola celá).

## Sofarens — fľaša s novou nórskou etiketou (2026-11-17)
Z Lukovej skutočnej fotky fľaše Sofa Cleaner (stará skúšobná etiketa „Middel for rengjøring og rens av polstrede møbler“) → nalepená nová etiketa `etikety/Isokor_Sofarens_500ml_etikett_NO.png` (schéma `07_SCHEMY/ETIKETA_NA_FLASU.md`).

| Súbor | Na čo |
|---|---|
| `antidugg_hylle_a5.pdf` | 148 × 210 mm, vektor — na tlač |
| `antidugg_hylle_a5.png` | 1748 × 2483 (300 dpi) |

Zdroj: `zdroj/antidugg_hylle/hylle.html` → `node render.js`. Prompt do Gemini (alternatíva): `zdroj/antidugg_hylle/GEMINI_PROMPT.md`.
| `econeutral_story.mp4` | 1080×1920, Reels/TikTok/Stories |
| `econeutral_wide_web.mp4` | 1920×1080, web, 2,6 MB |
| `econeutral_wide.mp4` | 1920×1080, plná kvalita (YouTube, Facebook) |
Zdroj: `node texty.js` + `WIDE=1 node texty.js` → `python3 video_eco.py PRIECINOK` (`WIDE=1` na šírku) → ffmpeg ako pri Cleaneri.
Stav: 🟡 návrh — čaká na Lukovu kontrolu.
- 2026-11-15 (neskôr): **nová nórska etiketa** na 500 ml (`kjokkenpakken_jul/nalep.py` + `etikety/Isokor_EcoNeutral_500ml_etikett_NO.png` → `zdroj/econeutral_natur/flasa_500ml_nova_etiketa.png`, rovnaká fľaša ako Fett- og flekkfjerner = séria). **100 ml vyradená** — nová etiketa pre EcoNeutral 100 ml zatiaľ neexistuje (Luk chce video použiteľné do budúcna). **Hudba „Salt Air and Cedar“** (Luk, `in/hudba_Salt_Air_and_Cedar.mp3`, 157 s, mriežka úderov 0,05 + 0,4k s): začiatok 0–10,85 s → stíšenie 0,5 s → strih na úder pri prechode na fľašu → záverečná fráza 146,05–153,2 s; posledný akord vo videu 15,25 s. `python3 ../cleaner_natur/hudba_strih.py out.wav 0 10.85 146.05 153.2 18 ../econeutral_natur/in/hudba_Salt_Air_and_Cedar.mp3 0.5`. Súbory s hudbou: `econeutral_story_hudba.mp4`, `econeutral_wide_hudba.mp4`; bez zvuku: `econeutral_story.mp4`, `econeutral_wide.mp4`, `econeutral_wide_web.mp4` (web).
- 2026-11-15 (neskôr): **100 ml späť, s novou etiketou** (Luk: „etikety budú rovnaké, len rozdiel vo veľkosti“). `etiketa_100ml.py` → kópia NO etikety 500 ml s „100ml“ (písmo Khand Bold, farba z originálu) — **len pre video, nie tlačová** (na tlač treba rozmer 100 ml etikety). `nalep_valec.py` = všeobecná verzia `nalep.py` (geometria fľaše ako parametre, svetlo po stĺpcoch zo starej etikety) → `flasa_100ml_nova_etiketa.png`. Oba videá aj web verzia prerenderované.
| `cleaner_natur_v3_wide_web.mp4` | **web** (úvodná stránka / produkt), bez zvuku, 3,4 MB |
| `cleaner_natur_v3_wide.mp4` | bez zvuku, plná kvalita (25 MB) |
| `cleaner_natur_v3_wide_hudba.mp4` | s hudbou „Sunlight on the Floor“ (YouTube, Facebook) |
Zdroj: `WIDE=1 node texty.js` (texty z `texty_wide.html`) → `WIDE=1 python3 video3.py PRIECINOK` → web: `ffmpeg … -vf hqdn3d=2:2:3:3 -crf 26 -an` (jemné odšumenie zrna → 7× menší súbor).

## Video EcoNeutral — „Frisk luft – også inne“ (2026-11-15)
Rovnaký postup a štýl ako Cleaner v3 (séria), chladnejšia severská paleta. 18 s, **bez zvuku** (hudbu pridá Luk, prípadne `hudba_strih.py`).
Zábery (Gemini, `zdroj/econeutral_natur/in/1–4`, prompty v `PROMPTY_GEMINI.md`): fjord v hmle — hmla sa valí po vode („Isokor EcoNeutral · Frisk luft – også inne“) → hytte, šteňa na vlnenej deke **dýcha** („Dermatologisk testet · Trygg for både mennesker og dyr“) → turistické topánky a ponožky, prach v svetle („Nøytraliserer lukt · Sko, tepper, madrasser og bilinteriør“) → stôl z brezy: **skutočné fľaše 500 ml + 100 ml** (Lukove fotky s NO etiketou, `vystrihni_flase.py`, vyváženie bielej) dosadnú, prejde svetlo („Etterlater en frisk duft“) → „Isokor · EcoNeutral · Lukt- og flekkfjerner · Naturlig · Miljøvennlig · Biologisk nedbrytbar“ + isokor-skandinavia.no. Všetky tvrdenia z etikety.
| `sofarens_produkt.jpg` | 2048 × 2048, svetlé pozadie — produktová fotka, záverečný záber videa |
| `sofarens_flaska_bez_pozadia.png` | fľaša bez pozadia — do grafík a videa |

Zdroj: `zdroj/sofarens/` → `python3 cut.py` (rembg), `python3 nalep.py ../../../etikety/Isokor_Sofarens_500ml_etikett_NO.png flaska_sofarens.png`, `python3 packshot.py`.
Lukova druhá fotka (`foto_sofa_cleaner_AI_gemini.jpg`, fľaša v obývačke) je z Gemini — etiketa má vymyslené texty („Profesjonell dyprens“, „UEIN“) → **nepoužívať**.
## Antidugg — hyllekort do obchodu A5 (2026-11-18)
Kartička vedľa produktu na polici: na čo to je a ako sa to používa. „ANTIDUGG · Slutt på dugg – klar sikt!“, okuliare pred/po (UTEN / MED ANTIDUGG), 6 ikon „Brukes på“, 4 kroky „Slik gjør du“ (z nórskej etikety), „Test det: pust på glasset!“, QR na `products/isokor-antidugg` (overené v Shopify, aktívny). Bez ceny (cenovku má obchod). Farby z etikety: bordová #8a0b3f, šalviová #dfe7d3; písmo Khand + Assistant.
### Video Sofarens (2026-11-18)
**Dve verzie (Luk 18. 11.):** `sofarens_video_jul_story_1080x1920.mp4` (vianočná: „Ren sofa – klar for julebesøket“) a `sofarens_video_helar_story_1080x1920.mp4` (celoročná: „Ren sofa – som ny igjen“). Extrakty v oboch: „Laget av plantebaserte ekstrakter og oljer“ (bez „kaldpressede“). Render: `VARIANT=jul|neutral python3 video.py <snímky>`.
Pôvodný popis (verzia v1): — 20 s, 30 fps. Reels, TikTok, Stories, Shorts.
**18. 11. úpravy (Luk):** „Sirup“ → **„Saft“**; hudba **„Sun on the Floorboards“** od Luka (`zdroj/sofarens/video/hudba_Sun_on_the_Floorboards.mp3`) od 46,05 s — drop skladby padne na prvý rýchly strih (2,8 s), loudnorm −14 LUFS, fade out 1,7 s; nástrek = Lukov nový obrázok s fľašou Sofarens; na stolíku fľaša z Lukovho obrázka s novou etiketou (`zdroj/sofarens/flaska_sofarens_nova.png`, `cut_nova.py`). ffmpeg: `-ss 46.05 -t 20 -i hudba…mp3 … -af "afade=t=in:st=0:d=0.15,afade=t=out:st=18.3:d=1.7,loudnorm=I=-14:TP=-1.5"`.
Scény: víno sa rozleje „Rødvin på sofaen?“ (0–2,8 s) → rýchle strihy čučoriedky / polievka / krv / sirup, jedno slovo na záber (2,8–5,8) → olej a extrakty „Laget av kaldpressede oljer og planteekstrakter“ (5,8–9,5) → nástrek „Spray. Vent litt. Tørk av.“ (9,5–12,2) → čistá sofa „Ren sofa – klar for julebesøket“ (12,2–14,8) → **fľaša s novou etiketou** na stolíku, „ISOKOR SOFARENS · Fjerner flekker og lukt · Sofa · tepper · bilseter · V-Label-sertifisert“, cenovka 149,-, isokor-skandinavia.no. Celý čas malé „Illustrasjonsbilder“ (scény sú z Gemini).
Zdroj: `zdroj/sofarens/video/video.py` (obrázky `obr/`, Lukove z Gemini zmenšené na 1300 px) → `python3 video.py <snímky>` (`<snímky> 1.5,19.5` = kontrolné snímky) → ffmpeg ako vyššie + hudba.

## Ukens produkt — šablóna na každý týždeň (2026-12-01)
Jeden produkt −20 % ne–pi. Zelená séria webu (#1f4d36, šalvia #eef3ec, červený odznak „−20 % hele uken"), DM Serif Display + Assistant; Lukova snímka z videa v rámčeku + fľaša s nórskou etiketou + cena „119,20 kr før 149 kr".
Zdroj `zdroj/ukens_produkt/`: `uker/<nedela>_<produkt>.json` → `node render.js uker/… <výstup>` (portrait, square, story, karusel 1–6) · `python3 reel.py …` (Reel 9:16 z videa + titulky + karta s cenou; `--povodny-zvuk` = melódia z videa — Luk ju chce, inak hudba `hytteservice/hudba.py`). Výstupy v `02_PRACA/ukens_produkt/<týždeň>/grafika/`.

## Balíčky — celoročné obrázky (2026-12-31)
„To flasker. Ett blankt bad.“ / „To flasker. Ett rent kjøkken.“ Písmo Khand + Assistant, šesťuholníky z etikiet, bez Vianoc. Fľaše = Lukova fotka s nalepenými nórskymi etiketami.

| Súbor | Na čo |
|---|---|
| `badepakken_hele_aret_nett.jpg`, `kjokkenpakken_hele_aret_nett.jpg` | hlavná fotka produktu, 2160 × 2160, 349 kr inkl. frakt |
| `badepakken_hele_aret_butikk_a4.pdf`, `kjokkenpakken_hele_aret_butikk_a4.pdf` (+ `.png`) | A4 do obchodu, 249 kr |
| `pakker_hele_aret_butikk_2xA5_paa_A4.pdf` | A4 na šírku = 2 × A5 vedľa seba, do A5 stojana v obchode; rozrezať v strede (`a5_2ks.py` po `render.js`) |

Zdroj: `zdroj/pakker_hele_aret/` → `node render.js` (PNG a PDF; webové JPG treba previesť z PNG). Fľaše `f_*.png` sú hotové; `flase.py` ich robí z výstupu `kjokkenpakken_jul/nalep.py`.
