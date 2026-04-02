#!/bin/bash
### COMMON SETUP; DO NOT MODIFY ###
set -e

# --- CONFIGURE THIS SECTION ---
# Replace this with your command to run all tests
run_all_tests() {
  local tmpout=$(mktemp)
  local tmperr=$(mktemp)

  PYTHONPATH=/app:${PYTHONPATH:-} python -m pytest tests/ -v --tb=short --no-header >"$tmpout" 2>"$tmperr" || true

  cat "$tmpout"
  cat "$tmperr" >&2

  if [ -f parsing.py ]; then
    python parsing.py "$tmpout" "$tmperr" results.json
  fi

  rm -f "$tmpout" "$tmperr"
}
# --- END CONFIGURATION SECTION ---

### COMMON EXECUTION; DO NOT MODIFY ###
run_all_tests
