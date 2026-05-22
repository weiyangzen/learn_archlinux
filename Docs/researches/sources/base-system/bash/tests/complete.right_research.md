# Research: sources/base-system/bash/tests/complete.right

## Purpose
- Canonical expected output captured for regression comparisons.

## Important symbols/config
- File type: ASCII text
- Size: 5410 bytes; Lines: 387
- Category: golden-output
- Filename signals: base='complete.right', family-prefix='complete'
- Content excerpt (first non-empty lines):
  complete -f -X '!*.+(ps|PS)' gs
  complete -e printenv
  complete -f -X '!*.texi*' texi2html

## Dependencies
- harness diff/compare stage and stable output formatting
- Related family artifacts: complete*.tests, complete*.sub, complete*.right

## Integration role
- Compared against runtime output from associated .tests/.sub scripts.

## Risks
- Baseline drift risk: stale expected output can hide behavior regressions or create false failures.

## Study notes
- Study this file together with its same-family peers to connect setup, execution, and expected output contracts.
- When behavior differs, verify harness flags and shell mode before assuming functional regressions.
