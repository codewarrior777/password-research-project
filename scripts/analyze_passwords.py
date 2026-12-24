#!/usr/bin/env python3
"""
Password Strength Analyzer
Cybersecurity research project - Educational use only
"""
import re
import os
from collections import Counter
from datetime import datetime

def analyze_passwords(input_file="data/passwords.txt"):
    """Analyze password characteristics and strength"""
    
    if not os.path.exists(input_file):
        print(f"❌ ERROR: File not found: {input_file}")
        print("   Run first: python3 scripts/generate_passwords.py")
        return
    
    print("=" * 70)
    print("🔍 PASSWORD STRENGTH ANALYZER")
    print("=" * 70)
    
    # Read passwords
    with open(input_file, 'r', encoding='utf-8') as f:
        passwords = [line.strip() for line in f if line.strip()]
    
    total = len(passwords)
    print(f"📊 PASSWORDS ANALYZED: {total}\n")
    
    # Length analysis
    lengths = [len(pwd) for pwd in passwords]
    
    print("1. 📏 LENGTH ANALYSIS")
    print("   " + "-" * 50)
    print(f"   • Average: {sum(lengths)/total:.1f} characters")
    print(f"   • Minimum: {min(lengths)} characters")
    print(f"   • Maximum: {max(lengths)} characters")
    print(f"   • Median: {sorted(lengths)[total//2]} characters")
    
    # Length distribution
    length_dist = Counter(lengths)
    print(f"\n   📈 Length distribution:")
    for length in sorted(length_dist.keys()):
        count = length_dist[length]
        percentage = (count / total) * 100
        bar = "█" * int(percentage / 2)
        print(f"     {length:2d} chars: {count:4d} ({percentage:5.1f}%) {bar}")
    
    # Character composition analysis
    print("\n2. 🎨 CHARACTER COMPOSITION")
    print("   " + "-" * 50)
    
    categories = {
        "Has uppercase": lambda p: any(c.isupper() for c in p),
        "Has lowercase": lambda p: any(c.islower() for c in p),
        "Has digits": lambda p: any(c.isdigit() for c in p),
        "Has symbols": lambda p: any(not c.isalnum() for c in p),
        "Digits only": lambda p: p.isdigit(),
        "Letters only": lambda p: p.isalpha(),
        "Mixed case": lambda p: any(c.islower() for c in p) and any(c.isupper() for c in p),
        "ALL 4 TYPES": lambda p: (any(c.islower() for c in p) and
                                any(c.isupper() for c in p) and
                                any(c.isdigit() for c in p) and
                                any(not c.isalnum() for c in p))
    }
    
    results = {}
    for name, test in categories.items():
        count = sum(1 for pwd in passwords if test(pwd))
        percentage = (count / total) * 100
        results[name] = (count, percentage)
        
        # Icons based on percentage
        if "ALL 4 TYPES" in name:
            icon = "✅" if percentage > 20 else "⚠️ " if percentage > 5 else "❌"
        elif "Digits only" in name or "Letters only" in name:
            icon = "❌" if percentage > 30 else "⚠️ " if percentage > 10 else "✅"
        else:
            icon = "✅" if percentage > 50 else "⚠️ " if percentage > 20 else "❌"
        
        print(f"   {icon} {name:<20}: {count:4d} ({percentage:5.1f}%)")
    
    # Common weak patterns
    print("\n3. ⚠️  WEAK PATTERNS DETECTED")
    print("   " + "-" * 50)
    
    weak_patterns = {
        "Ends with '123'": r'123$',
        "Starts with '123'": r'^123',
        "Contains 'pass'": r'pass',
        "Contains 'admin'": r'admin',
        "Contains 'qwerty'": r'qwerty',
        "Contains current year": r'(2023|2024|2025)',
        "Only 4-6 characters": r'^.{4,6}$',
        "Common word + numbers": r'^[a-zA-Z]+\d+$',
        "Number sequence": r'^(123|456|789|012|987|654|321)',
        "Keyboard adjacent": r'(qwerty|asdfgh|zxcvbn|poiuyt)',
    }
    
    for pattern_name, regex in weak_patterns.items():
        count = sum(1 for pwd in passwords if re.search(regex, pwd, re.IGNORECASE))
        if count > 0:
            percentage = (count / total) * 100
            alert = "🚨 HIGH RISK" if percentage > 30 else "⚠️  Medium risk" if percentage > 10 else ""
            print(f"   🔍 {pattern_name:<25}: {count:3d} ({percentage:5.1f}%) {alert}")
    
    # Most common passwords
    print("\n4. 📊 TOP 15 MOST COMMON PASSWORDS")
    print("   " + "-" * 50)
    
    counter = Counter(passwords)
    common = counter.most_common(15)
    
    for i, (pwd, count) in enumerate(common, 1):
        percentage = (count / total) * 100
        risk = "🚨" if percentage > 5 else "⚠️ " if percentage > 1 else ""
        print(f"   {i:2d}. '{pwd:<20}' : {count:3d} times ({percentage:5.1f}%) {risk}")
    
    # Strength evaluation
    print("\n5. 🛡️  STRENGTH EVALUATION")
    print("   " + "-" * 50)
    
    def calculate_strength(password):
        """Calculate strength score (0-6)"""
        score = 0
        if len(password) >= 8: score += 1
        if len(password) >= 12: score += 1
        if any(c.islower() for c in password): score += 1
        if any(c.isupper() for c in password): score += 1
        if any(c.isdigit() for c in password): score += 1
        if any(not c.isalnum() for c in password): score += 1
        return score
    
    strengths = [calculate_strength(pwd) for pwd in passwords]
    strength_counts = Counter(strengths)
    
    print("   Strength Score (0-6, higher is better):")
    for score in range(7):
        count = strength_counts.get(score, 0)
        percentage = (count / total) * 100
        
        if score <= 2:
            rating = "❌ Very Weak"
        elif score <= 3:
            rating = "⚠️  Weak"
        elif score <= 4:
            rating = "⚠️  Moderate"
        elif score <= 5:
            rating = "✅ Strong"
        else:
            rating = "✅ Very Strong"
        
        bar = "█" * int(percentage / 3)
        print(f"     Score {score}: {count:3d} ({percentage:5.1f}%) {bar} {rating}")
    
    # Generate report
    print("\n" + "=" * 70)
    print("💡 SECURITY RECOMMENDATIONS")
    print("=" * 70)
    print("1. Use passwords with 12+ characters")
    print("2. Mix uppercase, lowercase, numbers, and symbols")
    print("3. Avoid dictionary words and sequential patterns")
    print("4. Use a password manager for unique passwords per site")
    print("5. Enable multi-factor authentication where available")
    print("6. Regularly update passwords (every 90 days)")
    print("7. Never reuse passwords across different sites")
    print("8. Consider using passphrases instead of passwords")
    print("=" * 70)
    
    # Save results to file
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    results_file = f"results/analysis_{timestamp}.txt"
    os.makedirs("results", exist_ok=True)
    
    with open(results_file, 'w') as rf:
        rf.write(f"Password Analysis Report\n")
        rf.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        rf.write(f"Passwords analyzed: {total}\n\n")
        
        rf.write("SUMMARY STATISTICS:\n")
        rf.write(f"Average length: {sum(lengths)/total:.1f}\n")
        rf.write(f"Min length: {min(lengths)}\n")
        rf.write(f"Max length: {max(lengths)}\n\n")
        
        rf.write("STRENGTH DISTRIBUTION:\n")
        for score in range(7):
            count = strength_counts.get(score, 0)
            percentage = (count / total) * 100
            rf.write(f"Score {score}: {count} ({percentage:.1f}%)\n")
        
        rf.write(f"\nWEAKEST PASSWORDS (Top 10):\n")
        for i, (pwd, count) in enumerate(counter.most_common(10), 1):
            rf.write(f"{i}. {pwd} (appears {count} times)\n")
    
    print(f"\n📁 Analysis saved to: {results_file}")
    print(f"📊 Full report available in: {results_file}")

if __name__ == "__main__":
    analyze_passwords()
