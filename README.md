> ⚠️ **Educational and ethical use only.** This project is a password auditing lab for systems you own or have written authorization to test. Do not use it against third-party systems. See [`SECURITY.md`](SECURITY.md) and [`ethical_docs/research_ethics.md`](ethical_docs/research_ethics.md).

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![demo-test](https://github.com/codewarrior777/password-research-project/actions/workflows/demo-test.yml/badge.svg)](https://github.com/codewarrior777/password-research-project/actions/workflows/demo-test.yml)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![hashcat 6.1.1](https://img.shields.io/badge/hashcat-6.1.1-orange.svg)](https://hashcat.net/hashcat/)
[![Platform: Raspberry Pi](https://img.shields.io/badge/Platform-Raspberry%20Pi%204-c51a4a.svg)](https://www.raspberrypi.com/)

# 🍓 Raspberry Pi Hardware Password Cracker Research Project

## Overview
A comprehensive cybersecurity research project analyzing password strength, common patterns, and security best practices. This project is designed for educational purposes only.

## Project Structure
```
password_research_project/
├── data/              # Test data and generated files (not tracked)
├── scripts/           # Python analysis and cracking scripts
├── results/           # Analysis outputs (not tracked)
├── reports/           # Formal research reports (not tracked)
├── ethical_docs/      # Ethics documentation
├── wordlists/         # Password dictionaries (not tracked)
├── presentation/      # Presentation materials
├── examples/          # Safe demo data (tracked)
├── Makefile           # Common tasks
└── setup_project.sh   # Environment setup
```

## 🏗️ Architecture & Attack Flow

```mermaid
flowchart LR
    A["examples/passwords_demo.txt"] --> B["MD5 hashing"]
    B --> C["examples/hashes_md5_demo.txt"]
    C --> D["run_hashcat_fixed.sh --demo"]
    E["examples/wordlist_demo.txt"] --> D
    D --> F["hashcat -m 0 -a 0"]
    F --> G["examples/hashcat_demo_output.txt"]
    G --> H["10/10 cracked"]
```

The same pipeline runs against `data/` and `wordlists/` (not tracked) when `--demo` is omitted.

## Quick demo (safe, no real data)

The repository ships with safe demo data in `examples/`. To run the cracker
against it without touching anything real:

    ./scripts/run_hashcat_fixed.sh --demo

This cracks MD5 hashes of weak passwords like `123456` and `password`,
listed in `examples/passwords_demo.txt`. It exists only to verify the
pipeline works end-to-end.

To run against your own working data (not tracked in git), place files in
`data/` and `wordlists/` and run the script without `--demo`.

## Getting Started

### Prerequisites
- Python 3.x
- Basic Linux command line knowledge
- Ethical hacking mindset (for educational purposes)

### Installation
```bash
# Navigate to project directory
cd ~/password_research_project

# Make scripts executable
chmod +x scripts/*.py

# Generate test data
python3 scripts/generate_passwords.py

# Analyze passwords
python3 scripts/analyze_passwords.py

# Create hashes for testing (educational only)
python3 scripts/create_hashes.py
```

### Quick Commands
```bash
# Generate 800 test passwords
python3 scripts/generate_passwords.py

# Analyze password strength
python3 scripts/analyze_passwords.py

# Create MD5 hashes for testing
python3 scripts/create_hashes.py
```

## Features

### Password Generation
- Synthetic password creation
- Mix of common and random passwords
- Various complexity levels
- Metadata tracking

### Password Analysis
- Length distribution analysis
- Character composition evaluation
- Weak pattern detection
- Strength scoring (0-6 scale)
- Common password identification

### Security Testing (Educational)
- Hash generation (MD5 for learning)
- Basic cracking simulations
- Pattern recognition
- Security recommendations

## Ethical Considerations
⚠️ **IMPORTANT**: This project is for EDUCATIONAL USE ONLY
- No real user data is used
- All testing in controlled environments
- Compliance with ethical guidelines
- Academic research purposes only

## Security Recommendations
Based on research findings:
1. **Minimum 12 characters** for passwords
2. **Mix character types** (upper, lower, numbers, symbols)
3. **Avoid common patterns** (123, password, qwerty)
4. **Use password managers** for unique passwords
5. **Enable MFA** wherever possible
6. **Regular updates** (every 90 days recommended)
7. **No password reuse** across sites
8. **Consider passphrases** instead of passwords

## Output Examples
The project generates:
- Statistical analysis reports
- Password strength visualizations
- Security recommendations
- Research documentation
- Ethical compliance reports

## Contributing
This is an educational project. Contributions should maintain ethical standards and educational focus.

## Author

**Gustavo G. Ramos** — 4th Year Senior, John Jay College.

## License
Educational Use License - See ethical documentation for usage restrictions.

## Disclaimer
This tool is for educational and research purposes only. The authors are not responsible for any misuse of this tool. Always ensure you have proper authorization before testing any security measures.

---
*For educational use in cybersecurity courses*

## Findings

Results from the full experiment (797 passwords, 27-word dictionary):

| Metric | Value |
|---|---|
| Passwords tested | 797 |
| Cracked | 22 |
| Success rate | 2.76% |
| Attack time | < 1 s |
| Cracked password types | numeric sequences, dictionary words, keyboard patterns, word+number |

All cracked passwords were weak or common. Complexity and length are the
two factors that most reduce dictionary-attack success in this dataset.

## Lessons learned

- **Potfile caching**: hashcat skips hashes already recorded in its potfile,
  so a second run can report 0 cracked. The `--demo` script disables the
  potfile (`--potfile-disable`) to stay deterministic.
- **Demo data must be safe**: the repo ships only MD5 hashes of weak demo
  passwords in `examples/`, never real hashes or wordlists.
- **Startup cost dominates on a Pi**: most of the ~4.4 s per demo run is
  hashcat/OpenCL initialization, not MD5 computation.

## Performance on Raspberry Pi

Measured with the safe demo (`./scripts/run_hashcat_fixed.sh --demo`), MD5 hashes (`-m 0`), dictionary attack (`-a 0`), 10 demo hashes and a 15-word demo wordlist.

| Metric | Value |
|---|---|
| Hardware | Raspberry Pi 4 Model B Rev 1.5, 4 cores, 3.7 GiB RAM |
| Tool | hashcat v6.1.1 |
| Script run (3 trials) | 5.41 s / 4.56 s / 4.45 s |
| hashcat only (3 trials) | 4.46 s / 4.43 s / 4.42 s |
| Result | 10/10 cracked (100%) |
| CPU temperature during runs | 49.1 °C → 50.1 °C |

Notes:

- Most of the time is hashcat startup and OpenCL initialization, not the actual MD5 computation. The demo set is tiny on purpose.
- On a Pi 4, MD5 dictionary attacks are CPU-bound. For larger wordlists, expect throughput in the low millions of H/s range; measure with `hashcat -b -m 0` on your own unit if you need exact figures.
- These numbers are only a sanity check that the pipeline works; they are not a benchmark of password-cracking performance on a Pi.

