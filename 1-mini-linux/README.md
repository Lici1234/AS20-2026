# Linux Recon Script (AS20)

Ett Bash-script som automatiserar grundläggande systemrekognosering (recon)
i Linux och samlar in information om system, hårdvara, nätverk och användare.

## Användning
```
chmod +x script.sh
./script.sh
```

## Exempel på utdata
![Skärmdump](dump.png)

## Privilegie-eskalering & kontroller från LinPEAS

- **Skrivbara filer som ägs av root**: letar efter root-ägda filer som jag
  kan skriva i (`find / -writable -user root -type f`). Kan utnyttjas för att
  smyga in kod som sedan körs med roots rättigheter.
- **Capabilities på binärer**: listar program som fått extra superkrafter
  (`getcap -r /`). Felkonfigurerade capabilities är en klassisk väg till
  eskalering.

## Bonus 1: källa till LinPEAS-kontrollerna

Kontrollerna bygger på [LinPEAS](https://github.com/peass-ng/PEASS-ng/tree/master/linPEAS):

| Kommando i script.sh | Källa i LinPEAS |
| --- | --- |
| `find / -writable -user root -type f` | `16_Writable_root_execs.sh`, förenklad version |
| `getcap -r / 2>/dev/null` | `4_Capabilities.sh` |

## Bonus 2: signerade commits

1. Skapade ett nyckelpar i Kali: `ssh-keygen -t ed25519`
2. Lade till den publika nyckeln på GitHub som **Signing Key**.
3. Ställde in Git så att commits signeras: `git config --global commit.gpgsign true`

`-t` väljer typ av nyckel. Ed25519 är en modern typ med korta nycklar, hög säkerhet och snabb signering.

GitHub visar **Verified** på signerade commits. Då syns det att de är gjorda med min nyckel och inte har ändrats.
