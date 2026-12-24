#!/usr/bin/env python3
"""
JACK THE RIPPER - Advanced Password Attack Simulation
Educational tool demonstrating intelligent password cracking techniques
"""
import hashlib
import re
from collections import Counter
import itertools

class JackTheRipper:
    def __init__(self):
        self.name = "🔪 Jack the Ripper - Intelligent Password Cracker"
        self.version = "1.0"
        self.rules = self.load_rules()
        
    def load_rules(self):
        """Load intelligent cracking rules"""
        return {
            'case_variations': [
                lambda w: w,
                lambda w: w.title(),
                lambda w: w.upper(),
                lambda w: w.lower(),
                lambda w: w[0].upper() + w[1:].lower() if w else w,
            ],
            'leet_speak': [
                ('a', '4'), ('e', '3'), ('i', '1'), ('o', '0'),
                ('s', '5'), ('t', '7'), ('b', '8'), ('g', '9')
            ],
            'common_suffixes': ['123', '1234', '12345', '!', '@', '#', '$', '%', '1', '12'],
            'common_prefixes': ['', 'my', 'the', 'super', 'admin', 'user'],
            'year_suffixes': ['2024', '2023', '2022', '2021', '2020', '2019', '2025'],
            'season_suffixes': ['spring', 'summer', 'fall', 'winter', 'autumn'],
            'special_patterns': [
                ('password', 'p@ssw0rd'),
                ('admin', '@dmin'),
                ('love', 'l0ve'),
                ('hello', 'h3ll0'),
                ('test', 't3st')
            ]
        }
    
    def generate_variations(self, base_word):
        """Generate intelligent password variations"""
        variations = set()
        
        # Add base word
        variations.add(base_word)
        
        # Case variations
        for case_rule in self.rules['case_variations']:
            variations.add(case_rule(base_word))
        
        # Leet speak variations
        for char, replacement in self.rules['leet_speak']:
            if char in base_word.lower():
                leet_word = base_word.lower().replace(char, replacement)
                variations.add(leet_word)
                variations.add(leet_word.title())
                variations.add(leet_word.upper())
        
        # Add suffixes
        for suffix in self.rules['common_suffixes']:
            variations.add(base_word + suffix)
            variations.add(base_word.title() + suffix)
        
        # Add year suffixes
        for year in self.rules['year_suffixes']:
            variations.add(base_word + year)
            variations.add(base_word + year[2:])  # Short year
        
        # Special pattern replacements
        for pattern, replacement in self.rules['special_patterns']:
            if pattern in base_word.lower():
                variations.add(base_word.lower().replace(pattern, replacement))
        
        # Capitalize and add seasons
        for season in self.rules['season_suffixes']:
            variations.add(base_word + season.title())
        
        return list(variations)
    
    def load_wordlist(self, filename="wordlists/basic_wordlist.txt"):
        """Load and expand wordlist with variations"""
        try:
            with open(filename, 'r') as f:
                base_words = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            print(f"❌ Wordlist not found: {filename}")
            print("   Using built-in basic wordlist")
            base_words = ['password', 'admin', 'welcome', 'test', 'user']
        
        print(f"📚 Base wordlist: {len(base_words)} words")
        
        # Generate intelligent variations
        all_words = set()
        for word in base_words:
            all_words.add(word)
            variations = self.generate_variations(word)
            all_words.update(variations)
        
        print(f"🔀 With variations: {len(all_words)} total possibilities")
        return list(all_words)
    
    def analyze_password_patterns(self, password_file="data/passwords.txt"):
        """Analyze password patterns for intelligent attacks"""
        try:
            with open(password_file, 'r') as f:
                passwords = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            print(f"❌ Password file not found: {password_file}")
            return {}
        
        print(f"🔍 Analyzing {len(passwords)} passwords for patterns...")
        
        patterns = {
            'length_dist': Counter(),
            'starts_with': Counter(),
            'ends_with': Counter(),
            'contains': Counter(),
            'character_types': Counter()
        }
        
        for pwd in passwords:
            # Length distribution
            patterns['length_dist'][len(pwd)] += 1
            
            # Starting patterns (first 3 chars)
            if len(pwd) >= 3:
                patterns['starts_with'][pwd[:3]] += 1
            
            # Ending patterns (last 3 chars)
            if len(pwd) >= 3:
                patterns['ends_with'][pwd[-3:]] += 1
            
            # Common substrings
            common_subs = ['123', 'pass', 'admin', 'user', 'test', 'qwerty']
            for sub in common_subs:
                if sub in pwd.lower():
                    patterns['contains'][sub] += 1
            
            # Character type patterns
            if pwd.isdigit():
                patterns['character_types']['digits_only'] += 1
            elif pwd.isalpha():
                if pwd.islower():
                    patterns['character_types']['lowercase_only'] += 1
                elif pwd.isupper():
                    patterns['character_types']['uppercase_only'] += 1
                else:
                    patterns['character_types']['mixed_case'] += 1
            elif any(c.isdigit() for c in pwd) and any(c.isalpha() for c in pwd):
                patterns['character_types']['letters_digits'] += 1
        
        return patterns
    
    def run_intelligent_attack(self):
        """Run Jack the Ripper intelligent attack simulation"""
        print("=" * 80)
        print(f"🔪 {self.name} v{self.version}")
        print("=" * 80)
        print("Intelligent Password Attack Simulation")
        print("Combines: Dictionary + Rules + Pattern Analysis + Intelligence\n")
        
        # Load and analyze target data
        print("📊 LOADING AND ANALYZING DATA")
        print("-" * 40)
        
        # Load hashes
        try:
            with open("data/hashes.txt", 'r') as f:
                hash_data = {}
                for line in f:
                    line = line.strip()
                    if ':' in line:
                        h, p = line.split(':', 1)
                        hash_data[h.lower()] = p
        except FileNotFoundError:
            print("❌ Hash file not found. Run create_hashes.py first.")
            return
        
        print(f"🎯 Target hashes loaded: {len(hash_data)}")
        
        # Analyze password patterns
        patterns = self.analyze_password_patterns()
        
        if patterns:
            print(f"\n📈 PASSWORD PATTERN ANALYSIS:")
            print(f"   Most common length: {max(patterns['length_dist'], key=patterns['length_dist'].get)} chars")
            print(f"   Common endings: {patterns['ends_with'].most_common(3)}")
            print(f"   Contains '123': {patterns['contains'].get('123', 0)} passwords")
        
        # Generate intelligent wordlist
        print("\n🧠 GENERATING INTELLIGENT WORDLIST")
        print("-" * 40)
        
        intelligent_wordlist = self.load_wordlist()
        
        print(f"\n⚡ RUNNING JACK THE RIPPER ATTACK")
        print("-" * 40)
        
        cracked = []
        attempts = 0
        max_attempts = min(5000, len(intelligent_wordlist))  # Limit for demo
        
        print(f"Testing {max_attempts} intelligent variations...")
        
        for word in intelligent_wordlist[:max_attempts]:
            attempts += 1
            
            # Calculate hash
            word_hash = hashlib.md5(word.encode()).hexdigest()
            
            # Check if matches
            if word_hash in hash_data:
                original = hash_data[word_hash]
                cracked.append((word, original))
                
                if len(cracked) <= 5:  # Show first 5
                    print(f"   ✅ CRACKED: '{word}' → '{original}'")
                
                # Remove to avoid duplicates
                del hash_data[word_hash]
            
            # Progress indicator
            if attempts % 1000 == 0:
                print(f"   Progress: {attempts}/{max_attempts}")
        
        print("-" * 40)
        
        # Results
        print(f"\n📊 ATTACK RESULTS")
        print("=" * 40)
        print(f"   Total attempts: {attempts}")
        print(f"   Passwords cracked: {len(cracked)}")
        
        if len(hash_data) > 0:
            success_rate = (len(cracked) / (len(cracked) + len(hash_data))) * 100
            print(f"   Success rate: {success_rate:.1f}%")
        
        if cracked:
            print(f"\n🔓 INTELLIGENT CRACKS ({len(cracked)} found):")
            for i, (guess, original) in enumerate(cracked, 1):
                print(f"   {i:2d}. Guessed: '{guess:20}' | Original: '{original}'")
            
            # Analysis of cracking techniques
            print(f"\n🎯 CRACKING TECHNIQUES USED:")
            techniques = Counter()
            for guess, original in cracked:
                if guess.lower() == original.lower():
                    techniques['exact_match'] += 1
                elif '123' in guess and '123' in original:
                    techniques['number_suffix'] += 1
                elif any(c.isdigit() for c in guess) and not any(c.isdigit() for c in original):
                    techniques['leet_speak'] += 1
                elif guess.lower() != original.lower() and guess.lower() == original:
                    techniques['case_variation'] += 1
            
            for technique, count in techniques.items():
                print(f"   • {technique}: {count}")
        
        # Intelligent recommendations
        print(f"\n💡 INTELLIGENT SECURITY INSIGHTS:")
        print("=" * 40)
        print("1. Rule-based attacks are highly effective")
        print("2. Password variations follow predictable patterns")
        print("3. Leet speak (p@ssw0rd) offers minimal protection")
        print("4. Year suffixes are predictable (2024, 2023)")
        print("5. Case variations are easily generated")
        
        print(f"\n🔐 ADVANCED DEFENSE RECOMMENDATIONS:")
        print("1. Use truly random passwords (no dictionary base)")
        print("2. Avoid predictable transformations")
        print("3. Don't use personal information")
        print("4. Consider passphrases over passwords")
        print("5. Use password managers for generation")
        
        print("\n" + "=" * 80)
        print("🎓 JACK THE RIPPER LESSON COMPLETE")
        print("=" * 80)

def main():
    """Main execution"""
    jack = JackTheRipper()
    jack.run_intelligent_attack()

if __name__ == "__main__":
    main()
