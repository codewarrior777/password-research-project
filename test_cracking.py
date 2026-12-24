#!/usr/bin/env python3
print("🚀 PYTHON CRACKING TEST")
print("="*50)

import hashlib

# Load original hashes with passwords
hash_to_password = {}
with open("data/hashes.txt", "r") as f:
    for line in f:
        line = line.strip()
        if ':' in line:
            hash_val, password = line.split(':', 1)
            hash_to_password[hash_val] = password

print(f"Loaded {len(hash_to_password)} hash-password pairs")

# Load wordlist
with open("wordlists/basic_wordlist.txt", "r") as f:
    wordlist = [line.strip() for line in f if line.strip()]

print(f"Testing {len(wordlist)} words from wordlist")
print("-"*50)

# Test each word
cracked = []
for word in wordlist:
    # Calculate MD5 of the word
    word_hash = hashlib.md5(word.encode()).hexdigest()
    
    # Check if this hash exists in our dataset
    if word_hash in hash_to_password:
        original_password = hash_to_password[word_hash]
        cracked.append((word, original_password))
        print(f"✓ '{word}' matches hash of '{original_password}'")

print("-"*50)
print(f"\n📊 RESULTS:")
print(f"Cracked: {len(cracked)}/{len(hash_to_password)}")

if cracked:
    print(f"\n🔓 CRACKED PASSWORDS:")
    for i, (guessed, original) in enumerate(cracked, 1):
        print(f"{i:2d}. Guessed: '{guessed}' (original was '{original}')")
else:
    print("\n💡 No passwords cracked. This could mean:")
    print("   - Passwords are not in the wordlist")
    print("   - Passwords are sufficiently complex")
    print("   - Wordlist is too small")

print("\n" + "="*50)
