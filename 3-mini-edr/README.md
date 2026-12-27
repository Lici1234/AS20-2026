# Övning 3 – AV/EDR-test (EICAR)

## Vad övningen gör
Ett Python-script (av-test.py) skapar en ofarlig EICAR-testfil och kontrollerar
om Windows Defender upptäcker och tar bort/karantänsätter den.

## Så kör du
1. python av-test.py – skapar testfilen och verifierar AV-responsen.
2. ./get-telemetry.ps1 – hämtar Defender-loggarna (Event ID 1116 & 1117).

## Resultat
- Hotnamn som Defender rapporterade: Virus:DOS/EICAR_Test_File
- Åtgärd: Karantän
- Skärmdump: se dump.png


## Bonus 1 – VirusTotal Hash Lookup
`vt-lookup.py` tar emot en SHA-256-hash, kontrollerar formatet och frågar
VirusTotals API om filen är känd. Bara hashen skickas, aldrig själva filen.

### Så kör du (PowerShell)
```powershell
$env:VT_API_KEY = Read-Host "Klistra in nyckeln"
python vt-lookup.py <sha256-hash>
```

### Svar som hanteras
| Kod | Betydelse |
|---|---|
| 200 | Hashen finns, antal detektioner visas |
| 404 | Hashen är okänd (betyder inte att filen är säker) |
| 401 | Fel API-nyckel |
| 429 | För många anrop (gratisnivån: 4 per minut, 500 per dygn) |

API-nyckeln läses från miljövariabeln `VT_API_KEY` och finns aldrig i koden.