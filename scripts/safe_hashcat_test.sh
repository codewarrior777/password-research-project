#!/bin/bash

echo "🔓 SAFE HASHCAT TEST - NO STDIN MODE"
echo "===================================="

# Clean up previous sessions
pkill hashcat 2>/dev/null
sleep 1

# Prepare files
if [ ! -f "data/hashes_only.txt" ]; then
    echo "Creating hashes_only.txt..."
    cut -d: -f1 data/hashes.txt > data/hashes_only.txt
fi

echo "Wordlist: wordlists/basic_wordlist.txt"
echo "Hashes: data/hashes_only.txt"
echo ""

# Run hashcat in CORRECT file mode
echo "Executing: hashcat -m 0 data/hashes_only.txt wordlists/basic_wordlist.txt"
hashcat -m 0 data/hashes_only.txt wordlists/basic_wordlist.txt -o results/safe_test.txt

echo ""
echo "RESULTS:"
echo "========"

if [ -f "results/safe_test.txt" ] && [ -s "results/safe_test.txt" ]; then
    cracked=$(wc -l < results/safe_test.txt)
    total=$(wc -l < data/hashes_only.txt)
    echo "✅ Cracked passwords: $cracked/$total"
    
    if [ "$total" -gt 0 ]; then
        percent=$(echo "scale=1; $cracked * 100 / $total" | bc)
        echo "📊 Success rate: ${percent}%"
    fi
    
    echo ""
    echo "🔓 Passwords found:"
    cut -d: -f2 results/safe_test.txt
    
else
    echo "❌ No passwords cracked"
    echo ""
    echo "Possible reasons:"
    echo "1. Passwords are not in the wordlist"
    echo "2. Wordlist is too small"
    echo "3. Passwords are sufficiently complex"
fi

# Clean hashcat session
hashcat --remove data/hashes_only.txt 2>/dev/null || true

echo ""
echo "Test completed."
