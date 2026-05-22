# Research: sources/base-system/bash/tests/comsub-eof.right

## Purpose
- Canonical expected output captured for regression comparisons.

## Important symbols/config
- File type: ASCII text
- Size: 998 bytes; Lines: 19
- Category: golden-output
- Filename signals: base='comsub-eof.right', family-prefix='comsub-eof'
- Content excerpt (first non-empty lines):
  ./comsub-eof0.sub: line 4: warning: here-document at line 2 delimited by end-of-file (wanted \`EOF')
  hi
  ./comsub-eof0.sub: line 11: warning: here-document at line 9 delimited by end-of-file (wanted \`EOF')

## Dependencies
- harness diff/compare stage and stable output formatting
- Related family artifacts: comsub-eof*.tests, comsub-eof*.sub, comsub-eof*.right

## Integration role
- Compared against runtime output from associated .tests/.sub scripts.

## Risks
- Baseline drift risk: stale expected output can hide behavior regressions or create false failures.

## Study notes
- Study this file together with its same-family peers to connect setup, execution, and expected output contracts.
- When behavior differs, verify harness flags and shell mode before assuming functional regressions.
