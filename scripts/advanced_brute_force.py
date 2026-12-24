#!/usr/bin/env python3
"""
Advanced Brute Force Analysis
Shows how different character sets affect security
"""
import string
import math

def analyze_brute_force_complexity():
    print("=" * 70)
    print("🎲 BRUTE FORCE COMPLEXITY ANALYSIS")
    print("=" * 70)
    
    # Different character sets
    char_sets = {
        "Only digits (0-9)": string.digits,
        "Lowercase letters (a-z)": string.ascii_lowercase,
        "Lowercase + digits": string.ascii_lowercase + string.digits,
        "All letters (a-zA-Z)": string.ascii_letters,
        "All letters + digits": string.ascii_letters + string.digits,
        "Full set (a-zA-Z0-9 + symbols)": string.ascii_letters + string.digits + "!@#$%^&*"
    }
    
    print("\n📊 CHARACTER SET ANALYSIS:")
    for name, charset in char_sets.items():
        print(f"\n🔤 {name}:")
        print(f"   Characters: {len(charset)}")
        print(f"   Sample: {charset[:30]}...")
    
    print("\n" + "=" * 70)
    print("🧮 POSSIBILITIES CALCULATION:")
    print("(How many passwords are possible with given length)")
    
    # Calculate possibilities for different lengths
    lengths = [4, 6, 8, 10, 12]
    
    print("\n" + "Length | " + " | ".join(char_sets.keys()))
    print("-" * 100)
    
    for length in lengths:
        row = f"{length:6d} | "
        for name, charset in char_sets.items():
            possibilities = len(charset) ** length
            if possibilities > 10**12:  # Trillions
                display = f"{possibilities/10**12:.1f}T"
            elif possibilities > 10**9:   # Billions
                display = f"{possibilities/10**9:.1f}B"
            elif possibilities > 10**6:   # Millions
                display = f"{possibilities/10**6:.1f}M"
            elif possibilities > 10**3:   # Thousands
                display = f"{possibilities/10**3:.1f}K"
            else:
                display = str(possibilities)
            row += f"{display:>15} | "
        print(row)
    
    print("\n" + "=" * 70)
    print("⏱️  TIME TO CRACK ESTIMATION")
    print("(Assuming 1 billion attempts per second - very fast attacker)")
    
    attempts_per_second = 1_000_000_000  # 1 billion
    
    print(f"\nAttacker speed: {attempts_per_second:,} attempts/second")
    print("-" * 70)
    
    # Example: 8-character password with different charsets
    print("\nExample - 8 character password:")
    for name, charset in char_sets.items():
        total = len(charset) ** 8
        seconds = total / attempts_per_second
        
        # Convert to readable time
        if seconds < 60:
            time_str = f"{seconds:.2f} seconds"
        elif seconds < 3600:
            time_str = f"{seconds/60:.2f} minutes"
        elif seconds < 86400:
            time_str = f"{seconds/3600:.2f} hours"
        elif seconds < 31536000:
            time_str = f"{seconds/86400:.2f} days"
        else:
            time_str = f"{seconds/31536000:.2f} years"
        
        print(f"  {name:30}: {time_str}")
    
    print("\n" + "=" * 70)
    print("💡 SECURITY RECOMMENDATIONS:")
    print("1. Use AT LEAST 12 characters")
    print("2. Use full character set (upper, lower, numbers, symbols)")
    print(f"3. A 12-char full-set password has {(len(string.ascii_letters + string.digits + '!@#$%^&*'))**12:.2e} possibilities")
    print("4. That's effectively uncrackable by brute force")
    print("=" * 70)
    
    # Generate sample secure password
    import random
    full_set = string.ascii_letters + string.digits + "!@#$%^&*"
    secure_password = ''.join(random.choice(full_set) for _ in range(16))
    
    print(f"\n🎯 Example secure password (16 chars): {secure_password}")
    print(f"   Possibilities: {len(full_set)**16:.2e}")
    print(f"   Time to crack at 1B/sec: {(len(full_set)**16)/attempts_per_second/31536000:.2e} years")

if __name__ == "__main__":
    analyze_brute_force_complexity()
