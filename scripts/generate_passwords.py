#!/usr/bin/env python3
"""
Synthetic Password Generator for Research
Educational use only - No real data
"""
import random
import string
import os
from datetime import datetime

def generate_passwords(output_file="data/passwords.txt", count=1000):
    """Generate synthetic test passwords"""
    
    # Create directory if it doesn't exist
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    print("=" * 60)
    print("🔐 SYNTHETIC PASSWORD GENERATOR")
    print("=" * 60)
    
    # Common (weak) passwords
    common_passwords = [
        # Top 10 most common
        "123456", "password", "12345678", "qwerty", "123456789",
        "12345", "1234", "111111", "1234567", "dragon",
        
        # Other common ones
        "password123", "admin123", "letmein", "welcome", "monkey",
        "baseball", "football", "sunshine", "iloveyou", "princess",
        "admin", "welcome", "1234", "superman", "trustno1",
        "master", "hello", "qwerty123", "abc123", "111111",
        
        # Common patterns
        "user123", "test123", "guest123", "admin2024", "password2024",
        "Summer2024", "Winter2023", "Spring2024", "Autumn2023",
        "P@ssw0rd", "P@ssword123", "Admin@123", "Welcome@123"
    ]
    
    # Stronger password patterns
    strong_patterns = [
        "MySecureP@ss1", "Str0ngP@ssw0rd!", "C0mpl3xP@ss#2024",
        "S3cur1tyP@ss!", "P@ssw0rdM@n@g3r", "V3ryS3cur3P@ss!",
        "M1x3dCh@r@ct3rs!", "S3cur1ty!2024", "P@ss!123456",
        "N3v3rGu3ssTh1s!", "R@nd0mP@ss2024"
    ]
    
    print(f"📊 Generating {count} synthetic passwords...")
    print(f"📁 Output file: {output_file}")
    
    with open(output_file, "w") as f:
        # Write common passwords
        for pwd in common_passwords:
            f.write(pwd + "\n")
        
        # Write strong patterns
        for pwd in strong_patterns:
            f.write(pwd + "\n")
        
        # Generate random passwords
        random_needed = count - len(common_passwords) - len(strong_patterns)
        print(f"🔢 Generating {random_needed} random passwords...")
        
        for i in range(random_needed):
            # Variable length
            length = random.randint(6, 20)
            
            # Determine password type
            pwd_type = random.random()
            
            if pwd_type < 0.2:  # 20% letters only
                chars = string.ascii_letters
                if random.random() < 0.5:  # 50% of these lowercase only
                    chars = string.ascii_lowercase
            elif pwd_type < 0.5:  # 30% letters and numbers
                chars = string.ascii_letters + string.digits
            elif pwd_type < 0.7:  # 20% numbers only
                chars = string.digits
                length = random.randint(4, 10)
            elif pwd_type < 0.9:  # 20% with basic symbols
                chars = string.ascii_letters + string.digits + "!@#$%&*"
            else:  # 10% complex
                chars = string.ascii_letters + string.digits + "!@#$%^&*()_+-=[]{}|;:,.<>?"
            
            # Generate password
            password = ''.join(random.choice(chars) for _ in range(length))
            f.write(password + "\n")
            
            # Show progress every 100
            if i % 100 == 0 and i > 0:
                print(f"   Progress: {i}/{random_needed}")
    
    # Verification and statistics
    if os.path.exists(output_file):
        with open(output_file, 'r') as f:
            lines = f.readlines()
        
        print("\n" + "=" * 60)
        print("✅ GENERATION COMPLETE")
        print("=" * 60)
        print(f"📈 Statistics:")
        print(f"   • Total passwords: {len(lines)}")
        print(f"   • File size: {os.path.getsize(output_file)} bytes")
        print(f"   • Full path: {os.path.abspath(output_file)}")
        
        # Password sample
        print(f"\n📋 Sample (first 10):")
        with open(output_file, 'r') as f:
            for i in range(min(10, len(lines))):
                print(f"   {i+1:2d}. {f.readline().strip()}")
        
        # Save metadata
        with open("data/metadata.txt", "w") as meta:
            meta.write(f"""DATASET METADATA
===================
Generation date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Total passwords: {len(lines)}
Common passwords: {len(common_passwords)}
Strong patterns: {len(strong_patterns)}
Random passwords: {random_needed}
Purpose: Educational research
Last updated: {datetime.now().strftime('%Y-%m-%d')}
""")
        
        print(f"\n📝 Metadata saved to: data/metadata.txt")
    else:
        print("\n❌ ERROR: Could not create file")

if __name__ == "__main__":
    generate_passwords(count=800)
