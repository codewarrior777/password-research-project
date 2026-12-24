#!/usr/bin/env python3
"""
John the Ripper Simulation & Analysis
Educational purposes only
"""
import subprocess
import os
import sys

def simulate_john_attack():
    print("=" * 70)
    print("🔓 JOHN THE RIPPER SIMULATION")
    print("=" * 70)
    print("Educational use only - Shows password cracking concepts\n")
    
    # Check if we can run real John or just simulate
    john_available = False
    try:
        result = subprocess.run(["john", "--version"], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            john_available = True
            print("✅ Real John the Ripper detected")
            print(f"   Version: {result.stdout.strip()}")
        else:
            print("⚠️ John available but not working properly")
    except FileNotFoundError:
        print("ℹ️ John the Ripper not installed - Running simulation mode")
    
    # Prepare data for testing
    print("\n📊 PREPARING TEST DATA:")
    
    # Create a test file in John format
    with open("data/john_test.txt", "w") as f:
        # Get first 20 passwords from our data
        with open("data/hashes.txt", "r") as hash_file:
            for i, line in enumerate(hash_file):
                if i >= 20:
                    break
                if ':' in line:
                    hash_val, password = line.strip().split(':', 1)
                    # John format: hash:password (for testing)
                    f.write(f"{hash_val}:{password}\n")
    
    print(f"   Created test file: data/john_test.txt")
    print(f"   Test entries: 20 hash:password pairs")
    
    if john_available:
        print("\n🔍 RUNNING JOHN THE RIPPER TESTS:")
        print("-" * 40)
        
        # Test 1: Show formats
        print("\n1. Available hash formats:")
        subprocess.run(["john", "--list=formats"], capture_output=False)
        
        # Test 2: Simple wordlist attack
        print("\n2. Wordlist attack simulation:")
        print("   Command: john --wordlist=wordlists/basic_wordlist.txt data/john_test.txt")
        
        # Actually run it if you want (commented for safety)
        # result = subprocess.run([
        #     "john", "--wordlist=wordlists/basic_wordlist.txt",
        #     "data/john_test.txt", "--format=raw-md5"
        # ], capture_output=True, text=True)
        
        print("\n3. John's attack modes:")
        print("   • Single crack: Uses login names, GECOS info")
        print("   • Wordlist: Dictionary attacks")
        print("   • Incremental: Brute force all combinations")
        print("   • External: Custom attack modes")
        
        # Show cracked passwords
        print("\n4. To show cracked passwords:")
        print("   Command: john --show data/john_test.txt")
    
    else:
        print("\n🔍 JOHN THE RIPPER SIMULATION MODE:")
        print("-" * 40)
        
        # Simulate what John would do
        print("\nWhat John the Ripper would do:")
        
        print("\n1. SINGLE CRACK MODE:")
        print("   • Uses usernames and GECOS field info")
        print("   • Tries variations: john → john123, john!, JOHn")
        print("   • Example: user 'admin' → tries 'admin', 'Admin', 'ADMIN123'")
        
        print("\n2. WORDLIST MODE:")
        with open("wordlists/basic_wordlist.txt", "r") as f:
            wordlist = [line.strip() for line in f]
        
        print(f"   • Would test {len(wordlist)} words from wordlist")
        print("   • Common hits: password, 123456, admin, qwerty")
        
        print("\n3. INCREMENTAL MODE (Brute force):")
        print("   • Tries all character combinations")
        print("   • Configurable character sets and lengths")
        print("   • Can be tuned for performance")
        
        print("\n4. RULES MODE:")
        print("   • Applies transformation rules to words")
        print("   • Examples:")
        print("     - password → p@ssw0rd, PASSWORD, Password123")
        print("     - hello → hello123, Hello!, h3ll0")
    
    print("\n" + "=" * 70)
    print("🎯 JOHN THE RIPPER KEY FEATURES:")
    print("-" * 70)
    print("1. Multi-mode attacks (single, wordlist, incremental)")
    print("2. Rule-based password mutation")
    print("3. Supports 300+ hash types")
    print("4. Highly configurable and extensible")
    print("5. Community wordlists and rules")
    
    print("\n💡 EDUCATIONAL VALUE:")
    print("John demonstrates how attackers combine different techniques:")
    print("1. Start with easy targets (single crack)")
    print("2. Try common passwords (wordlist)")
    print("3. Apply smart variations (rules)")
    print("4. Finally brute force (incremental)")
    
    print("\n🔐 DEFENSE AGAINST JOHN-LIKE ATTACKS:")
    print("1. Use long, complex passwords (12+ chars)")
    print("2. Don't use personal info in passwords")
    print("3. Avoid dictionary words")
    print("4. Use unique passwords per site")
    print("5. Enable account lockouts")
    
    print("\n" + "=" * 70)
    
    # Cleanup
    if os.path.exists("data/john_test.txt"):
        os.remove("data/john_test.txt")

if __name__ == "__main__":
    simulate_john_attack()
