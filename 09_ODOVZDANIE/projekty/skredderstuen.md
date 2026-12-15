# Projekt: Skredderstuen – opravy šijacích strojov

*Otvára sa príkazom `/projekt skredderstuen`. Agent v tomto okne číta len tento súbor + spoločné pravidlá; do `09_ODOVZDANIE/AKTUALNE.md` zapisuje len jeden riadok stavu.*

## O projekte
- **Čo:** Firma manželky (Systua på Vegårshei, web skredderstuen.no na Wixe): videá, texty, dielňa (stojan na nite, stôl). ⚠️ ≠ Isokor, nikdy cez Isokor účty ani Metricool.
- **Súbory:** `02_PRACA/sijacie_stroje/`
- **Schémy:** `07_SCHEMY/UPRAVA_VIDEA.md`

## Stav
**Naposledy:** 2026-12-15, okno „Domény, Gmail, staré PR“ — one.com primárna doména ostáva (nechať tak); Gmail strihnapostavu → strihy.agent nastavené, ale zatiaľ nepreposiela; Monikin agent sa má pripojiť na Gmail.

## Nedokončené — pokračovať tu
0g. 📧 **Gmail strihnapostavu@gmail.com → strihy.agent@gmail.com** (15. 12.): adresa pridaná a overená, ale pošta sa nepreposiela. **Luk:** v `mail.google.com/mail/u/5/#settings/fwdandpop` skontrolovať, či je zaškrtnuté „Preposlať kópiu…“ (po overení sa prepne späť na „Zakázať“) → Uložiť; test z tretej adresy (nie zo strihy.agent), nie spam, len nová pošta. Potom **Monikin agent** pripojiť na Gmail (konektor v jej účte claude.ai — jeden Gmail; otvorené: ktorý je hlavný, asi strihy.agent). Strihy šiat sa robili v Monikinom agentovi, nie tu.
0ž. 🧵 **Skredderstuen – stojan na nite a čelá stola** (okno Zvuk/video): **Luk:** a) zmerať otvor dutinky cievky → vybrať kolík 6/7/8 mm, skúšobná tlač jedného kolíka; b) puzzle zámok OK, alebo pridať cvakací zúbok? → potom agent exportuje `*_puzzle` súbory na tlač (zatiaľ len vizuál); c) zmerať výšku čela (spodok lubu → spodok spodného hranola) a šírku hore/dole; d) „jeden rad držiakov“ = stĺpec dlaždíc (tak nakreslené) alebo stĺpec jednotlivých kolíkov? **Agent potom:** prekresliť čelá podľa rozmerov, zoznam materiálu.
0š. 🧵 **Šijacie stroje / Skredderstuen** (okno Šijacie stroje) → `02_PRACA/sijacie_stroje/README.md`: Reel hotový a schválený → **manželka ho zverejní ručne** (video + popis zo `04_texty/`). Otvorené: b) logo/farby a názvy FB/IG profilov; c) ďalšie videá, keď Luk pošle fotky/videá z opráv (napr. jeden stroj pred/po, štvorec 1:1 do feedu); d) ak Luk pošle text piesne „En dråpe olje“ → verzia so spevom, „en dråpe olje“ na záber „Smører“.

## Pozor (čo by ďalšieho vypálilo)
- **Pošta monika@skredderstuen.no:** DNS domény je na **Wixe** (nie One.com). 30. 10. pridaný SPF `v=spf1 include:_custspf.one.com ~all` → Gmail doručuje. DKIM chýba (voliteľné, selektory One.com `rsa1`, `ed1`) → `07_SCHEMY/EMAIL_NEDORUCI_NA_GMAIL.md`.
- ⚠️ **Skredderstuen je na Wixe:** manželkin agent má Wix konektor (obsah áno), ale **tému a rozloženie cez konektor nezmení** — robí sa v editore Wixu (krok po kroku alebo AI v editore). Nič ďalšie sa nastaviť nedá → `02_PRACA/sijacie_stroje/README.md`.
- **Skredderstuen ≠ Isokor (KÓD #25):** iná firma (manželkina), nikdy nezverejňovať cez Isokor účty ani Metricool. Hudbu do videí nepočujem — úsek vyberám meraním (BPM, hlasitosť, štruktúra); prepis spevu nejde (modely Whisper/Vosk z cloudu blokované). Fotky z mobilu majú EXIF otočenie — `video_reel.py` ho rieši.

## Hotové (súhrn)
- **15. 12.:** preposielanie Gmailu strihnapostavu → strihy.agent pridané a overené (funkčnosť čaká na kontrolu, bod 0g).
- **One.com domény (14. 12.):** primárna doména balíka Entusiast je `skredderogbroderi.no` (nepoužíva sa); `skredderstuen.no` je pripojená. Primárnu sa prepnúť nedá — len kúpou nového balíka a presunom domén (aj `isokor-skandinavia.no` s e-shopom/DNS → riziko). Luk: **nechať tak, neriešiť.** `boligklargjoring.no` a `gravminnetjenester.no` Luk zrušil.
- **19. 11.:** projekt založený, Reel „Service på symaskin“ (47 s, vlastná hudba) + nórsky popis, nástroj `video_reel.py`.
- **4. 12.:** 3D stojan na nite (dlaždica 5×3, STL/OBJ/3MF, `stojan.py`), vizuál puzzle zámkov, návrh čiel strihacieho stola.

ĎALŠÍ KROK: **Luk zapne preposielanie v Gmaile strihnapostavu (krúžok „Preposlať kópiu“ + Uložiť) a otestuje; potom Monikin agent na Gmail** · Skredderstuen: Luk zmeria dutinku cievky a výšku čela stola.
