#!/bin/bash

echo "🔓 HASHCAT TEST - FIXED VERSION"
echo "================================"

# Ensure required files exist
if [ ! -f "data/hashes_only.txt" ]; then
    cut -d: -f1 data/hashes.txt > data/hashes_only.txt
fi

WORDLIST="wordlists/basic_wordlist.txt"
echo "Wordlist: $WORDLIST"
echo "Hashes: data/hashes_only.txt"
echo ""

echo "Running hashcat..."
echo "Command: hashcat -m 0 -a 0 data/hashes_only.txt $WORDLIST"
echo ""

# Run hashcat
hashcat -m 0 -a 0 data/hashes_only.txt "$WORDLIST" --quiet -o results/hashcat_fixed.txt

# Show results
echo "========================================"
echo "RESULTS:"

if [ -f "results/hashcat_fixed.txt" ] && [ -s "results/hashcat_fixed.txt" ]; then
    CRACKED_COUNT=$(wc -l < results/hashcat_fixed.txt)
    TOTAL_HASHES=$(wc -l < data/hashes_only.txt)
    
    echo "✅ Cracked: $CRACKED_COUNT/$TOTAL_HASHES"
    
    # Calculate percentage
    if [ "$TOTAL_HASHES" -gt 0 ]; then
        PERCENT=$(echo "scale=1; $CRACKED_COUNT * 100 / $TOTAL_HASHES" | bc)
        echo "📈 Success rate: ${PERCENT}%"
    fi
    
    echo ""
    echo "🔓 PASSWORDS FOUND:"
    echo "---------------------------"
    cut -d: -f2 results/hashcat_fixed.txt | nl -s ". "
    
    echo ""
    echo "💡 EDUCATIONAL ANALYSIS:"
    echo "These passwords are weak because:"
    echo "1. They are in common dictionaries"
    echo "2. They are short or predictable"
    echo "3. They lack sufficient complexity"
    
else
    echo "❌ No passwords cracked"
    echo ""
    echo "💡 EDUCATIONAL ANALYSIS:"
    echo "This could mean:"
    echo "1. Passwords are sufficiently complex"
    echo "2. The wordlist is too small"
    echo "3. Passwords are not common"
fi

# Clean up
hashcat --remove data/hashes_only.txt 2>/dev/null || true

echo ""
echo "📁 Files:"
echo "  - results/hashcat_fixed.txt: Full results"
echo "  - data/hashes_only.txt: Hashes used"
echo "================================"
