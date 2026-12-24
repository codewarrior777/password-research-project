#!/usr/bin/env python3
"""
Brute Force Attack Simulation
EDUCATIONAL USE ONLY - Shows how brute force works
"""
import hashlib
import itertools
import string
import sys
from datetime import datetime

def brute_force_attack(max_length=4, hash_file="data/hashes.txt"):
    """
    Simulate brute force attack up to specified length
    WARNING: Only for short lengths due to exponential growth
    """
    print("=" * 70)
    print("🔨 BRUTE FORCE ATTACK SIMULATION")
    print("=" * 70)
    print("EDUCATIONAL PURPOSE ONLY - Shows password vulnerability")
    print(f"WARNING: Testing up to {max_length} characters only")
    print("Real brute force attacks test MUCH longer passwords")
    print("=" * 70)
    
    # Load target hashes
    try:
        with open(hash_file, 'r') as f:
            hash_lines = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"❌ Error: {hash_file} not found")
        return
    
    # Parse hashes
    target_hashes = {}
    for line in hash_lines:
        if ':' in line:
            h, p = line.split(':', 1)
            target_hashes[h.lower()] = p
    
    print(f"📊 Target: {len(target_hashes)} hashes")
    print(f"🔢 Max length to test: {max_length} characters")
    
    # Character set to use
    charset = string.ascii_lowercase + string.digits  # a-z + 0-9
    print(f"🔤 Character set: {len(charset)} characters ({charset[:20]}...)")
    
    # Calculate total combinations (for educational context)
    total_combinations = sum(len(charset)**i for i in range(1, max_length + 1))
    print(f"🧮 Total combinations to test: {total_combinations:,}")
    print("   (This grows exponentially with length!)")
    
    print("\n" + "🔍 Starting brute force simulation...")
    print("-" * 50)
    
    start_time = datetime.now()
    tested = 0
    cracked = []
    
    # Try all combinations up to max_length
    for length in range(1, max_length + 1):
        print(f"   Testing length {length}...")
        
        # Generate all combinations of this length
        for combo in itertools.product(charset, repeat=length):
            password = ''.join(combo)
            tested += 1
            
            # Calculate hash
            password_hash = hashlib.md5(password.encode()).hexdigest()
            
            # Check if matches any target
            if password_hash in target_hashes:
                original = target_hashes[password_hash]
                cracked.append((password, original))
                print(f"     ✅ CRACKED: '{password}' -> '{original}'")
                
                # Remove to avoid duplicates
                del target_hashes[password_hash]
            
            # Show progress every 1000 attempts
            if tested % 1000 == 0:
                elapsed = (datetime.now() - start_time).total_seconds()
                rate = tested / elapsed if elapsed > 0 else 0
                print(f"       Progress: {tested:,} tested ({rate:.0f}/sec)")
    
    elapsed = datetime.now() - start_time
    elapsed_seconds = elapsed.total_seconds()
    
    print("-" * 50)
    print("\n📊 BRUTE FORCE RESULTS:")
    print(f"   Time elapsed: {elapsed_seconds:.2f} seconds")
    print(f"   Passwords tested: {tested:,}")
    print(f"   Testing rate: {tested/elapsed_seconds if elapsed_seconds > 0 else 0:.0f} passwords/second")
    print(f"   Hashes cracked: {len(cracked)}")
    
    if cracked:
        print(f"\n🔓 CRACKED PASSWORDS:")
        for i, (found, original) in enumerate(cracked, 1):
            print(f"   {i:2d}. Brute force found: '{found}' (original: '{original}')")
    else:
        print(f"\n💡 No passwords cracked with brute force up to {max_length} chars")
        print("   This demonstrates why length matters in password security!")
    
    # Educational insights
    print("\n" + "=" * 70)
    print("💡 EDUCATIONAL INSIGHTS:")
    print("1. Brute force tries EVERY possible combination")
    print(f"2. With {len(charset)} characters, combinations grow exponentially:")
    print(f"   • 1 char: {len(charset)} possibilities")
    print(f"   • 2 chars: {len(charset)**2:,} possibilities")
    print(f"   • 3 chars: {len(charset)**3:,} possibilities")
    print(f"   • 4 chars: {len(charset)**4:,} possibilities")
    print(f"   • 5 chars: {len(charset)**5:,} possibilities")
    print(f"   • 6 chars: {len(charset)**6:,} possibilities")
    print("\n3. A 6-character password has {len(charset)**6:,} possibilities")
    print("4. A 12-character password has {len(charset)**12:,} possibilities")
    print("5. Adding uppercase/symbols increases possibilities exponentially")
    print("\n🎯 KEY TAKEAWAY: Longer passwords make brute force impractical!")
    print("=" * 70)

if __name__ == "__main__":
    # Safety limit: only test up to 4 chars for demonstration
    # Increasing this will take exponentially longer!
    brute_force_attack(max_length=4)
