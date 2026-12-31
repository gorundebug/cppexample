#!/usr/bin/env bash
# Run a test command and fail when a test was skipped or no test ran at all:
#   bash scripts/no-skipped-tests.generated.sh docker run ... go test -v -tags=integration ./...
# Understands go test -v, pytest, unittest, cargo test, node --test and ctest.
set -uo pipefail
[[ $# -gt 0 ]] || { echo "Usage: $0 command [arguments]" >&2; exit 2; }
log=$(mktemp)
trap 'rm -f "$log"' EXIT
"$@" 2>&1 | tee "$log"
status=${PIPESTATUS[0]}
[[ "$status" -eq 0 ]] || exit "$status"
LC_ALL=C sed $'s/\x1b\\[[0-9;]*m//g' "$log" | LC_ALL=C awk '
    function number(word,  i) { for (i = 2; i <= NF; i++) if ($i ~ "^" word "[,;.]?$") return $(i - 1) + 0; return 0 }
    /--- PASS: / { passed++; next }
    /--- SKIP: / || /\*\*\*(Skipped|Not Run)/ { skipped++; print "Skipped: " $0; next }
    /^ok[ \t]/ { packages++; next }
    /^test result: / { passed += number("passed"); skipped += number("ignored"); next }
    /^Ran [0-9]+ tests? in / { unittest_count = $2 + 0; unittest_summary = 1; next }
    /^OK( \(.*\))?$/ && unittest_summary {
        excluded = 0
        if (match($0, /skipped=[0-9]+/)) {
            excluded = substr($0, RSTART + 8, RLENGTH - 8) + 0
            skipped += excluded
        }
        if (match($0, /expected failures=[0-9]+/)) {
            excluded += substr($0, RSTART + 18, RLENGTH - 18) + 0
        }
        if (unittest_count > excluded) passed += unittest_count - excluded
        unittest_summary = 0
        next
    }
    /[0-9]+ (passed|skipped)(,| in |$)/ { passed += number("passed"); skipped += number("skipped"); next }
    / tests passed, .* out of [0-9]+$/ { passed += $NF; next }
    /^[^ ]+ pass [0-9]+$/ { passed += $NF; next }
    /^[^ ]+ skipped [0-9]+$/ { skipped += $NF; next }
    END {
        if (skipped) { print skipped " tests were skipped, so the run proves nothing about them"; exit 1 }
        if (!passed) { print "No passed tests found in the output" (packages ? ": run go test with -v" : ""); exit 1 }
        print passed " tests passed, none skipped"
    }' >&2
