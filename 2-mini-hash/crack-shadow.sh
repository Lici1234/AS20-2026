#!/bin/bash
# crack-shadow.sh
# Kör en ordlisteattack med John the Ripper mot lösenordshashar
# i /etc/shadow-format, med ordlistan rockyou.
#
# Author: Felicia
#
# Användning:
#   ./crack-shadow.sh <fil-med-shadow-poster>

# ---- 1. Kontrollera att en indatafil angavs ----
if [ -z "$1" ]; then
    echo "Användning: $0 <fil-med-shadow-poster>"
    exit 1
fi

INFIL="$1"
ARBETSFIL="hash-arbetsfil.txt"
ROCKYOU="/usr/share/wordlists/rockyou.txt"

# ---- 2. Kontrollera att indatafilen finns ----
if [ ! -f "$INFIL" ]; then
    echo "FEL: Hittar inte filen $INFIL"
    exit 1
fi

# ---- 3. Extrahera konton som har en riktig hash (börjar med $) ----
# Låsta konton (* eller !) hoppas över, för de går inte att knäcka.
grep -E '^[^:]+:\$' "$INFIL" > "$ARBETSFIL"
echo "[*] Sparade $(wc -l < "$ARBETSFIL") hash(ar) i $ARBETSFIL"

# ---- 4. Se till att ordlistan rockyou finns uppackad ----
if [ ! -f "$ROCKYOU" ]; then
    echo "[*] Packar upp rockyou.txt..."
    sudo gunzip -k "$ROCKYOU.gz"
fi

# ---- 5. Kör John the Ripper med ordlistan ----
# --format=crypt gör att John använder systemets crypt-funktion, som kan yescrypt.
# Utan den känner John inte igen hashen och säger "No password hashes loaded".
echo "[*] Startar John the Ripper..."
john --format=crypt --wordlist="$ROCKYOU" "$ARBETSFIL"

# ---- 6. Visa resultatet ----
echo ""
echo "[*] Knäckta lösenord:"
john --show "$ARBETSFIL"
