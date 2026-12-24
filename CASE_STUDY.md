# Case Study: Educational Password Auditing on a Raspberry Pi

## Context

This project is a self-contained lab for learning how weak passwords fall
to dictionary attacks, using a Raspberry Pi 4 and hashcat. The goal is
defensive: understand what makes passwords crackable, then recommend
controls that reduce that risk.

## Methodology

1. Generate synthetic weak passwords (no real credentials).
2. Hash them with MD5 for the lab (examples/hashes_md5_demo.txt).
3. Run a dictionary attack with hashcat (-m 0 -a 0).
4. Measure success rate, time, and CPU temperature.
5. Document findings and limitations.

All working data lives in data/, results/, reports/, and wordlists/,
which are excluded from git. The public repo ships only safe demo data in
examples/.

## Findings

- 22 of 797 passwords cracked with a 27-word dictionary (2.76%).
- Every cracked password was weak or common: numeric sequences, dictionary
  words, keyboard patterns, word+number combinations.
- On the demo set (10 hashes, 15-word list), the pipeline cracks 10/10 in
  about 4.4 seconds, most of which is hashcat/OpenCL startup.

## Lessons learned

- Potfile caching: hashcat skips hashes already in its potfile, so a
  second run can report 0 cracked. The demo script disables the potfile to
  stay deterministic.
- Safe demo data matters: shipping only weak demo hashes keeps the repo
  useful without exposing real material.
- Startup dominates on a Pi: at this scale, initialization is the cost,
  not MD5 computation.

## Limitations

- MD5 is used for teaching only; real systems should use bcrypt, scrypt, or
  Argon2.
- The Pi 4 is CPU-bound for hashcat; GPU cracking is out of scope.
- This is not a benchmark of password-cracking performance.

## Next steps

- Add bcrypt/Argon2 comparison to show how hashing cost changes results.
- Add a mask attack variant for pattern-based passwords.
- Add a small GitHub Actions workflow that runs the demo on every push.

## Author

**Gustavo G. Ramos** — 4th Year Senior, John Jay College.
