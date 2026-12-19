# Oslovovanie firiem e-mailom (B2B) — postup

*Založené 2026-12-19 (projekt **b2b**). Nástroj: `python3 _nastroje/oslovovanie.py` · pomocník: agent **`hladac-klientov`**.*

## Ako je to postavené
```
02_PRACA/oslovovanie/
  nastavenie.json        zahrievanie schránky, kedy pripomienka, kedy „bez odpovede“
  ODOSLANE.csv           archív: komu sme už písali a ako to skončilo → NIKDY dvakrát
  davky/RRRR-MM-DD.md    denná dávka na schválenie (vygeneruje nástroj)
  odvetvia/<odvetvie>/   každé odvetvie zvlášť, nič sa nemieša
     odvetvie.json       kódy odvetvia (NACE z Brreg), kľúčové slová, zapnuté/vypnuté
     kontakty.csv        zoznam firiem + stav
     SABLONA.md          E1 (prvý e-mail) + E2 (pripomienka) v nórčine
```
Odvetvia teraz: **sklenarstva · treningove_centra · upratovacie_firmy · airbnb_prenajom** (zapnuté) · spravcovia_nehnutelnosti (vypnuté).
Nové odvetvie = nový priečinok s `odvetvie.json` + `SABLONA.md` (skopíruj susedný, zmeň kódy a text).

## Cesta jednej firmy
`doplnit` (firma sedí, chýba e-mail) → `novy` → **E1** → po 4 prac. dňoch bez odpovede **E2** → po ďalších 7 prac. dňoch bez odpovede **archív „bez_odpovede“** (zmizne zo zoznamu, ostane v `ODOSLANE.csv`, už ju neoslovíme).
Odpoveď kedykoľvek: `zaujem` (ostáva, ide do LUDIA.md / klienti) · `nezaujem` / `odhlaseny` / `bounce` → archív hneď.
Max **2 e-maily na firmu**. Žiadne tretie „naháňanie“.

## Denný rytmus (po–pi, ráno)
1. `python3 _nastroje/oslovovanie.py upratat` — vyhodí tých, čo sa neozvali.
2. Hlavné okno prejde `label:salg` → odpovede zapíše `odpoved <orgnr> …`.
3. `python3 _nastroje/oslovovanie.py davka` → `davky/<dnes>.md` (najprv pripomienky, potom noví striedavo z odvetví).
4. **Luk prečíta dávku a povie „áno“** (môže vyškrtnúť firmy).
5. Hlavné okno odošle cez Gmail (ide ako salg@), každý e-mail zvlášť, potom `odoslane <orgnr…>`.
6. Keď dochádzajú `novy`: hľadač klientov doplní e-maily (`doplnit`) alebo nazbiera ďalšie (`zber`).

## Prečo práve takto (prieskum 19. 12.)
- **Malé osobné dávky > hromadná rozosielka.** Z novej domény ide hromadný mail do spamu. Zahrievanie: 10 → 15 → 15 → 20 → 25 → 30 denne po týždňoch (`nastavenie.json`). Zvyšovať len keď bounce < 3 % a nikto sa nesťažoval; inak týždeň stáť.
- **Krátky obyčajný text** (do ~120 slov), bez príloh a obrázkov, najviac 1 odkaz v podpise, jedna jasná otázka na konci. Meria sa **odpoveď**, nie otvorenie (sledovanie otvorení je nespoľahlivé a zhoršuje doručovanie).
- **Jedna pripomienka robí veľa** — veľká časť odpovedí príde až na ňu; viac ako 2 e-maily na B2B v Nórsku pôsobí dotieravo.
- Bežná miera odpovedí 3–5 %, dobre cielené 10 %+. Pri 15 e-mailoch denne ≈ 1–3 odpovede týždenne na začiatku — to je realita, nie zlyhanie.
- **Zatiaľ žiadny platený nástroj** (Instantly, Lemlist…): pri 10–30 e-mailoch denne stačí Gmail + tento nástroj. Prehodnotiť pri > 50/deň — vtedy aj samostatná doména na oslovovanie, aby sa nepoškodila hlavná.
- Zdroj kontaktov: **Brreg (data.brreg.no)** — verejný register, odvetvie podľa kódu NACE, e-mail má ~15–20 % firiem. Zvyšok `doplnit` (web firmy, Google). gulesider.no vracia 403, 1881 e-maily nedáva.

## Pravidlá (právo + slušnosť)
- **Len firmy (AS, ASA, ANS, DA, NUF, SA).** ENK (živnostník = fyzická osoba) a súkromné adresy (gmail, hotmail, online.no…) nástroj vynecháva: nórsky markedsføringsloven § 15 vyžaduje pre e-mailový marketing **fyzickým osobám** vopred súhlas.
- Prednostne **všeobecné adresy** (post@, firmapost@, info@). Osobná pracovná adresa (meno@firma.no) je v dávke označená ⚠ — pri nej musí byť ponuka priamo k práci toho človeka. *⚠ Presný výklad Forbrukertilsynet k osobným pracovným adresám som z cloudu neoveril (web blokovaný) — overiť skôr, než zvýšime objem.*
- Každý e-mail: kto píše (firma, meno, telefón) + veta o odhlásení („svar «nei takk»“). Odhlásenie = archív hneď, navždy.
- GDPR: oprávnený záujem (B2B ponuka relevantná k ich práci). V archíve ostáva len firma, doména a dátumy — celú adresu po uzavretí nedržíme.
- **Nič neodchádza bez Lukovho „áno“** na konkrétnu dávku. Ceny v e-mailoch len schválené Lukom.

## Čo treba ešte spraviť pred prvou dávkou
1. Luk schváli/opraví šablóny (`odvetvia/*/SABLONA.md`) — teraz sú NÁVRH.
2. Overiť doménu isokor-skandinavia.no (v marketingu visí „TXT/SPF koreňa domény na One.com“ — SPF zrejme chýba!): SPF, DKIM, DMARC pre odosielanie cez send.one.com (bez nich ide pošta do spamu). Test: e-mail zo salg@ na cudziu adresu → „Zobraziť originál“ → SPF/DKIM/DMARC = PASS.
3. Prvá dávka: ut 22. 12. alebo radšej po sviatkoch (Nóri sú 23. 12.–1. 1. preč → **odporúčam štart po 4. 1. 2027**).
