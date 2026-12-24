.PHONY: all setup analyze clean help

all: analyze

setup:
	@echo "=== Setting up project ==="
	mkdir -p data scripts results reports presentation wordlists ethical_docs
	python3 scripts/generate_test_passwords.py
	@echo "✓ Setup complete"

analyze:
	@echo "=== Running password analysis ==="
	python3 scripts/password_analyzer.py | tee results/analysis_$(shell date +%Y%m%d_%H%M%S).txt
	@echo "✓ Analysis saved to results/"

hash:
	@echo "=== Creating password hashes ==="
	python3 scripts/create_hashes.py
	@echo "✓ Hashes created in data/"

report:
	@echo "=== Generating report ==="
	python3 scripts/generate_report.py 2>/dev/null || echo "Create generate_report.py first"
	@echo "✓ Report generated"

clean:
	@echo "=== Cleaning generated files ==="
	rm -f data/test_passwords.txt data/password_hashes.txt results/*.txt
	@echo "✓ Clean complete"

help:
	@echo "Available commands:"
	@echo "  make setup     - Setup project structure and generate test data"
	@echo "  make analyze   - Run password analysis and save results"
	@echo "  make hash      - Create password hashes for testing"
	@echo "  make report    - Generate detailed report"
	@echo "  make clean     - Clean generated files"
	@echo "  make help      - Show this help"
