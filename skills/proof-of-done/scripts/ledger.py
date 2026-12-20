#!/usr/bin/env python3
"""Generate a proof-of-done claim ledger.

Usage: ledger.py claims.txt
Each non-empty line:  claim | check run | result
Lines missing a check or result are flagged UNVERIFIED.
Zero dependencies. MIT.
"""
import sys

def main(path):
    rows, bad = [], 0
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|")]
        claim = parts[0]
        check = parts[1] if len(parts) > 1 else ""
        result = parts[2] if len(parts) > 2 else ""
        if not check or not result:
            bad += 1
            result = result or "UNVERIFIED"
            check = check or "— none —"
        rows.append((claim, check, result))
    w = [max(len(r[i]) for r in rows + [("Claim", "Check run", "Result")]) for i in range(3)]
    fmt = " | ".join("{:<%d}" % x for x in w)
    print(fmt.format("Claim", "Check run", "Result"))
    print("-+-".join("-" * x for x in w))
    for r in rows:
        print(fmt.format(*r))
    print(f"\n{len(rows)} claims, {bad} unverified."
          + (" Do not claim done yet." if bad else " All claims backed."))
    return 1 if bad else 0

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__); sys.exit(2)
    sys.exit(main(sys.argv[1]))
