# Övning 2. MD5 Hash Cracker med Hashcat

Den här övningen handlar om lösenordshashning och hur man knäcker svaga hashar. Jag genererar slumpmässiga sifferlösenord, hashar dem med MD5 och testar hur långa de behöver vara för att stå emot olika knäckningsmetoder.

## Filer
- `safe-hash.py` : förbättrad version som genererar 10 st 11-siffriga lösenord och skriver ut **endast** MD5-hasharna (en per rad). Använder `secrets` i stället för `random`.
- `crack-hash.sh` : kör Hashcat mot en hashfil med en mask-attack.
- `my_passwords.txt` : de 10 MD5-hasharna från `safe-hash.py` (indata till Hashcat).

## Lösenordspolicy
Lösenorden består av **11 siffror [0-9]**. Det ger 10^11 = 100 miljarder möjliga kombinationer vilket är för långt för att slås upp direkt i rainbow tables (t.ex. CrackStation), men fortfarande knäckbart med brute force i rimlig tid på en vanlig dator.

## Så här gjorde jag
1. Gjorde ett första skript, `hash.py`, och testade korta lösenord mot CrackStation för att hitta var rainbow tables slutar fungera. Skriptet är borttaget enligt övningens instruktion.
2. Skapade `safe-hash.py` med tre ändringar: 11 siffror och 10 lösenord, bytte `random` till `secrets` (kryptografiskt säker slump), och att programmet skriver ut enbart hasharna (en per rad). Utan rubriker, lösenord i klartext eller annan text, så att Hashcat kan läsa filen direkt.
3. Sparade hasharna: `python3 safe-hash.py > my_passwords.txt`
4. Knäckte dem med Hashcat (mask-attack, 11 siffror):
   ```
   hashcat -m 0 -a 3 my_passwords.txt ?d?d?d?d?d?d?d?d?d?d?d
   ```
   `-m 0` = MD5, `-a 3` = mask-attack (brute force), `?d` = en siffra 0–9.

Man kan också köra samma attack med skriptet:

    chmod +x crack-hash.sh
    ./crack-hash.sh my_passwords.txt

## Resultat
Hashcat knäckte **10/10** lösenord på ca 5 minuter (CPU, i en VM).

## Slutsats
Längd ensamt räcker inte mot brute force när hashen är snabb som MD5, 11 siffror föll på några minuter. Riktiga system bör använda **långsamma** lösenordshashar som bcrypt eller Argon2, och `secrets` i stället för `random` så att slumpen blir oförutsägbar.

## Pwned
Alla 10 MD5-hashar knäcktes med Hashcat (mask-attack, 11 siffror). Try harder next time!

![Pwned](pwned.png)

## Bonus 1: lös SSM-utmaningen Pin 2

Skriptet `solve-pin.py` hittar en 6-siffrig PIN-kod vars hash matchar utmaningens hash.

### Så fungerar utmaningen
PIN-koden hashas i webbläsaren med crypto-js. I koden var variablerna felnamngivna:
`sha1` var i själva verket MD5 och `md5` var SHA1. Den faktiska algoritmen är därför
SHA1(MD5(pin)). PIN-koden är 6 siffror, så det finns bara 10^6 = en miljon möjliga
koder, en liten nyckelrymd som går att prova igenom på under en sekund.

### Så fungerar skriptet
1. Tar emot målhashen som argument (inget facit är hårdkodat).
2. Provar alla 6-siffriga koder, 000000 till 999999.
3. För varje kod räknar det ut SHA1 av MD5, precis som utmaningen.
4. Skriver ut koden när hashen stämmer.

### Så körde jag
    python3 solve-pin.py 724fbb027396e86ab68c116ad40fb9b6ebba09fb

Skriptet hittade rätt PIN-kod, som sedan gav CORRECT i utmaningen.

### Lärdom
En liten nyckelrymd gör att flera hashsteg inte hjälper, för man hinner prova alla
koder. Längd och slumpmässighet skyddar mer än antalet hashvarv. Och namnen på
variabler säger inget om vad koden gör, man måste läsa vad de tilldelas.

## Bonus 2: ordlisteattack mot yescrypt med John the Ripper

Skriptet `crack-shadow.sh` kör en ordlisteattack mot lösenordshashar i
`/etc/shadow`-format, med ordlistan rockyou.

### Så fungerar skriptet
1. Tar emot en fil med shadow-poster som argument.
2. Extraherar raderna som har en riktig hash (börjar med `$`) och hoppar över
   låsta konton (`*` eller `!`). Resultatet sparas i en arbetsfil.
3. Packar upp `rockyou.txt` om den inte redan är uppackad.
4. Kör John the Ripper med ordlistan. `--format=crypt` gör att John använder
   systemets crypt-funktion, som kan läsa yescrypt (`$y$`). Utan den känner
   John inte igen hashen och säger "No password hashes loaded".
5. Visar resultatet med `john --show`.

### Så testade jag
Jag skapade en testanvändare med ett svagt lösenord, hämtade dess rad ur
`/etc/shadow` och körde skriptet. John knäckte lösenordet, som fanns i rockyou.

    sudo useradd -m svaguser
    echo 'svaguser:password' | sudo chpasswd
    sudo grep svaguser /etc/shadow > mål.txt
    ./crack-shadow.sh mål.txt

### Om yescrypt
`$y$` är yescrypt, en modern och minneskrävande lösenordshash. Den gör varje
gissning långsam, vilket bromsar attacker. Men den skyddar inte mot svaga
lösenord som finns i en ordlista, vilket den här övningen visar.

Hash-filerna `mål.txt` och `hash-arbetsfil.txt` laddas inte upp, eftersom de
innehåller lösenordshashar.


