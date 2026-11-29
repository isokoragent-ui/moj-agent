#!/usr/bin/env bash
# PREČO: 11_PRODUKT (HUGSA) sa dáva cudzej firme. Nesmie v ňom zostať nič Lukovo:
# mená, firmy, ORG.NR., účty, e-maily, telefóny, adresy. Spustiť pred každým zabalením.
# Použitie: bash _nastroje/produkt_kontrola.sh [priečinok]   (predvolene 11_PRODUKT)
# Výnimka: DODAVATEL.md — tam patria údaje dodávateľa (Isokor Skandinavia AS).
cd "$(dirname "$0")/.." || exit 1
CIEL="${1:-11_PRODUKT}"
VZORY='Lukas|Hric|\bLuk\b|Isokor|Skandinavia|Skredderstuen|Vegårshei|Anne Sofie|922 ?112 ?975|912 ?689 ?441|2938 ?13|isokor-skandinavia|@gmail\.com|\b[0-9]{4} ?[0-9]{2} ?[0-9]{5}\b|\+47 ?[0-9]{3}'
NASLO=$(grep -rniE --exclude=DODAVATEL.md "$VZORY" "$CIEL" 2>/dev/null)
if [ -n "$NASLO" ]; then
  echo "❌ Osobné údaje v $CIEL:"; echo "$NASLO"; exit 1
fi
echo "✅ $CIEL je čistý (žiadne Lukove údaje podľa vzorov)."
