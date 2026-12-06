# Projekt: Skredderstuen – opravy šijacích strojov

*Otvára sa príkazom `/projekt skredderstuen`. Agent v tomto okne číta len tento súbor + spoločné pravidlá; do `09_ODOVZDANIE/AKTUALNE.md` zapisuje len jeden riadok stavu.*

## O projekte
- **Čo:** Firma manželky (Systua på Vegårshei, web skredderstuen.no na Wixe): videá, texty, dielňa (stojan na nite, stôl). ⚠️ ≠ Isokor, nikdy cez Isokor účty ani Metricool.
- **Súbory:** `02_PRACA/sijacie_stroje/`
- **Schémy:** `07_SCHEMY/UPRAVA_VIDEA.md`

## Stav
**Naposledy:** 2026-12-06 — projekt založený rozdelením spoločného AKTUALNE.md (obsah nižšie prenesený bez zmeny).

## Nedokončené — pokračovať tu
0ž. 🧵 **Skredderstuen – stojan na nite a čelá stola** (okno Zvuk/video): **Luk:** a) zmerať otvor dutinky cievky → vybrať kolík 6/7/8 mm, skúšobná tlač jedného kolíka; b) puzzle zámok OK, alebo pridať cvakací zúbok? → potom agent exportuje `*_puzzle` súbory na tlač (zatiaľ len vizuál); c) zmerať výšku čela (spodok lubu → spodok spodného hranola) a šírku hore/dole; d) „jeden rad držiakov“ = stĺpec dlaždíc (tak nakreslené) alebo stĺpec jednotlivých kolíkov? **Agent potom:** prekresliť čelá podľa rozmerov, zoznam materiálu.
0š. 🧵 **Šijacie stroje / Skredderstuen** (okno Šijacie stroje) → `02_PRACA/sijacie_stroje/README.md`: Reel hotový a schválený → **manželka ho zverejní ručne** (video + popis zo `04_texty/`). Otvorené: a) ✅ fotky `janome_01–04` = Janome MC3500 (Luk potvrdil); b) logo/farby a názvy FB/IG profilov; c) ďalšie videá, keď Luk pošle fotky/videá z opráv (napr. jeden stroj pred/po, štvorec 1:1 do feedu); d) ak Luk pošle text piesne „En dråpe olje“ → verzia so spevom, „en dråpe olje“ na záber „Smører“.

## Pozor (čo by ďalšieho vypálilo)
- ⚠️ **Skredderstuen je na Wixe:** manželkin agent má Wix konektor (obsah áno), ale **tému a rozloženie cez konektor nezmení** — robí sa v editore Wixu (krok po kroku alebo AI v editore). Nič ďalšie sa nastaviť nedá → `02_PRACA/sijacie_stroje/README.md`.
- **Skredderstuen ≠ Isokor (KÓD #25):** iná firma (manželkina), nikdy nezverejňovať cez Isokor účty ani Metricool. Hudbu do videí nepočujem — úsek vyberám meraním (BPM, hlasitosť, štruktúra); prepis spevu nejde (modely Whisper/Vosk z cloudu blokované). Fotky z mobilu majú EXIF otočenie — `video_reel.py` ho rieši.

## Hotové (história, najnovšie hore)
- **4. 12. — Skredderstuen: stojan na nite + čelá strihacieho stola** (okno Zvuk/video): 3D dlaždica 5×3 kolíky (20°, kolík 6/7/8 mm) → `02_PRACA/sijacie_stroje/stojan_nite/model/` (STL/OBJ/3MF, generátor `stojan.py`); vizuál puzzle zámkov (`navrh_spoj_v1.png`, doska 204×195, so zámkami 219,5×210,5); návrh oboch čiel stola → `02_PRACA/sijacie_stroje/stol_cela/navrh_cela_v1.png` + `mockup.jpg`.
- **19. 11. — Nový projekt: opravy šijacích strojov (Skredderstuen)** (okno Šijacie stroje, PR #55): firma manželky **Systua på Vegårshei**, prevádzka **Skredderstuen**, web `skredderstuen.no`, všetko po nórsky, FB + IG + web — **zverejňuje manželka ručne** (Metricool nie, nikdy cez Isokor účty). Priečinok `02_PRACA/sijacie_stroje/` (originály len na čítanie, výber, hotové, texty, `ZOZNAM.md`). 17 fotiek (Singer 676G, Janome MC3500). **Reel „Service på symaskin“** 9:16, 47 s, strihy na dobu, s vlastným inštrumentálom „The Measured Step“ → `03_hotove/2026-11-19_service_symaskin_9x16.mp4` + nórsky popis s hashtagmi `04_texty/2026-11-19_service_symaskin.md`. **Luk: „je to super“.** Nástroj `video_reel.py` (fotky → Reel s textom a hudbou). Vlastné piesne: „En dråpe olje“ (so spevom) a „The Measured Step“ (inštrumentál) — smú sa použiť.

ĎALŠÍ KROK: **Skredderstuen: Luk zmeria dutinku cievky a výšku čela stola → agent dokončí model so zámkami a čelá** · **Šijacie stroje: manželka zverejní Reel; ďalšie video, keď Luk pošle nové fotky/videá.**
