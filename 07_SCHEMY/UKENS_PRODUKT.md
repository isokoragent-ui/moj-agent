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
- ⚠️ Tvrdenia: žiadne baktérie / „99,99 %" / „uten kjemikalier" / „ufarlig" — staré texty na webe ich majú, preberať opatrne.
- ⚠️ Balíky (Badepakken, Kjøkkenpakken) do zľavy nedávať — majú vlastnú cenu s dopravou; v e-maile môžu byť ako P.S.
- ⚠️ Ankety v Story Metricool nevie → Luk ručne v appke. TikTok foto len JPEG. Metricool nevie mazať príspevky.

## Čo agent spraví sám / kde čaká na „áno"
- sám: výber snímok, grafiky, video, texty, výsledky.
- čaká: výber produktu, zľava, Metricool, zmena popisu produktu/blogu; e-mail zadáva Luk.
