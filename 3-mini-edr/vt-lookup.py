#!/usr/bin/env python3
"""
vt-lookup.py
Slår upp en SHA-256-hash hos VirusTotal och visar om filen är känd.
API-nyckeln läses från miljövariabeln VT_API_KEY, aldrig från koden.
"""

import json
import os
import re
import sys
import urllib.error
import urllib.request

# 1. TA EMOT HASHEN OCH KONTROLLERA FORMATET
if len(sys.argv) != 2:
    print("Användning: python vt-lookup.py <sha256-hash>")
    sys.exit(2)

file_hash = sys.argv[1].strip().lower()
if not re.fullmatch(r"[0-9a-f]{64}", file_hash):
    print("[!] Fel format: en SHA-256-hash är 64 tecken, 0-9 och a-f.")
    sys.exit(2)

# 2. LÄS API-NYCKELN FRÅN MILJÖVARIABELN
api_key = os.environ.get("VT_API_KEY")
if not api_key:
    print("[!] Miljövariabeln VT_API_KEY saknas.")
    sys.exit(2)

# 3. FRÅGA VIRUSTOTAL
request = urllib.request.Request(
    f"https://www.virustotal.com/api/v3/files/{file_hash}",
    headers={"x-apikey": api_key},
)

try:
    with urllib.request.urlopen(request, timeout=15) as response:
        data = json.load(response)
except urllib.error.HTTPError as error:
    if error.code == 404:
        print("[?] 404: Hashen finns inte i VirusTotal. Det betyder inte att filen är säker.")
        sys.exit(0)
    if error.code == 401:
        print("[!] 401: Fel API-nyckel.")
    elif error.code == 429:
        print("[!] 429: För många anrop. Vänta en minut och försök igen.")
    else:
        print(f"[!] Oväntat svar från VirusTotal: {error.code}")
    sys.exit(1)
except OSError as error:
    print(f"[!] Kunde inte nå VirusTotal: {error}")
    sys.exit(1)

# 4. SKRIV UT SAMMANFATTNINGEN
stats = data["data"]["attributes"]["last_analysis_stats"]
print(f"[+] 200: Hashen finns i VirusTotal: {file_hash}")
print(f"    Skadlig:    {stats['malicious']}")
print(f"    Misstänkt:  {stats['suspicious']}")
print(f"    Ej flaggad: {stats['undetected'] + stats['harmless']}")

if stats["malicious"] > 0:
    print("[!] Minst ett antivirusprogram flaggar filen som skadlig.")
else:
    print("[+] Inget antivirusprogram flaggar filen som skadlig.")