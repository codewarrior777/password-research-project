#!/bin/bash

echo "=========================================="
echo "🔓 EDUCATIONAL HASHCAT TESTING"
echo "=========================================="
echo "Purpose: Learn how dictionary attacks work"
echo "Data: Your own synthetic passwords only"
echo "=========================================="

# Check requirements
if ! command -v hashcat &> /dev/null; then
    echo "❌ Hashcat not found. Install with: sudo apt-get install hashcat"
    exit 1
fi

if [ ! -f "data/hashes_only.txt" ]; then
    echo "❌ Hash file not found. Run: python3 scripts/create_hashes.py first"
    exit 1
fi

# Select wordlist
echo ""
echo "📚 Available wordlists:"
select wordlist in wordlists/basic_wordlist.txt wordlists/combined_wordlist.txt "Custom path" "Exit"; do
    case $wordlist in
        wordlists/basic_wordlist.txt|wordlists/combined_wordlist.txt)
            echo "Selected: $wordlist"
            break
            ;;
        "Custom path")
            read -p "Enter wordlist path: " custom_path
            if [ -f "$custom_path" ]; then
                wordlist="$custom_path"
                break
            else
                echo "❌ File not found: $custom_path"
                exit 1
            fi
            ;;
        "Exit")
            echo "Test cancelled."
            exit 0
            ;;
        *)
            echo "Invalid selection"
            ;;
    esac
done

# Show statistics
hash_count=$(wc -l < data/hashes_only.txt)
word_count=$(wc -l < "$wordlist")

echo ""
echo "📊 TEST CONFIGURATION:"
echo "   Hashes to test: $hash_count"
echo "   Wordlist: $(basename "$wordlist") ($word_count words)"
echo "   Attack type: Dictionary attack (-a 0)"
echo "   Hash type: MD5 (-m 0)"

echo ""
read -p "⚠️  Run educational test? (yes/NO): " confirm
if [[ "$confirm" != "yes" ]]; then
    echo "Test cancelled."
    exit 0
fi

echo ""
echo "🔍 Running hashcat (this may take a moment)..."
echo "=========================================="

# Run hashcat
hashcat -m 0 -a 0 data/hashes_only.txt "$wordlist" --quiet -o results/hashcat_results.txt

echo "=========================================="
echo "✅ TEST COMPLETED"

# Show results
if [ -f "results/hashcat_results.txt" ]; then
    cracked_count=$(wc -l < results/hashcat_results.txt 2>/dev/null || echo 0)
    
    echo ""
    echo "📈 RESULTS:"
    echo "   Total hashes: $hash_count"
    echo "   Cracked: $cracked_count"
    
    if [ "$cracked_count" -gt 0 ]; then
        success_rate=$(echo "scale=1; $cracked_count * 100 / $hash_count" | bc)
        echo "   Success rate: ${success_rate}%"
        
        echo ""
        echo "🔓 Cracked passwords (sample):"
        head -5 results/hashcat_results.txt | while IFS=: read -r hash password; do
            echo "   ${hash:0:16}... → $password"
        done
        
        echo ""
        echo "💡 EDUCATIONAL INSIGHT:"
        echo "   These passwords were in the wordlist and easily cracked."
        echo "   Always use unique passwords not found in common dictionaries."
    else
        echo ""
        echo "💡 EDUCATIONAL INSIGHT:"
        echo "   No passwords were cracked with this wordlist."
        echo "   Random/complex passwords resist dictionary attacks."
    fi
    
    # Save cracked passwords for analysis
    cut -d: -f2 results/hashcat_results.txt > results/cracked_passwords.txt 2>/dev/null
    
else
    echo "❌ No results file created. Hashcat may have failed."
fi

# Clean up hashcat files
hashcat --remove data/hashes_only.txt 2>/dev/null || true

echo ""
echo "📁 Files created:"
echo "   results/hashcat_results.txt - Full results"
echo "   results/cracked_passwords.txt - Just passwords"
echo ""
echo "=========================================="
echo "🎓 EDUCATIONAL TEST COMPLETE"
echo "=========================================="
