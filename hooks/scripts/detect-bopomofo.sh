#!/usr/bin/env bash
# Detect potential Bopomofo keyboard cipher in user input.
# Delegates to Python for reliable syllable-level analysis.

set -uo pipefail

python3 "${BASH_SOURCE%/*}/detect-bopomofo.py" 2>/dev/null
exit $?
