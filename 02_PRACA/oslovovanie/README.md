# Oslovovanie firiem e-mailom (B2B) — postup

*Založené 2026-12-19 (projekt **b2b**). Nástroj: `python3 _nastroje/oslovovanie.py` · pomocník: agent **`hladac-klientov`**.*

## Ako je to postavené
```
02_PRACA/oslovovanie/
  nastavenie.json        zahrievanie schránky, kedy pripomienka, kedy „bez odpovede“
  DATABAZA.md            prehľad pre Luka: dialóg / čaká / pripomenuté / odmietli / nedoručené / pripravené (vyrába sa sám)
  ODOSLANE.csv           denník odoslaných: 1 riadok = 1 e-mail (adresa, dátum, E1/E2, Gmail vlákno)
  davky/RRRR-MM-DD.md    denná dávka na schválenie (vygeneruje nástroj)
  odvetvia/<odvetvie>/   každé odvetvie zvlášť, nič sa nemieša
     odvetvie.json       kódy odvetvia (NACE z Brreg), kľúčové slová, zapnuté/vypnuté
     kontakty.csv        zoznam firiem + stav
     SABLONA.md          E1 (prvý e-mail) + E2 (pripomienka) v nórčine
```
Odvetvia teraz (Luk 28. 12.): zapnuté len **treningove_centra** (celé Nórsko, 1.–2. týždeň) → potom sklenarstva, pohrebné služby, kamenárstva (náhrobky). Ostatné vypnuté.
Nové odvetvie = nový priečinok s `odvetvie.json` + `SABLONA.md` (skopíruj susedný, zmeň kódy a text).

## Databáza = jediný zdroj pravdy (Luk 28. 12.)
Komu sme písali, sa zisťuje **z databázy, nie z odoslanej pošty**: `najdi <e-mail|názov>`. Preto sa zapisuje HNEĎ po každom e-maile, nie až na konci dávky.
- Riadok firmy sa **nikdy nemaže** — aj odmietnutá a neozvaná ostáva s adresou, aby sa nedala osloviť znova.
- Dve nezávislé poistky: stav firmy + denník `ODOSLANE.csv`. `davka` aj `odoslane` oslovenú adresu nepustia a povedia prečo.
- `davka` pred výberom overí, či doména prijíma poštu (MX); nefunkčné vráti na `doplnit` (samostatne: `domeny`). Vzniklo 30. 12. po vrátenom e-maile z neexistujúcej domény.
- Keď hľadanie v Gmaile hlási `omittedContent` (SUSPICIOUS_CONTENT), môže to byť skrytá odpoveď firmy → požiadať Luka o snímku zoznamu Salg. Od 29. 12. je jedna známa: Sporty, prípad 1059455 (automatická).
- `kontrola` porovná zoznamy s denníkom (beží aj v `prehlad`). Pri CHYBA neodosielať, kým sa nevyrieši.
- Ak Luk niečo pošle sám, povie to → `odoslane <orgnr>`.

| Čo sa stalo | Príkaz `odpoved <e-mail> …` | Ďalej |
|---|---|---|
| chcú viac | `zaujem "čo chcú" --krok "čo pripraviť"` | návrh odpovede → Luk schváli |
| píšeme si | `dialog "o čom" --krok "…"` | žiadne automatické pripomienky |
| odmietli | `nezaujem` / `odhlaseny` | už nikdy |
| neozvali sa po pripomienke | samo (`upratat`) → `bez_odpovede` | už nikdy; ak sa ozvú neskôr sami → `dialog` |
| nedoručené | `bounce` | `doplnit` inú adresu → smie dostať prvý e-mail |
| automatická odpoveď | `autoodpoved "do kedy"` | stav sa nemení |

## Cesta jednej firmy
`doplnit` (firma sedí, chýba e-mail) → `novy` → **E1** → po 5 prac. dňoch (týždeň, Luk 28. 12.) bez odpovede **E2** → po ďalších 7 prac. dňoch bez odpovede **`bez_odpovede`** (ostáva v databáze, už ju neoslovíme).
Odpoveď kedykoľvek → tabuľka vyššie. Záujem ide aj do LUDIA.md / klienti.
Max **2 e-maily na firmu**. Žiadne tretie „naháňanie“.

