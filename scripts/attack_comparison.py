#!/usr/bin/env python3
"""
Compare different password attack methods
"""
import hashlib
from datetime import datetime

def compare_attack_methods():
    print("=" * 80)
    print("⚔️  PASSWORD ATTACK METHODS COMPARISON")
    print("=" * 80)
    
    # Load test data
    with open("data/hashes.txt", 'r') as f:
        hashes = {}
        for line in f:
            line = line.strip()
            if ':' in line:
                h, p = line.split(':', 1)
                hashes[h] = p
    
    total_passwords = len(hashes)
    
    print(f"\n📊 Dataset: {total_passwords} synthetic passwords")
    
    # Test dictionary attack
    print("\n" + "1. 📚 DICTIONARY ATTACK")
    print("   " + "-" * 40)
    
    with open("wordlists/basic_wordlist.txt", 'r') as f:
        wordlist = [line.strip() for line in f]
    
    dict_cracked = []
    start = datetime.now()
    
    for word in wordlist:
        h = hashlib.md5(word.encode()).hexdigest()
        if h in hashes:
            dict_cracked.append((word, hashes[h]))
    
    dict_time = (datetime.now() - start).total_seconds()
    dict_rate = len(wordlist) / dict_time if dict_time > 0 else 0
    
    print(f"   Wordlist size: {len(wordlist)} words")
    print(f"   Time: {dict_time:.4f} seconds")
    print(f"   Speed: {dict_rate:.0f} words/second")
    print(f"   Cracked: {len(dict_cracked)} passwords")
    print(f"   Success rate: {(len(dict_cracked)/total_passwords)*100:.2f}%")
    
    # Test hybrid attack (dictionary + simple variations)
    print("\n" + "2. 🔄 HYBRID ATTACK (Dictionary + variations)")
    print("   " + "-" * 40)
    
    hybrid_cracked = []
    variations = ['123', '1234', '12345', '!', '@', '1', '12']
    start = datetime.now()
    
    for word in wordlist[:50]:  # Test first 50 for speed
        # Try word alone
        h = hashlib.md5(word.encode()).hexdigest()
        if h in hashes:
            hybrid_cracked.append((word, hashes[h]))
        
        # Try with number suffixes
        for var in variations:
            test_word = word + var
            h = hashlib.md5(test_word.encode()).hexdigest()
            if h in hashes:
                hybrid_cracked.append((test_word, hashes[h]))
    
    hybrid_time = (datetime.now() - start).total_seconds()
    
    print(f"   Tested: {len(wordlist[:50])} base words + variations")
    print(f"   Time: {hybrid_time:.4f} seconds")
    print(f"   Cracked: {len(hybrid_cracked)} passwords")
    
    # Brute force complexity analysis
    print("\n" + "3. 🔨 BRUTE FORCE ATTACK ANALYSIS")
    print("   " + "-" * 40)
    
    charset_sizes = {
        "Digits only (0-9)": 10,
        "Lowercase (a-z)": 26,
        "Lowercase + digits": 36,
        "All letters (a-zA-Z)": 52,
        "All letters + digits": 62,
        "Full set (+ symbols)": 72
    }
    
    print("\n   Time to crack (at 1 billion attempts/second):")
    for name, size in charset_sizes.items():
        for length in [4, 6, 8]:
            combinations = size ** length
            seconds = combinations / 1_000_000_000
            
            if seconds < 60:
                time_str = f"{seconds:.2f}s"
            elif seconds < 3600:
                time_str = f"{seconds/60:.2f}m"
            elif seconds < 86400:
                time_str = f"{seconds/3600:.2f}h"
            elif seconds < 31536000:
                time_str = f"{seconds/86400:.2f}d"
            else:
                time_str = f"{seconds/31536000:.2f}y"
            
            if length == 4:
                print(f"\n   {name}:")
            print(f"     {length} chars: {time_str}")
    
    print("\n" + "=" * 80)
    print("🎯 ATTACK METHOD EFFECTIVENESS:")
    print("-" * 80)
    
    methods = [
        ("Dictionary", len(dict_cracked), dict_time, len(wordlist)),
        ("Hybrid", len(hybrid_cracked), hybrid_time, len(wordlist[:50]) * (1 + len(variations))),
    ]
    
    print("\nMethod           | Cracked | Time(s) | Attempts | Success Rate")
    print("-" * 70)
    
    for name, cracked, time, attempts in methods:
        rate = (cracked / total_passwords) * 100 if total_passwords > 0 else 0
        print(f"{name:15} | {cracked:7d} | {time:7.4f} | {attempts:8d} | {rate:6.2f}%")
    
    print("\n" + "=" * 80)
    print("💡 KEY INSIGHTS:")
    print("1. Dictionary attacks are FAST but only work on common passwords")
    print("2. Hybrid attacks catch simple variations (password123, hello!)")
    print("3. Brute force is SLOW but eventually cracks everything")
    print("4. Success depends on password complexity and uniqueness")
    print("\n🔐 DEFENSE STRATEGY:")
    print("• Use long passwords (12+ characters)")
    print("• Mix character types")
    print("• Avoid dictionary words")
    print("• Use unique passwords for each site")
    print("=" * 80)

if __name__ == "__main__":
    compare_attack_methods()
