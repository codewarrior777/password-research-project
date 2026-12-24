#!/bin/bash
# Educational password auditing lab - hashcat dictionary attack
# Usage:
#   ./run_hashcat_fixed.sh          # uses data/ and wordlists/ (your working files)
#   ./run_hashcat_fixed.sh --demo   # uses examples/ demo data (safe, tracked in repo)

set -euo pipefail

echo "HASHCAT TEST - EDUCATIONAL LAB"
echo "=============================="

if [ "${1:-}" = "--demo" ]; then
    HASHES="examples/hashes_md5_demo.txt"
    WORDLIST="examples/wordlist_demo.txt"
    OUT="examples/hashcat_demo_output.txt"
    MODE="demo"
else
    HASHES="data/hashes_only.txt"
    WORDLIST="wordlists/basic_wordlist.txt"
    OUT="results/hashcat_fixed.txt"
    MODE="working"
    if [ ! -f "$HASHES" ] && [ -f "data/hashes.txt" ]; then
        mkdir -p data
        cut -d: -f1 data/hashes.txt > "$HASHES"
    fi
fi

if [ ! -f "$HASHES" ]; then
    echo "ERROR: hash file not found: $HASHES"
    echo "Tip: run with --demo to use examples/hashes_md5_demo.txt"
    exit 1
fi

if [ ! -f "$WORDLIST" ]; then
    echo "ERROR: wordlist not found: $WORDLIST"
    echo "Tip: run with --demo to use examples/wordlist_demo.txt"
    exit 1
fi

mkdir -p "$(dirname "$OUT")"

echo "Mode:     $MODE"
echo "Hashes:   $HASHES"
echo "Wordlist: $WORDLIST"
echo ""

# For demo, hashes_md5_demo.txt is "hash: password"; strip to just hashes for hashcat
if [ "$MODE" = "demo" ]; then
    TMP_HASHES="$(mktemp)"
    cut -d: -f1 "$HASHES" | tr -d ' ' > "$TMP_HASHES"
    HASHES_IN="$TMP_HASHES"
else
    HASHES_IN="$HASHES"
fi

echo "Running: hashcat -m 0 -a 0 $HASHES_IN $WORDLIST --quiet -o $OUT"
hashcat -m 0 -a 0 --potfile-disable "$HASHES_IN" "$WORDLIST" --quiet -o "$OUT" || true

if [ -f "$OUT" ] && [ -s "$OUT" ]; then
    CRACKED_COUNT=$(wc -l < "$OUT")
    TOTAL_HASHES=$(wc -l < "$HASHES_IN")
    echo ""
    echo "Cracked: $CRACKED_COUNT/$TOTAL_HASHES"
    if [ "$TOTAL_HASHES" -gt 0 ]; then
        PERCENT=$(awk "BEGIN {printf \"%.1f\", $CRACKED_COUNT*100/$TOTAL_HASHES}")
        echo "Success rate: ${PERCENT}%"
    fi
    echo ""
    echo "Passwords found:"
    cut -d: -f2 "$OUT"
else
    echo "No hashes cracked. Try the demo: ./run_hashcat_fixed.sh --demo"
fi

if [ "$MODE" = "demo" ] && [ -n "${TMP_HASHES:-}" ]; then
    rm -f "$TMP_HASHES"
fi
