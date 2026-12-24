#!/bin/bash
# Project setup for the educational password auditing lab.
# Safe to run on a fresh clone: it does not require data/ or wordlists/.

set -e

echo "=========================================="
echo "PASSWORD RESEARCH PROJECT SETUP"
echo "=========================================="

# Create directories
echo "Creating project structure..."
mkdir -p data scripts results reports ethical_docs wordlists presentation examples

# Set permissions
echo "Setting script permissions..."
chmod +x scripts/*.py 2>/dev/null || true
chmod +x scripts/*.sh 2>/dev/null || true

# Check Python
echo "Checking Python installation..."
python3 --version || { echo "Python3 is required"; exit 1; }

# Optional: generate working data (not tracked by git)
echo "Generating working test passwords (optional)..."
if [ -f scripts/generate_passwords.py ]; then
    python3 scripts/generate_passwords.py 2>/dev/null || echo "  Skipped: run manually with python3 scripts/generate_passwords.py"
fi

echo ""
echo "=========================================="
echo "SETUP COMPLETE"
echo "=========================================="
echo ""
echo "NEXT STEPS:"
echo "1. Run the safe demo:  ./scripts/run_hashcat_fixed.sh --demo"
echo "2. Review ethics docs: ethical_docs/research_ethics.md"
echo "3. Read project overview: README.md"
echo ""
echo "Project location: $(pwd)"
echo "=========================================="
