#!/usr/bin/env python3
"""
Analyze cracking test results
"""
print("=" * 70)
print("📊 DETAILED CRACKING RESULTS ANALYSIS")
print("=" * 70)

# Statistics from your test
total_passwords = 797
cracked = 22
success_rate = (cracked / total_passwords) * 100

print(f"\n📈 BASIC STATISTICS:")
print(f"   • Total passwords: {total_passwords}")
print(f"   • Cracked: {cracked}")
print(f"   • Success rate: {success_rate:.2f}%")
print(f"   • Still secure: {total_passwords - cracked}")

print(f"\n🔍 PATTERN ANALYSIS OF CRACKED PASSWORDS:")
cracked_list = [
    'password', '123456', '12345678', '1234', '12345',
    'qwerty', 'abc123', 'admin', 'admin123', 'welcome',
    'letmein', 'monkey', 'dragon', 'baseball', 'football',
    'sunshine', 'iloveyou', 'princess', 'superman', 'trustno1',
    'hello', 'master'
]

# Categorize cracked passwords
categories = {
    "Numeric sequences": ['123456', '12345678', '1234', '12345'],
    "Common words": ['password', 'admin', 'welcome', 'letmein', 'monkey', 
                     'dragon', 'baseball', 'football', 'sunshine', 'iloveyou',
                     'princess', 'superman', 'hello', 'master'],
    "Keyboard patterns": ['qwerty'],
    "Word + number": ['abc123', 'admin123', 'trustno1']
}

print("\n   By category:")
for category, passwords in categories.items():
    for pwd in passwords:
        if pwd in cracked_list:
            print(f"     • {pwd} → {category}")

# Length analysis
lengths = [len(pwd) for pwd in cracked_list]
print(f"\n   Length analysis:")
print(f"     • Average length: {sum(lengths)/len(lengths):.1f} chars")
print(f"     • Shortest: {min(lengths)} chars ('{cracked_list[lengths.index(min(lengths))]}')")
print(f"     • Longest: {max(lengths)} chars ('{cracked_list[lengths.index(max(lengths))]}')")

# Character composition
print(f"\n   Character composition:")
all_digits = [p for p in cracked_list if p.isdigit()]
all_alpha = [p for p in cracked_list if p.isalpha()]
has_digits = [p for p in cracked_list if any(c.isdigit() for c in p)]

print(f"     • All digits: {len(all_digits)} passwords")
print(f"     • All letters: {len(all_alpha)} passwords")
print(f"     • Mixed letters/digits: {len(has_digits) - len(all_digits)} passwords")

print(f"\n💡 SECURITY INSIGHTS:")
print(f"1. The {cracked} cracked passwords were ALL in the basic wordlist")
print(f"2. Success rate of 2.76% with only 27 words shows weak passwords are common")
print(f"3. Most cracked passwords are:")
print(f"   a) Very short (4-8 characters)")
print(f"   b) Common dictionary words")
print(f"   c) Simple numeric sequences")
print(f"   d) No special characters")

print(f"\n🎯 WHAT THIS MEANS FOR SECURITY:")
print(f"• Dictionary attacks are highly effective against weak passwords")
print(f"• A larger wordlist (like rockyou.txt with 14M words) would crack more")
print(f"• Password complexity is essential for security")
print(f"• The 97.24% that weren't cracked were likely more complex/random")

print(f"\n🔐 RECOMMENDATIONS BASED ON FINDINGS:")
print(f"1. NEVER use passwords from common wordlists")
print(f"2. Minimum 12 characters for passwords")
print(f"3. Use password managers to generate/store unique passwords")
print(f"4. Enable multi-factor authentication")
print(f"5. Regular password audits and updates")

print(f"\n📊 FOR YOUR RESEARCH REPORT:")
print(f"• Attack type: Dictionary attack")
print(f"• Wordlist size: 27 words")
print(f"• Cracked: 22/797 (2.76%)")
print(f"• Tools used: Python MD5 hash comparison")
print(f"• Key finding: Simple passwords are vulnerable to basic attacks")

print("=" * 70)
