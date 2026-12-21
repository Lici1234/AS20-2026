#!/usr/bin/env python3
"""
av-test.py
Testar antivirus/EDR genom att skapa en ofarlig EICAR-testfil och
kontrollera om säkerhetsskyddet tar bort eller karantänsätter den.
Endast i utbildningssyfte. EICAR är helt ofarlig.
"""

import platform   # för att känna av operativsystemet
import hashlib     # för SHA-256
import time         # för att pausa och ge AV tid att reagera

# 1. KONTROLLERA OPERATIVSYSTEM (scriptet är avsett för Windows)
system = platform.system()   # ger "Windows", "Linux" eller "Darwin" (macOS)

if system == "Windows":
    print("[---] OS upptäckt:", platform.platform())
    print("[---] Windows upptäckt. Scriptet fortsätter..")
elif system == "Linux":
    print("[!] Linux upptäckt. Detta script är avsett för Windows.")
    exit()
elif system == "Darwin":
    print("[!] macOS upptäckt. Detta script är avsett för Windows.")
    exit()
else:
    print(f"[!] Okänt operativsystem ({system}). Avbryter.")
    exit()

# 2. DEFINIERA EICAR-SIGNATUREN + BERÄKNA SHA-256
# Raw string (r"...") så att \P bevaras exakt byte för byte.
eicar_str = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"

sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest()
print(f"[***] EICAR SHA-256 : {sha256_hash}")
print(f"[***] VirusTotal    : https://www.virustotal.com/gui/file/{sha256_hash}")

# 3. SKAPA FILEN SOM INNEHÅLLER SIGNATUREN
filnamn = "av-test-fil.txt"
try:
    with open(filnamn, "w") as f:
        f.write(eicar_str)
    print(f"[+++] Fil skapad: {filnamn}")
except Exception as e:
    print(f"[!!!] Kunde inte skapa filen: {e}")
    exit()

# 4. GE AV/EDR TID ATT REAGERA, KONTROLLERA OM FILEN FINNS KVAR
print("[...] Ger AV möjlighet att detektera och karantänisera viruset ...")
time.sleep(3)   # väntar 3 sekunder så antiviruset hinner agera

try:
    with open(filnamn, "r") as f:
        fil_innehall = f.read()
    if fil_innehall == eicar_str:
        print("[...] Filen finns kvar. AV/EDR reagerade INTE (eller mappen skannas inte).")
except Exception:
    print("[!!!] Filen kunde inte läsas!")
    print("[!!!] Antivirus har troligen tagit bort eller karantänat filen.")
    print("[---] Din AV/EDR-lösning är helt fungerande och skyddar mot kända signaturer.")
