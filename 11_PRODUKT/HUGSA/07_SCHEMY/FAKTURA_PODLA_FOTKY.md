# Schéma: faktúra podľa fotky klientovej faktúry

*Kedy: pri `/nastav` (fáza 3) alebo keď firma chce, aby faktúry vyzerali ako doteraz.*

## Kroky
1. **Vypýtaj si fotku poslednej vystavenej faktúry** (celá strana, ostrá, rovno) → `_inbox/`.
   Ak má aj **logo ako súbor** (PNG/SVG/PDF z webu, od grafika), vypýtaj si ho tiež — je ostrejšie než výrez z fotky.
2. **Prečítaj fotku** a vypíš človeku, čo si z nej vyčítal: názov, adresa, IČO/DIČ/IČ DPH (Org.nr.),
   účet/IBAN, SWIFT, banka, splatnosť, nadpis dokladu, texty pri platbe a v päte, farba.
3. **Čísla mu prečítaj späť po skupinách** (IBAN, IČO, DIČ) a nechaj si ich potvrdiť. Až potom zapíš.
4. Zapíš do `02_PRACA/firmy/<kľúč>/firma.json`: údaje firmy + `"vzhlad"`:
   `farba` (hlavná farba z loga/faktúry, HEX), `nadpis` (presne ako na jeho faktúre), `platba_riadky`
   (IBAN, SWIFT, variabilný symbol → `{cislo}`), `pata_riadky` (zápis v registri a pod.), `poznamka_faktura`.
5. **Logo:** súbor → `firmy/<kľúč>/logo.png`. Ak je len fotka: vystrihni logo (Pillow, ktorý prišiel s reportlab),
   ulož ako `logo.png` a povedz, že je to dočasné — originál je ostrejší.
6. **Skúšobná faktúra:** `faktura.py nova` s jedným vymysleným riadkom → PDF. Ukáž ju vedľa jeho fotky:
   „Takto bude vyzerať — sedí všetko?“ Opravuj, kým nepovie áno. Skúšobnú faktúru potom zmaž (po „áno“)
   a nastav `posledne_cislo_faktury` na jeho skutočné posledné číslo.

## Pasce
- **Číslo z fotky nie je ďalšie číslo.** Fotka je stará faktúra — posledné vystavené číslo sa spýtaj.
- **Prečítané čísla z fotky sa mýlia** (0/O, 1/7, 5/S, 8/B). Účet a IČO vždy nechať potvrdiť.
- **Rozloženie sa nekopíruje 1:1.** Nástroj má jedno čisté rozloženie; prenášame farbu, logo, nadpis a texty.
  Ak firma potrebuje úplne iné rozloženie, zapíš to ako požiadavku do `08_ROZHODNUTIA/` — neprerábaj nástroj potajomky.
- **Povinné náležitosti sa líšia podľa krajiny** (napr. dátum dodania, IČ DPH odberateľa, „daňový doklad“).
  Čo bolo na jeho starej faktúre, ponechaj; o zvyšku nech rozhodne účtovník.
