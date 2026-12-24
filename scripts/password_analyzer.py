#!/usr/bin/env python3
import re
from collections import Counter

def analyze_passwords(password_file="data/test_passwords.txt"):
    try:
        with open(password_file, 'r') as f:
            passwords = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: File {password_file} not found")
        print("Run: python3 scripts/generate_test_passwords.py first")
        return
    
    print("=" * 50)
    print("PASSWORD ANALYSIS REPORT")
    print("=" * 50)
    print(f"Total passwords analyzed: {len(passwords)}\n")
    
    # Estadísticas básicas
    lengths = [len(pwd) for pwd in passwords]
    avg_length = sum(lengths) / len(lengths)
    
    print("1. LENGTH ANALYSIS")
    print(f"   Average length: {avg_length:.1f} characters")
    print(f"   Shortest: {min(lengths)} chars")
    print(f"   Longest: {max(lengths)} chars")
    
    # Distribución de longitudes
    length_counts = Counter(lengths)
    print("\n   Length distribution:")
    for length in sorted(length_counts.keys()):
        count = length_counts[length]
        percentage = (count / len(passwords)) * 100
        bar = "#" * int(percentage / 2)
        print(f"     {length:2d} chars: {count:4d} ({percentage:5.1f}%) {bar}")
    
    # Análisis de caracteres
    print("\n2. CHARACTER COMPOSITION")
    
    categories = {
        "Only lowercase": lambda p: p.islower() and p.isalpha(),
        "Only uppercase": lambda p: p.isupper() and p.isalpha(),
        "Only digits": lambda p: p.isdigit(),
        "Mixed case": lambda p: any(c.islower() for c in p) and any(c.isupper() for c in p) and p.isalpha(),
        "Letters + digits": lambda p: any(c.isalpha() for c in p) and any(c.isdigit() for c in p) and not any(not c.isalnum() for c in p),
        "With special chars": lambda p: any(not c.isalnum() for c in p)
    }
    
    for category, test in categories.items():
        count = sum(1 for pwd in passwords if test(pwd))
        percentage = (count / len(passwords)) * 100
        print(f"   {category:<20}: {count:4d} ({percentage:5.1f}%)")
    
    # Patrones comunes
    print("\n3. COMMON PATTERNS")
    patterns = {
        "Ends with 123": r'123$',
        "Starts with 123": r'^123',
        "Contains 'pass'": r'pass',
        "Contains 'admin'": r'admin',
        "Contains year 2023/2024": r'(2023|2024)',
        "Contains 'qwerty'": r'qwerty',
        "All numbers": r'^\d+$',
        "All letters": r'^[A-Za-z]+$',
    }
    
    for pattern_name, pattern_regex in patterns.items():
        count = sum(1 for pwd in passwords if re.search(pattern_regex, pwd, re.IGNORECASE))
        if count > 0:
            percentage = (count / len(passwords)) * 100
            print(f"   {pattern_name:<25}: {count:4d} ({percentage:5.1f}%)")
    
    # Top 10 contraseñas más comunes (si hay duplicados)
    password_counts = Counter(passwords)
    duplicates = {pwd: count for pwd, count in password_counts.items() if count > 1}
    
    if duplicates:
        print(f"\n4. DUPLICATE PASSWORDS FOUND: {len(duplicates)}")
        print("   Most common duplicates:")
        for pwd, count in list(password_counts.most_common(10)):
            if count > 1:
                print(f"     '{pwd}' appears {count} times")
    
    print("\n" + "=" * 50)
    print("RECOMMENDATIONS:")
    print("1. Use passwords with at least 12 characters")
    print("2. Mix uppercase, lowercase, numbers, and symbols")
    print("3. Avoid common patterns like '123', 'password', 'admin'")
    print("4. Consider using a password manager")
    print("=" * 50)

if __name__ == "__main__":
    analyze_passwords()
