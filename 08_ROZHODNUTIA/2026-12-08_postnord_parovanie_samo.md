# 2026-12-08 — PostNord kvitteringy párovať so Shopify samo

**Rozhodnutie:** Agent každý nový PostNord kvittering z pošty spáruje so Shopify objednávkou a zapíše do agendy AS (doprava, príjem e-shop, poplatok) **bez pýtania**. Luk: „Áno“ (8. 12. 2026).
**Kedy beží:** pri `/rano` a pri otvorení okna účtovníctva (nie naplánovaná úloha — autopilot sa zaslúži, nezapína).
**Hranica:** keď zhoda nie je jednoznačná (iná firma, súkromné, viac kandidátov) → nezapisovať, opýtať sa.
**Prečo:** robili sme to ručne už 4× (#1047, #1048, #1049 + novembrové), vždy rovnako; je to len interný zápis, nič nejde von.
**Postup:** `07_SCHEMY/POSTNORD_KVITTERING_SHOPIFY.md`
