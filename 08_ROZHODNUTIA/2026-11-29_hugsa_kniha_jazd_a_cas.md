# HUGSA: kniha jázd nie, faktúra z fotky áno, ďalší doplnok = pracovný čas

*Rozhodnuté: 2026-11-29 (Luk)*

## Čo
1. **Kniha jázd do HUGSA nepatrí.** Firmy ju majú väčšinou v GPS a účtovník má dáta v reálnom čase.
   (Lukova vlastná `kjorebok.py` ostáva, len pre neho.)
2. **Faktúra podľa fotky:** klient odfotí svoju faktúru, agent z nej prenesie údaje, logo, farbu a texty
   (`firma.json → vzhlad`, schéma `11_PRODUKT/HUGSA/07_SCHEMY/FAKTURA_PODLA_FOTKY.md`).
3. **Knižnicu reportlab** (PDF) si agent pri `/nastav` overí a nainštaluje sám po „áno“ klienta.
4. **Ďalší doplnok:** evidencia pracovného času — začiatok, koniec, projekt, pauzy, sledovanie a raport.

## Prečo
Klient má urobiť čo najmenej: odfotiť a potvrdiť. Kniha jázd by duplikovala to, čo už majú.
