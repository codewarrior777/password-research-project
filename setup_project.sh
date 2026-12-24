#!/bin/bash

echo "=========================================="
echo "🔐 PASSWORD RESEARCH PROJECT SETUP"
echo "=========================================="

Create directories
echo "Creating project structure..."
mkdir -p {data,scripts,results,reports,ethical_docs,wordlists,presentation,hash_samples,docs,logs}

Set permissions
echo "Setting script permissions..."
chmod +x scripts/*.py 2>/dev/null || true

Check Python
echo "Checking Python installation..."
python3 --version || { echo "Python3 is required"; exit 1; }

Generate initial data
echo "Generating test passwords..."
python3 scripts/generate_passwords.py 2>/dev/null || echo "Run manually: python3 scripts/generate_passwords.py"

echo ""
echo "=========================================="
echo "✅ SETUP COMPLETE"
echo "=========================================="
echo ""
echo "NEXT STEPS:"
echo "1. Review ethical documentation: ethical_docs/research_ethics.md"
echo "2. Analyze passwords: python3 scripts/analyze_passwords.py"
echo "3. Check results in: results/ folder"
echo "4. Read project overview: README.md"
echo ""
echo "Project location: $(pwd)"
echo "=========================================="
