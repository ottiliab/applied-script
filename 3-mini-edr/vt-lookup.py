import getpass
import json
import os
import re
import sys
import urllib.error
import urllib.request

API_URL = "https://www.virustotal.com/api/v3/files/"
GUI_URL = "https://www.virustotal.com/gui/file/"
TIMEOUT = 15 


def read_api_key():
    key = os.environ.get("VT_API_KEY", "").strip()
    if not key:
        key = getpass.getpass("Ange din VirusTotal API-nyckel: ").strip()
    return key


def is_sha256(text):
    return re.fullmatch(r"[0-9a-fA-F]{64}", text) is not None


def lookup_hash(file_hash, api_key):
    request = urllib.request.Request(API_URL + file_hash, headers={"x-apikey": api_key})
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            return response.status, json.load(response)
    except urllib.error.HTTPError as error:
        return error.code, None


def print_result(file_hash, data):
    attributes = data["data"]["attributes"]
    stats = attributes["last_analysis_stats"] 
    malicious = stats.get("malicious", 0)
    suspicious = stats.get("suspicious", 0)
    harmless = stats.get("harmless", 0)
    undetected = stats.get("undetected", 0)
    total = malicious + suspicious + harmless + undetected 

    if malicious > 0:
        verdict = "SKADLIG - flaggad av minst en antivirusmotor"
    elif suspicious > 0:
        verdict = "MISSTÄNKT - ingen motor säger skadlig, men minst en är misstänksam"
    elif total == 0:
        verdict = "OKÄNT - filen är känd men det saknas analysresultat"
    else:
        verdict = "INGA TRÄFFAR - känd fil som ingen motor har flaggat"

    print("\n=== Resultat från VirusTotal ===")
    print(f"[*] Bedömning   : {verdict}")
    print(f"[*] SHA-256     : {file_hash}")
    print(f"[*] Filnamn     : {attributes.get('meaningful_name', 'okänt')}")
    print(f"[*] Filtyp      : {attributes.get('type_description', 'okänd')}")
    print(f"[*] Skadlig     : {malicious} av {total} motorer")
    print(f"[*] Misstänkt   : {suspicious} av {total} motorer")
    print(f"[*] Länk        : {GUI_URL}{file_hash}")


def main():
    file_hash = input("Ange en SHA-256 hash: ").strip().lower()
    if not is_sha256(file_hash):
        print("Ogiltig hash! En SHA-256 hash består av exakt 64 tecken (0-9, a-f).")
        return 1

    api_key = read_api_key()
    if not api_key:
        print("Ingen API-nyckel angavs. Programmet avslutas.")
        return 1

    try:
        status, data = lookup_hash(file_hash, api_key)
    except (OSError, ValueError):
        print("Kunde inte hämta ett giltigt svar från VirusTotal. Kontrollera nätverket och nyckeln.")
        return 1

    if status == 200:
        print_result(file_hash, data)
        return 0
    elif status == 404:
        print("404: Hashen finns inte hos VirusTotal. Det betyder att filen är okänd, inte att den är säker.")
    elif status == 429:
        print("429: För många anrop. Vänta en stund och försök igen (din kvot kan vara slut).")
    elif status == 401:
        print("401: API-nyckeln är felaktig eller saknas.")
    elif status == 403:
        print("403: Åtkomst nekad. API-nyckeln saknar behörighet.")
    else:
        print(f"Oväntad statuskod från VirusTotal: {status}")
    return 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt: #ctrl+c
        print("\nAvbrutet av användaren.")
        sys.exit(1)
