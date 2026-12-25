All 10 password hashes cracked in under 10 minutes! Try harder next time  
![Pwned](pwned.png)

All 10 password hashes cracked in 10 minutes! Try harder next time  
![Pwned2](pwned1.png)

## Innehåll
Denna mapp innehåller flera program kopplat till att generera och knäcka hashar av olika slag.

### passwordgenerator.py
Lösenordsgenerator som genererar 10 hashade lösenord och sparar dessa i filen 'my_passwords.txt'. Lösenorden innehåller siffror 0-9 och är 11 tecken långa. De hashas med MD5 och är med mening osäkra.
#### Körning
```
py passwordgenerator.py
```
### my_passwords.txt
Lista med osäkra lösenord som ska knäckas i utbildningssyfte

### crack-hash.sh
Bash-skript som kan användas för att knäcka MD5-hashar med hjälp av verktyget hashcat.
#### Körning
```
./crack-hash.sh my_passwords.txt d?d?d?d?d?d?d?d?d?d?d?
```
Obs! Koden ovan är anpassad för just detta skript och lösenordsfilen angiven i repot. `my_passwords.txt` kan bytas ut mot en annan fil som innehåller hashar, och antal `d?` ska stämma överens med hur många tecken är i lösenorden man försöker knäcka.  

### hash-pin.py
Enkelt pythonskript som genererar hashar för numren 000000 - 999999 och jämför dessa med en hash som användaren matar in. Numren hashas med MD5 och sedan SHA-1 på första hashens råa bytes. Anledningen till skriptet är att verktyget hashcat inte kunde knäcka en hash då den utgår från hex-strängen, och inte råa bytes.
#### Körning
```
py hash-pin.py
```

### john.sh 
Ett skript som använder verktyget John i kali linux för att hämta in det hashade lösenordet angivet i /etc/shadow-mappen, och matchar denna mot en ordlista med kända lösenord. Syftet är att kontrollera om lösenordet förekommer i ordlistan, och därmed är osäkert.
#### Körning
```
./john.sh
```