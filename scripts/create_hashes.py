#!/usr/bin/env python3
"""
Create password hashes for educational testing
WARNING: MD5 is cryptographically broken - Educational use only!
"""
import hashlib
import os

def create_hashes(password_file="data/passwords.txt", hash_file="data/hashes.txt"):
    """Create MD5 hashes of passwords for testing"""
    
    if not os.path.exists(password_file):
        print(f"❌ ERROR: Password file not found: {password_file}")
        print("   Run: python3 scripts/generate_passwords.py first")
        return
    
    print("=" * 60)
    print("🔗 CREATING PASSWORD HASHES (EDUCATIONAL USE ONLY)")
    print("=" * 60)
    print("⚠️  WARNING: MD5 is cryptographically broken!")
    print("⚠️  For educational/testing purposes only!")
    print("⚠️  Never use MD5 in production systems!\n")
    
    # Read passwords
    with open(password_file, 'r') as f:
        passwords = [line.strip() for line in f if line.strip()]
    
    print(f"📊 Processing {len(passwords)} passwords...")
    
    # Create hashes
    hash_count = 0
    with open(hash_file, 'w') as hf:
        for password in passwords:
            # Create MD5 hash
            md5_hash = hashlib.md5(password.encode()).hexdigest()
            
            # Write in format: hash:password
            hf.write(f"{md5_hash}:{password}\n")
            hash_count += 1
    
    print(f"\n✅ Successfully created {hash_count} hashes")
    print(f"📁 Hash file: {hash_file}")
    print(f"📁 Password file: {password_file}")
    
    print("\n" + "=" * 60)
    print("EDUCATIONAL NOTES:")
    print("1. MD5 hashes are for testing/learning only")
    print("2. Real systems should use bcrypt, Argon2, or PBKDF2")
    print("3. Always add salt to password hashes")
    print("4. Use key derivation functions for password storage")
    print("=" * 60)

if __name__ == "__main__":
    create_hashes()
