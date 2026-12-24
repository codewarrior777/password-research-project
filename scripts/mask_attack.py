#!/usr/bin/env python3
"""
Mask Attack Simulation (Pattern-based brute force)
Common patterns like: Capital letter + lowercase + digits + symbol
"""
import hashlib
import itertools

def mask_attack_simulation():
    print("=" * 70)
    print("🎭 MASK ATTACK SIMULATION")
    print("=" * 70)
    print("Tests common password patterns instead of all combinations")
    print("This is smarter than pure brute force")
    
    # Common masks (patterns)
    masks = [
        ("?l?l?l?l?d?d?d", "4 letters + 3 digits (word123)"),
        ("?u?l?l?l?l?d?d", "Capital + 4 letters + 2 digits (Hello12)"),
        ("?l?l?l?l?l?l?d?d", "6 letters + 2 digits (password12)"),
        ("?u?l?l?l?d?d?d?d", "Capital + 3 letters + 4 digits (User1234)"),
        ("?d?d?d?d?d?d", "6 digits (123456)"),
        ("?l?l?l?l?l?l?l?l", "8 lowercase letters"),
    ]
    
    # Character sets
    char_sets = {
        '?l': 'abcdefghijklmnopqrstuvwxyz',  # lowercase
        '?u': 'ABCDEFGHIJKLMNOPQRSTUVWXYZ',  # uppercase
        '?d': '0123456789',                   # digits
        '?s': '!@#$%^&*',                     # symbols
    }
    
    print("\n📋 COMMON PASSWORD MASKS TO TEST:")
    for mask, description in masks:
        print(f"   {mask:15} - {description}")
    
    print("\n🔍 Testing against your password database...")
    
    # Load target hashes
    try:
        with open("data/hashes.txt", 'r') as f:
            hash_data = {}
            for line in f:
                line = line.strip()
                if ':' in line:
                    h, p = line.split(':', 1)
                    hash_data[h.lower()] = p
    except FileNotFoundError:
        print("❌ data/hashes.txt not found")
        return
    
    print(f"📊 Target: {len(hash_data)} hashes")
    
    cracked = []
    
    for mask, description in masks:
        print(f"\nTesting mask: {mask} ({description})")
        
        # Generate all combinations for this mask
        # This is simplified - real implementation would be more complex
        mask_possibilities = 1
        for char in mask:
            if char == '?':
                continue
            if char + '?' in char_sets:
                mask_possibilities *= len(char_sets[char + '?'])
        
        print(f"   Possibilities: {mask_possibilities:,}")
        
        # Simplified test: check if any password matches the pattern
        # In real attack, you'd generate all combinations
        for password in hash_data.values():
            # Check if password matches mask pattern
            matches = True
            if len(password) != len(mask):
                continue
            
            for i, (p_char, m_char) in enumerate(zip(password, mask)):
                if m_char == '?':
                    next_char = mask[i+1] if i+1 < len(mask) else ''
                    if next_char == 'l' and not p_char.islower():
                        matches = False
                        break
                    elif next_char == 'u' and not p_char.isupper():
                        matches = False
                        break
                    elif next_char == 'd' and not p_char.isdigit():
                        matches = False
                        break
                    elif next_char == 's' and p_char.isalnum():
                        matches = False
                        break
            
            if matches:
                # Check hash
                h = hashlib.md5(password.encode()).hexdigest()
                if h in hash_data:
                    cracked.append((mask, password, hash_data[h]))
                    print(f"     ✅ Pattern match: '{password}'")
    
    print("\n" + "=" * 70)
    print("📊 MASK ATTACK RESULTS:")
    
    if cracked:
        print(f"Found {len(cracked)} passwords matching common patterns:")
        for mask, found, original in cracked:
            print(f"   Mask {mask}: '{found}' (original: '{original}')")
    else:
        print("No passwords matched the common mask patterns tested")
        print("This is GOOD - it means passwords don't follow predictable patterns")
    
    print("\n💡 INSIGHT:")
    print("Mask attacks are smarter than brute force")
    print("They test likely patterns first, saving time")
    print("Avoiding common patterns improves security significantly")

if __name__ == "__main__":
    mask_attack_simulation()
