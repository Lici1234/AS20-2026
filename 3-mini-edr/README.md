# Övning 3 – AV/EDR-test (EICAR)

## Vad övningen gör
Ett Python-script (av-test.py) skapar en ofarlig EICAR-testfil och kontrollerar
om Windows Defender upptäcker och tar bort/karantänsätter den.

## Så kör du
1. python av-test.py – skapar testfilen och verifierar AV-responsen.
2. ./get-telemetry.ps1 – hämtar Defender-loggarna (Event ID 1116 & 1117).

## Resultat
- Hotnamn som Defender rapporterade: [t.ex. Virus:DOS/EICAR_Test_File]
- Åtgärd: [t.ex. Quarantine / Remove]
- Skärmdump: se dump.png
