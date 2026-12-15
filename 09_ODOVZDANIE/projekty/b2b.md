# Projekt: Obchod B2B a kontakty

*Otvára sa príkazom `/projekt b2b`. Agent v tomto okne číta len tento súbor + spoločné pravidlá; do `09_ODOVZDANIE/AKTUALNE.md` zapisuje len jeden riadok stavu.*

## O projekte
- **Čo:** Oslovovanie firiem a partnerov: sklenárske firmy, Sunkost, Profilco, Halvor (GreenGuard), Smajli; follow-upy.
- **Súbory:** `02_PRACA/emaily/` (B2B e-maily), `02_PRACA/LUDIA.md`, `02_PRACA/b2b_sameie/`
- **Schémy:** `07_SCHEMY/ODOSLAT_AKO_DOMENA.md`

## Stav
**Naposledy:** 2026-12-15 (noc) — dohodnutý projekt dňa: pomocní agenti na klientov (bod 0). Predtým 2026-12-06 — upratané: hotové veci zhrnuté, neaktuálne zmazané (pôvodný text v `09_ODOVZDANIE/archiv/AKTUALNE_2026-12-06_pred_projektami.md`).
Dnes je 6. 12. — termíny na follow-up (4. 12.) prešli.

## Nedokončené — pokračovať tu
0. 🤖 **PROJEKT DŇA 16. 12. — pomocní agenti na získavanie klientov** (Luk 15. 12. v noci: „postavíme, otestujeme, potom roztiahneme aj do Monikinho agenta na ponuku strihov pre krajčírstva“).
   - **A) Hľadač klientov + oslovenie** (začíname týmto — najbližšie k zákazkam): nájde firmy na webe, zistí čo robia, pripraví osobné oslovenie, zapíše do zoznamu kontaktov. Odošle sa až po „áno“.
   - **B) Marketing na sociálnych sieťach**: cez Metricool (FB, IG, TikTok, Google profil) — analytika, najlepší čas, návrhy príspevkov ako koncept; zverejniť až po „áno“.
   - **Stav 15. 12. popoludní:** ✅ schránka **salg@isokor-skandinavia.no** založená (One.com, spamový filter tam vypnutý) · ✅ preposielanie do isokor.agent overené (test z litenhusservice dorazil; padol do spamu → Luk „nie je spam“) · ✅ registre povolené v cloude (data.brreg.no — API vracia e-mail/telefón/web, filter podľa odboru a obce; 1881, proff, gulesider) · ✅ Metricool pripojený (FB, IG, TikTok, Threads, GBP, YouTube).
     ✅ **Odosielanie hotové (15. 12. 14:38):** filter `to:salg@` → nikdy spam + štítok **Salg**; „Odoslať ako“ salg@ (send.one.com 587 TLS) = **predvolená**; test odišiel ako `Isokor-Skandinavia AS <salg@isokor-skandinavia.no>`. Agent posiela cez Gmail konektor po „áno“. Návod → `07_SCHEMY/ODOSLAT_AKO_DOMENA.md`.
     Pasca: test poslaný z isokor.agent na salg@ sa nevráti do Doručenej (Gmail skryje vlastnú správu) — testovať z inej adresy.
   - **C) Odosielanie z domény** = prístup, nie agent: Luk založí na One.com schránku (návrh `salg@isokor-skandinavia.no`, vystupuje „Iso, asistent Isokor“) → v Gmaile isokor.agent „Odoslať ako“ → posiela Gmail konektor. Každý e-mail po „áno“; max 10–20 osobných správ denne (nová doména = riziko spamu).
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
- E-maily posiela Luk ručne, agent pripraví text (nikdy v Lukovom mene bez kontroly).
- Weby firiem sú z cloudu často blokované → kontakty dodá Luk.

## Hotové (súhrn)
- **Aker Solutions (M. Yoga, 20. 11.):** dopyt cez kontaktný formulár e-shopu — chceli úpravu kvality vody (nie čistenie vodného kameňa). Luk odpísal a preposlal známemu s filtračnými systémami na vodu; odpoveď od nich neprišla. Uzavreté (Luk 10. 12.).
- **Ekra & Voie (sklenári):** nová adresa post@ekraglass.no (stará post@ekra-voie.no nefunguje) — Luk vie.
- **Okt–nov 2026:** oslovení Smajli, Profilco (Fermin), Halvor (GreenGuard), Sunkost; šablóna pre sklenárske firmy; zoznam 15 sklenárskych firiem.

ĎALŠÍ KROK: navrhnúť follow-up Ferminovi a Halvorovi (termín 4. 12. prešiel).
