# Projekt: Skredderstuen – opravy šijacích strojov

*Otvára sa príkazom `/projekt skredderstuen`. Agent v tomto okne číta len tento súbor + spoločné pravidlá; do `09_ODOVZDANIE/AKTUALNE.md` zapisuje len jeden riadok stavu.*

## O projekte
- **Čo:** Firma manželky (Systua på Vegårshei, web skredderstuen.no na Wixe): videá, texty, dielňa (stojan na nite, stôl). ⚠️ ≠ Isokor, nikdy cez Isokor účty. Metricool **len vo vlastnej značke Skredderstuen** (od 18. 12., `08_ROZHODNUTIA/2026-12-18_metricool_starter.md`).
- **Súbory:** `02_PRACA/sijacie_stroje/`
- **Schémy:** `07_SCHEMY/UPRAVA_VIDEA.md`

## Stav
**Naposledy:** 2026-12-21, okno „Mazivá na servis šijačiek“ — mazivá vybrané (tuk Super Lube 21030 z TOOLS, olej Sipmed 15 z amatec.no), Luk ich kúpi sám. Dopyt zákazníka (overlock) riešil Luk sám, v pamäti sa nevedie. ĎALŠÍ KROK: stojan na nite a čelá stola (bod 0ž).

## Nedokončené — pokračovať tu
0r. 🧵 **Etsy — strihy na mieru z fotky** (25. 12.): návrh v `02_PRACA/sijacie_stroje/ETSY_STRIHY_NA_MIERU.md`. **Stav:** fotku ukážkového odevu Monika má. Zadanie pre jej agenta: `PRE_MONIKIN_AGENTA_etsy.md` (Luk ho vloží), čakáme na výsledok kontroly obchodu, fotky a hodiny na strih. Strih robí Monika, agent len výpočty; odev pre zákazníčku sa nešije. Potom stav obchodu a cena. Zverejniť až po „áno“.
0q. 🧠 **Monikin agent — pamäť a práca s informáciami** (15. 12.): Luk vloží blok z `02_PRACA/sijacie_stroje/PRE_MONIKIN_AGENTA_pamat_a_praca.md` → agent urobí inventúru a návrh novej štruktúry (rozcestník + projekty, hľadanie, príkazy), presun až po „áno“.
0p. ✉️ **Pošta strihov — 4 kanály v strihy.agent** (z okna B2B 15. 12.): Luk vloží Monikinmu agentovi časť B z `02_PRACA/sijacie_stroje/PRE_MONIKIN_AGENTA_posta_strihy.md` → štítky + filtre, „Odoslať ako“ pre 4 adresy, test odpovedí (konektor nemá pole „Od“), triedič pošty. Odporúčané: DKIM + DMARC pre skredderstuen.no na Wixe.
0ž. 🧵 **Skredderstuen – stojan na nite a čelá stola** (okno Zvuk/video): **Luk:** a) zmerať otvor dutinky cievky → vybrať kolík 6/7/8 mm, skúšobná tlač jedného kolíka; b) puzzle zámok OK, alebo pridať cvakací zúbok? → potom agent exportuje `*_puzzle` súbory na tlač (zatiaľ len vizuál); c) zmerať výšku čela (spodok lubu → spodok spodného hranola) a šírku hore/dole; d) „jeden rad držiakov“ = stĺpec dlaždíc (tak nakreslené) alebo stĺpec jednotlivých kolíkov? **Agent potom:** prekresliť čelá podľa rozmerov, zoznam materiálu.
0š. 🧵 **Šijacie stroje / Skredderstuen** (okno Šijacie stroje) → `02_PRACA/sijacie_stroje/README.md`: Reel hotový a schválený → **manželka ho zverejní ručne** (video + popis zo `04_texty/`). Otvorené: b) logo/farby a názvy FB/IG profilov; c) ďalšie videá, keď Luk pošle fotky/videá z opráv (napr. jeden stroj pred/po, štvorec 1:1 do feedu); d) ak Luk pošle text piesne „En dråpe olje“ → verzia so spevom, „en dråpe olje“ na záber „Smører“.

