#!/bin/bash

## Detta script samlar in grundläggande systeminformation (RECON)
# i en Linux-miljö och letar efter möjliga felkonfigurationer.
# #
# # Kan användas som första steg (recon) inför t.ex. privilegie-
# # eskalering via sårbar kernel eller felaktiga rättigheter.
# #
# # Author:      Felicia
# # Last Update: 2026-12-17

# # ---- Färgkoder för snyggare och mer lättläst utdata ----
GREEN='\033[0;32m'      # grön text
YELLOW='\033[0;33m'     # gul text
RESET='\033[0m'         # återställer färgen till normal

# # ---- Rensa skärmen och skriv ut en tydlig banner ----

clear
echo -e "${YELLOW}=================================================${RESET}"
echo -e "${YELLOW}  Välkommen till mitt RECON-script för Linux${RESET}"
echo -e "  Körs av: $USER | Datum: $(date '+%Y-%m-%d %H:%M:%S')"
echo -e "${YELLOW}=================================================${RESET}"
echo ""

# ============================================================
# 1. SYSTEM & KERNEL
# ============================================================
echo -e "${GREEN}[+] SYSTEMINFORMATION (OS & Kernel)${RESET}"
uname -a
echo ""
echo "[*] Distribution:"
cat /etc/os-release | grep "PRETTY_NAME"
echo "[*] Värdnamn (hostname): $(hostname)"
echo "[*] Systemet har varit igång (uptime):"
uptime -p
echo ""

# ============================================================
# 2. HÅRDVARA (CPU, RAM, disk)
# ============================================================
echo -e "${GREEN}[+] HÅRDVARA (CPU, RAM & Disk)${RESET}"
echo "[*] CPU:"
lscpu | grep "Model name"
echo "[*] RAM (minne):"
free -h | grep "Mem:"
echo "[*] Diskutrymme:"
df -h --total | grep "total"
echo ""

# ============================================================
# 3. ANVÄNDARE & KONTON
# ============================================================
echo -e "${GREEN}[+] ANVÄNDARE & KONTON${RESET}"
echo "[*] Inloggad som: $(whoami)"
echo "[*] Mina grupper och ID:n:"
id
echo "[*] Konton med ett aktivt inloggningsskal (potentiella inloggningskonton):"
cat /etc/passwd | grep "sh$"
echo ""

# ============================================================
# 4. NÄTVERK
# ============================================================
echo -e "${GREEN}[+] NÄTVERK${RESET}"
echo "[*] IP-adresser:"
ip -brief address
echo "[*] Standard-gateway (router):"
ip route | grep "default"
echo "[*] Öppna/lyssnande portar och tjänster:"
ss -tulpn
echo ""

# ============================================================
# 5. SÄKERHET & MÖJLIGA FELKONFIGURATIONER
# ============================================================
echo -e "${GREEN}[+] SÄKERHETSKONTROLL (möjliga sårbarheter)${RESET}"
echo "[*] Vad får min användare köra som root (sudo)?"
sudo -l 2>/dev/null
echo "[*] SUID-filer (program som körs med ägarens rättigheter – vanlig väg till privilegie-eskalering, visar det 10 första raderna):"
find / -perm -4000 -type f 2>/dev/null | head -n 10
# Källa: LinPEAS, 16_Writable_root_execs.sh. Där söks filer som ägs av root och som andra kan ändra.
# Kommandot nedan är en förenklad version: find / -writable -user root -type f
echo "[*] Skrivbara filer som ägs av root (från LinPEAS - kan utnyttjas för privilegie-eskalering, visar 10 första):"
find / -writable -user root -type f 2>/dev/null | head -n 10
# Källa: LinPEAS, 4_Capabilities.sh. Kommandot som hämtats: getcap -r / 2>/dev/null
echo "[*] Capabilities på binärer (från LinPEAS - felkonfigurerade capabilities kan ge eskalering):"
getcap -r / 2>/dev/null | head -n 10
echo ""

echo -e "${GREEN}[*] RECON SLUTFÖRD!${RESET}"
