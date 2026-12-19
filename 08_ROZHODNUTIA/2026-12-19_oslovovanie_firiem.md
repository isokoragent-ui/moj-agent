# Oslovovanie firiem e-mailom — po odvetviach, malé dávky, kto mlčí, vypadne

**Dátum:** 2026-12-19 · **Kto:** Luk (zadanie), agent (postup) · **Projekt:** b2b

## Rozhodnuté (Luk)
- Samostatná zložka na B2B oslovovanie; **každé odvetvie zvlášť** (sklenárstva, tréningové centrá, upratovacie firmy, Airbnb/prenájom, ďalšie podľa potreby).
- Agent / pomocník zbiera kontakty a robí zoznamy.
- Začiatok do ~15 e-mailov denne, viac až keď sa schránka „zahreje“.
- Kto sa neozve, vypadne zo zoznamu a je označený, že e-mail dostal bez odpovede.

## Postup (agent, na základe prieskumu)
- Zdroj: Brreg (verejný register, NACE kódy). Len firmy, nie ENK ani súkromné adresy (§ 15 markedsføringsloven).
- E1 + jedna pripomienka E2 po 4 prac. dňoch → po ďalších 7 prac. dňoch archív `bez_odpovede` (`ODOSLANE.csv`, už nikdy znova).
- Zahrievanie 10 → 15 → 15 → 20 → 25 → 30 denne po týždňoch; stop pri bounce > 3 % alebo sťažnosti.
- Krátky text bez príloh, 1 otázka, odhlásenie v každom e-maile. Odosiela sa zo salg@ cez Gmail **až po Lukovom „áno“ na dennú dávku**.
- Žiadny platený nástroj, kým nejdeme nad ~50/deň.

- **Podpis oslovení: Lukas Hric** (Luk 19. 12.) — je to jeho oslovenie, každú dávku schvaľuje pred odoslaním (nie agent v jeho mene bez kontroly).

- **Zdroj adries (Luk 19. 12.):** okrem Brreg aj e-maily zverejnené na weboch firiem a v katalógoch, vrátane osobných pracovných (meno@firma.no). Ukladá sa zdroj (URL) a meno/rola. Súkromné schránky a hádané adresy nie.

## Prečo
Hromadná rozosielka z novej domény = spam a zlá povesť domény. Malé osobné dávky + jedna pripomienka dávajú najviac odpovedí na e-mail. Archív chráni pred opakovaným otravovaním tých istých firiem.

Detaily: `02_PRACA/oslovovanie/README.md`
