#!/usr/bin/env python3
"""
solve-pin.py
Löser SSM-utmaningen Pin 2: hittar en PIN-kod vars hash matchar en given hash.

Utmaningens kod hashar PIN-koden med SHA1(MD5(pin)). Variablerna i utmaningen
var felnamngivna (sha1 var egentligen MD5 och md5 var SHA1), men den faktiska
algoritmen är SHA1 av MD5. PIN-koden är 6 siffror, så nyckelrymden är bara
10^6 = en miljon möjligheter, vilket går att prova igenom på en sekund.

Author: Felicia

Användning:
    python3 solve-pin.py <målhash> [antal_siffror]
"""

import hashlib
import sys


def hash_pin(pin):
    # Samma som utmaningen: SHA1 av de råa bytena från MD5(pin).
    md5_digest = hashlib.md5(pin.encode()).digest()
    return hashlib.sha1(md5_digest).hexdigest()


def main():
    if len(sys.argv) < 2:
        print("Användning: python3 solve-pin.py <målhash> [antal_siffror]")
        return 1

    target = sys.argv[1].lower()
    length = int(sys.argv[2]) if len(sys.argv) > 2 else 6

    print(f"[*] Provar alla {length}-siffriga PIN-koder mot {target}")
    for i in range(10 ** length):
        pin = str(i).zfill(length)
        if hash_pin(pin) == target:
            print(f"[+] Hittade PIN-koden: {pin}")
            return 0

    print("[-] Ingen PIN-kod matchade.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
