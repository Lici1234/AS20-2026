#!/usr/bin/env python3
# -*- -*- -*-

"""
Password and Hash Generator (safer version of hash.py)
Generates 10 random passwords with 11 digits and prints only their MD5 hashes.

Author:        Frans Schartau (original)
Modified by:   Felicia
Last Update:   2026-12-26

WARNING!:
MD5 is considered cryptographically broken and should not be used for security-critical applications.
"""

import secrets
import hashlib

def generate_random_number_string():
    """
    Generates a random string consisting only of digits.
    The length is fixed to PWD_LGT constant.
    
    Returns:
        str: A random string containing only digits (0-9) with fixed length.
        
    Example:
        '47382916503'  # Random 11-digit string
    """
    # Använder secrets.choice i stället för random.choice, för att siffrorna inte ska gå att förutsäga.
    # Alla kombinationer med 11 siffror är lika troliga.
    return ''.join(secrets.choice("0123456789") for X in range(PWD_LGT))

def md5_hash(text):
    """
    Calculates the MD5 hash of a given string.
    
    Args:
        text (str): The input string to hash.
        
    Returns:
        str: The hexadecimal representation of the MD5 hash.
        
    Security Note:
        MD5 is cryptographically broken and vulnerable to collision attacks.
        It should not be used for password storage or security-sensitive applications.
        Consider using SHA-256 or bcrypt instead for real-world applications.
    """
    # encode() konverterar sträng till bytes, vilket krävs av hashlib
    # hexdigest() returnerar hash-värdet som en hexadecimal sträng
    return hashlib.md5(text.encode()).hexdigest()

def main():
    for i in range(NO_PASS):
        password = generate_random_number_string()
        print(md5_hash(password))

# Fasta konstanter för programmet (Går att ändra på efter behov)
PWD_LGT = 11
NO_PASS = 10

# Standard Python idiom för att kontrollera om skriptet körs direkt!
if __name__ == "__main__":
    main()