## Denný rytmus (po–pi, ráno)
1. `python3 _nastroje/oslovovanie.py upratat` — uzavrie tých, čo sa neozvali ani po pripomienke.
2. Hlavné okno prejde `label:salg OR subject:Svettelukt` + nedoručenky (odpoveď môže prísť aj z gmailu firmy a bez štítka Salg) → odpovede zapíše `odpoved <orgnr> …`.
3. `python3 _nastroje/oslovovanie.py davka` → `davky/<dnes>.md` (najprv pripomienky, potom noví striedavo z odvetví).
4. **Trvalý súhlas (Luk 29. 12.):** fitness centrá, prvý e-mail E1 (text v3) aj jedna pripomienka E2 po týždni, v rámci denného limitu → pripraviť aj odoslať každý pracovný deň **bez schvaľovania dávky**. Čokoľvek iné (zmena textu, iné odvetvie, odpovede ľuďom, ceny) → najprv „áno“.
5. Agent pripraví koncepty a **odošle ich** (`send_message` s draftId), medzi e-mailmi **pauza 1–2 minúty**, nikdy naraz (Luk 28. 12.). Po KAŽDOM e-maile hneď `odoslane <orgnr>:<gmail-vlákno>`, až potom ďalší. Pred pripomienkami najprv vyhodnotiť odpovede (krok 2). E2 ide do rovnakého vlákna (stĺpec `vlakno`).
6. Keď dochádzajú `novy`: hľadač klientov doplní e-maily (`doplnit`) alebo nazbiera ďalšie (`zber`).

## Prečo práve takto (prieskum 19. 12.)
- **Malé osobné dávky > hromadná rozosielka.** Z novej domény ide hromadný mail do spamu. Zahrievanie: 10 → 15 → 15 → 20 → 25 → 30 denne po týždňoch (`nastavenie.json`). Zvyšovať len keď bounce < 3 % a nikto sa nesťažoval; inak týždeň stáť.
- **Krátky obyčajný text** (do ~120 slov), bez príloh a obrázkov, najviac 1 odkaz v podpise, jedna jasná otázka na konci. Meria sa **odpoveď**, nie otvorenie (sledovanie otvorení je nespoľahlivé a zhoršuje doručovanie).
- **Jedna pripomienka robí veľa** — veľká časť odpovedí príde až na ňu; viac ako 2 e-maily na B2B v Nórsku pôsobí dotieravo.
- Bežná miera odpovedí 3–5 %, dobre cielené 10 %+. Pri 15 e-mailoch denne ≈ 1–3 odpovede týždenne na začiatku — to je realita, nie zlyhanie.
- **Zatiaľ žiadny platený nástroj** (Instantly, Lemlist…): pri 10–30 e-mailoch denne stačí Gmail + tento nástroj. Prehodnotiť pri > 50/deň — vtedy aj samostatná doména na oslovovanie, aby sa nepoškodila hlavná.
- Zdroj kontaktov: **Brreg (data.brreg.no)** — verejný register, odvetvie podľa kódu NACE, e-mail má ~15–20 % firiem. Zvyšok `doplnit` (web firmy, Google). gulesider.no vracia 403, 1881 e-maily nedáva.

## Pravidlá (právo + slušnosť)
- **Rozhoduje ADRESA, nie forma firmy (overené 28. 12. 2026 v usmernení Forbrukertilsynet k § 15, bod 2.4):**
  - ✅ `post@firma.no`, `info@…`, `kontakt@…` — adresa, ktorá nepatrí konkrétnemu človeku. Platí aj pre živnostníkov (ENK) — Luk 28. 12.: oslovujeme aj ich.
  - ❌ `meno.priezvisko@firma.no` — zakázané bez súhlasu, **aj keď je ponuka pre firmu a adresa je v Brreg**. (Ruší pokyn z 19. 12. o osobných pracovných adresách.) Nástroj ich drží v stave `osobna` a do dávky nedáva; dá sa zavolať.
  - ❌ súkromné schránky (gmail, hotmail, online.no…). Pri pochybnosti neposielať — zodpovedá odosielateľ.
  - Zdroj: forbrukertilsynet.no → Veiledninger → „markedsføring via e-post, SMS o.l.“
