# Innehåll
Denna mapp innehåller tre skript avseende identifiering av skadliga filer, inhämtning av telemetri, samt kontroll av fil-hashar. 

## av-test.py
Skript som skapar en .txt-fil innehållande teststrängen EICAR, som ska flaggas av antivirus i testsyfte. Filen identifieras av Windows Defender, och skriptet kontrollerar sedan så att innehållet i filen inte längre matchar EICAR-strängen. Om innehållet matchar fungerar inte Defender som tänkt. Programmet kontrollerar även så att det körs i Windows-miljö och avslutas om något annat operativsystem upptäcks. 

Identifierade problem:
Om inställningen "Smart App Control" är aktiverad i Windows fungerar inte programmet som tänkt, och ingen flaggning i defender görs.

### Krav
- Windows med Windows Defender aktiverat
- Python 3

### Körning
```powershell
py av-test.py
```
Skriptet skapar filen `not-dangerous.txt` i samma mapp, väntar 3 sekunder och försöker sedan läsa filen:
- **"Ett fel uppstod!"** betyder att filen inte gick att läsa, troligtvis för att antivirus har tagit bort den eller satt den i karantän. Det är det förväntade resultatet.
- **"Filen finns kvar"** betyder att antivirus inte har agerat. Ta då bort `not-dangerous.txt` manuellt efter testet.

## get-telemetry.ps1
Powershell-skript som samlar in de 4 senaste instanserna av event-ID 1116 och 1117 från Windows Event Viewer.   
1116 - Skadlig fil har identifierats  
1117 - Windows Defender har agerat och utfört en åtgärd kopplad till en skadliga filen  

### Krav
- Windows med Windows Defender
- PowerShell 

### Körning
Kör först `av-test.py` så att det finns en händelse att visa, och sedan:
```powershell
powershell -ExecutionPolicy Bypass -File .\get-telemetry.ps1
```
Windows blockerar ofta PowerShell-skript som standard. `-ExecutionPolicy Bypass` tillåter skriptet för just den här körningen och ändrar inga inställningar permanent.

Skriptet visar tidpunkt, event-ID och meddelande för varje händelse. Om loggen är tom visas "Inga logghändelser hittades".

## vt-lookup.py
Skript som tar emot en SHA-256 hash från användaren och slår upp den mot VirusTotals API (v3) för att kontrollera om filen är känd eller flaggad som skadlig. Resultatet visar en bedömning, filnamn, filtyp, hur många antivirusmotorer som har flaggat filen och en länk till VirusTotal. 

### Krav
- Python 3
- Ett konto på [VirusTotal](https://www.virustotal.com) och en egen API-nyckel, som finns under "API key" på kontot

### Lägga in API-nyckeln
Skriptet läser nyckeln från miljövariabeln `VT_API_KEY`. Om variabeln saknas frågar skriptet efter nyckeln, och det som skrivs in syns inte på skärmen. Nyckeln sparas aldrig av skriptet.

**Permanent i Windows:**
1. Sök på "miljövariabler" i Startmenyn och öppna "Redigera miljövariabler för ditt konto"
2. Klicka på "Ny" under användarvariablerna
3. Ange `VT_API_KEY` som namn och klistra in API-nyckeln som värde
4. Starta om terminalen helt (och VS Code om det används), annars hittas inte variabeln

Kontrollera att variabeln hittas i PowerShell. Svaret ska bli `True`:
```powershell
Test-Path Env:VT_API_KEY
```

**Tillfälligt, endast i det öppna PowerShell-fönstret:**
```powershell
$env:VT_API_KEY = Read-Host "API-nyckel"
```

Dela aldrig API-nyckeln och lägg inte in den i koden eller på GitHub.

### Körning
```powershell
py vt-lookup.py
```
Ange sedan en SHA-256 hash (64 tecken). För att testa kan hashen för den ofarliga testfilen EICAR användas:
```
275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f
```

### Statuskoder
| Kod | Betydelse |
|---|---|
| 200 | Hashen hittades och resultatet visas |
| 401 | API-nyckeln är felaktig eller saknas |
| 403 | API-nyckeln saknar behörighet |
| 404 | Hashen finns inte hos VirusTotal |
| 429 | För många anrop, vänta och försök igen |

### Begränsningar
- En okänd hash (404) betyder inte att filen är säker, bara att VirusTotal inte känner till den.
- En fil bedöms som skadlig redan när en enda motor flaggar den, vilket kan ge falsklarm.

# Skärmdumpar 

### Bild som visar körning av av-test.py och get-telemetry.ps1
![dump3.png](dump3.png)

## Bild som visar körning av vt-lookup.py med teststrängen från EICAR
![dump4.png](dump4.png)

