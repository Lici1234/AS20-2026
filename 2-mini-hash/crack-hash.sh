#!/bin/bash
# Enkelt script för MD5-hashcracking med hashcat
# Användning: ./crack-hash.sh [HASH_FILE] [MASK]

HASH_FILE="${1:-my_passwords.txt}"   # 1: sökväg till fil med hashar
MASK="${2:-?d?d?d?d?d?d?d?d?d?d?d}"   # 2: mask = 11 siffror (?d = en siffra)
HASH_TYPE="0"                         # 0 = MD5
ATTACK_MODE="3"                       # 3 = Mask-attack

# Kontrollera att hashcat är installerat
if ! command -v hashcat &> /dev/null; then
    echo "ERROR: hashcat är inte installerat!"
    echo "Installera med: sudo apt install hashcat"
    exit 1
fi

echo "=== Hashcat MD5 Cracker ==="
hashcat --version | head -n 1
echo "[*] Startar hashcat ..."

hashcat -m "$HASH_TYPE" -a "$ATTACK_MODE" "$HASH_FILE" "$MASK" -O -w 3 --force

echo "[!] Knäckta lösenord (--show):"
hashcat -m "$HASH_TYPE" "$HASH_FILE" --show --force
echo "[*] Klart!"