## Pozor (čo by ďalšieho vypálilo)
- **Ihly do Monikinej priemyselnej Pfaff (jednoihlovka) (23. 12., z Lukovho zápisníka a balíčka):** Groz-Beckert **134 / DP×5 / 135×5**, hrot **R** (normálny guľatý, nie guľôčkový), dĺžka 38,9 mm. Hrúbky **Nm 80/12** (čl. č. 717482, balíček 10 ks) a **100/16**. Na Amazone ich predáva CKPSMS (krabička 100 ks, Amazon posiela): ~200 kr + ~145 kr doprava a clo.
- **Mazivá na servis šijačiek (20. 12.):** olej = číry riedky olej na šijacie stroje (biely minerálny, ISO VG 10–22, bez kyselín; nie WD-40 ani „3 v 1“) len do mazacích otvorov a na hriadele. Tuk = len ozubené kolesá: **Super Lube 21030** (syntetický s PTFE, NLGI 2, bezpečný pre plasty; TOOLS Arendal/Kristiansand, Polyalkemi, Sikkerhetsekspert ~190–225 kr). **92003** je silikónový tuk na plasty a gumu — na kovové kolesá slabší. Husqvarna tuk do prevodov krovinoreza len na kovové kolesá. Neznáme lacné „PTFE-fett“ v litri (Ferber Painting) bez technického listu nebrať. **Luk rozhodol:** tuk Super Lube 21030 z TOOLS (len ten); silikónový prípadne z Jula; olej **Sipmed 15** z amatec.no (biely olej ISO VG 15).
- **Preposlaná pošta padá v strihy.agent do Spamu (15. 12.):** preposielanie fungovalo, ale správy končili v Spame. Oprava: v strihy.agent filter `to:(strihnapostavu@gmail.com OR wykrojnamiare@gmail.com OR mittsymonster@gmail.com OR tilpassetsnitt@skredderstuen.no)` → „Nikdy neposielať do spamu“. Pri novej preposielanej adrese ju dopísať do filtra (Nastavenia → Filtre → upraviť). Filtre sa dajú robiť len na webe v počítači, nie v aplikácii. Test vždy z inej, tretej adresy.
- **Pošta monika@skredderstuen.no:** DNS domény je na **Wixe** (nie One.com). 30. 10. pridaný SPF `v=spf1 include:_custspf.one.com ~all` → Gmail doručuje. DKIM chýba (voliteľné, selektory One.com `rsa1`, `ed1`) → `07_SCHEMY/EMAIL_NEDORUCI_NA_GMAIL.md`.
- ⚠️ **Skredderstuen je na Wixe:** manželkin agent má Wix konektor (obsah áno), ale **tému a rozloženie cez konektor nezmení** — robí sa v editore Wixu (krok po kroku alebo AI v editore). Nič ďalšie sa nastaviť nedá → `02_PRACA/sijacie_stroje/README.md`.
- **Skredderstuen ≠ Isokor (KÓD #25):** iná firma (manželkina), nikdy nezverejňovať cez Isokor účty ani značku Isokor v Metricoole (vlastná značka Skredderstuen v Metricoole áno, od 18. 12.). Hudbu do videí nepočujem — úsek vyberám meraním (BPM, hlasitosť, štruktúra); prepis spevu nejde (modely Whisper/Vosk z cloudu blokované). Fotky z mobilu majú EXIF otočenie — `video_reel.py` ho rieši.

## Hotové (súhrn)
- **20. 12.:** vybrané mazivá na servis (Super Lube 21030 z TOOLS, Sipmed 15 z amatec.no) → Pozor.
- **15. 12. (obed):** zistené, že preposlaná pošta padala do Spamu → filter „nikdy do spamu“ pre 4 adresy v strihy.agent hotový, test z litenhusservice prišiel do Doručenej ✅.
- **15. 12.:** Gmail strihnapostavu → strihy.agent preposiela; Monikin agent pripojený na Gmail — všetko funguje (Luk).
- **One.com domény (14. 12.):** primárna doména balíka Entusiast je `skredderogbroderi.no` (nepoužíva sa); `skredderstuen.no` je pripojená. Primárnu sa prepnúť nedá — len kúpou nového balíka a presunom domén (aj `isokor-skandinavia.no` s e-shopom/DNS → riziko). Luk: **nechať tak, neriešiť.** `boligklargjoring.no` a `gravminnetjenester.no` Luk zrušil.
- **19. 11.:** projekt založený, Reel „Service på symaskin“ (47 s, vlastná hudba) + nórsky popis, nástroj `video_reel.py`.
- **4. 12.:** 3D stojan na nite (dlaždica 5×3, STL/OBJ/3MF, `stojan.py`), vizuál puzzle zámkov, návrh čiel strihacieho stola.

ĎALŠÍ KROK: **Skredderstuen: Luk zmeria dutinku cievky a výšku čela stola → agent dokončí model so zámkami a čelá** · **Šijacie stroje: manželka zverejní Reel; ďalšie video, keď Luk pošle nové fotky/videá.**