- **Zdroj e-mailov:** Brreg + weby firiem (`najdiweb` → `webyzapis` → `weby`). Ku každej adrese sa ukladá URL. Adresy nehádať.
- **„Desinfeksjon / desinfiserende“ v e-mailoch nepísať:** dezinfekčné prostriedky sú biocídy s vlastnými požiadavkami (miljodirektoratet.no). Písať „rengjøring“, „nøytraliserer lukt“.
- **Pasca Gmail konektora:** adresu webu v texte prerobí na `google.com/url?q=…`. Koncept robiť cez `htmlBody` a doménu rozdeliť: `isokor-skandinavia<span>.no</span>`. Po prvom koncepte dávky vždy overiť `get_draft`.
- Každý e-mail: kto píše (firma, meno, telefón) + veta, že netreba nič odhlasovať, príde najviac jedna pripomienka a po „nei takk“ nič (Luk 28. 12.). Tento sľub dodržať: po E2 už nikdy nepísať. Odhlásenie = uzavreté hneď, navždy.
- GDPR: oprávnený záujem (B2B ponuka relevantná k ich práci). Všeobecnú adresu firmy držíme aj po uzavretí — práve preto, aby sme im už nenapísali (Luk 28. 12.; ruší pôvodné „len doména“).
- **Nič neodchádza bez Lukovho „áno“** — výnimka je len trvalý súhlas v kroku 4.
- **STOP — neodosielať a povedať Lukovi:** `kontrola` hlási CHYBA · niekto sa sťažuje · 2 a viac nedoručených z jednej dávky · nórsky sviatok alebo víkend. Ceny v e-mailoch len schválené Lukom.

## Doména isokor-skandinavia.no — overené 19. 12. 2026
Z hlavičiek skutočných e-mailov odoslaných cez One.com (27. 10. a 23. 11., `Authentication-Results` od Gmailu aj One.com):

| Kontrola | Výsledok | Čo to znamená |
|---|---|---|
| **DKIM** | ✅ pass (`rsa1`; `ed1` Gmail nečíta, nevadí) | One.com e-maily podpisuje za našu doménu |
| **DMARC** | ✅ pass, politika **p=REJECT** | prísna — e-mail bez platného DKIM by príjemca odmietol; dnes prechádza vďaka DKIM |
| **SPF** | ❌ **none** — doména nemá SPF záznam | Google pri < 5000 e-mailoch/deň chce SPF *alebo* DKIM → doručí sa; ale Microsoft 365 (veľa nórskych firiem) a spamové filtre chýbajúce SPF berú ako mínus |

**✅ 19. 12. 19:31 SPF zapnuté** (Luk cez Aida v One.com → štandardný záznam `v=spf1 include:_custspf.one.com ~all`; DMARC a google-site-verification nezmenené). **Overené 19. 12. 19:53:** test lukas@ → Gmail: `spf=pass`, `dkim=pass` (rsa2), `dmarc=pass`. Doména je pripravená.
Shopify sa to netýka: posiela s envelope `maileriub.isokor-skandinavia.no` (vlastné SPF pass) + DKIM `iub` (overené na e-maile 19. 12.).

**Pôvodný záver:** odosielať sa dá, ale pred štartom **doplniť SPF** (5 minút v One.com → DNS → TXT na koreni domény).
Návrh záznamu: `v=spf1 include:_custspf.one.com ~all` — *include podľa pamäti agenta, overiť v One.com pomocníkovi / v ponuke DNS (One.com má aj hotovú šablónu SPF)*. `~all` (mäkké) zámerne, aby sa nepokazilo nič, čo posiela inou cestou (Shopify e-maily idú s vlastným podpisom).
Po zmene: agent overí na ďalšom e-maile, že `spf=pass`.

## Čo treba ešte spraviť pred prvou dávkou
1. Luk schváli/opraví šablóny (`odvetvia/*/SABLONA.md`) — teraz sú NÁVRH.
2. ~~Overiť doménu~~ ✅ 19. 12.: DKIM a DMARC OK, **SPF chýba** → Luk pridá TXT záznam v One.com (vyššie), agent overí `spf=pass`.
3. Prvá dávka: ut 22. 12. alebo radšej po sviatkoch (Nóri sú 23. 12.–1. 1. preč → **odporúčam štart po 4. 1. 2027**).
