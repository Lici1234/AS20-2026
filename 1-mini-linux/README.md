# Linux Recon Script (AS20)

Ett Bash-script som automatiserar grundläggande systemrekognosering (recon)
i Linux och samlar in information om system, hårdvara, nätverk och användare.

## Användning
​```
chmod +x script.sh
./script.sh
​```

## Exempel på utdata
![Skärmdump](dump.png)# Mina script från AS20 på Frans

## Privilegie-eskalering & kontroller från LinPEAS

- **Skrivbara filer som ägs av root**: letar efter root-ägda filer som jag
  kan skriva i (`find / -writable -user root -type f`). Kan utnyttjas för att
  smyga in kod som sedan körs med roots rättigheter.
- **Capabilities på binärer**: listar program som fått extra superkrafter
  (`getcap -r /`). Felkonfigurerade capabilities är en klassisk väg till
  eskalering.
