#!/bin/sh
# Run every verification script for
#   Almost full multiplicative rank for shifted products of coprime powers
#   https://doi.org/10.5281/zenodo.25156351
#
# Requires Python 3.11+ and the standard library only.  Exits non-zero if any
# check fails.  These are FINITE identities and inequalities; they establish
# no asymptotic statement.  See README.md in this directory.
set -e
cd "$(dirname "$0")"

PY="${PYTHON:-python3}"
echo "interpreter: $("$PY" --version 2>&1)"
"$PY" - <<'PYEOF'
import sys
if sys.version_info < (3, 11):
    raise SystemExit("need Python 3.11 or later, found %s" % sys.version.split()[0])
PYEOF

echo
echo "=== verify_shifted_rank.py ==="
"$PY" verify_shifted_rank.py

echo
echo "All verification scripts passed."
echo "Reminder: finite checks only; no asymptotic statement is established."
