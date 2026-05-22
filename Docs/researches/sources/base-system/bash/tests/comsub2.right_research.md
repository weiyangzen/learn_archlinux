# Research: sources/base-system/bash/tests/comsub2.right

## Purpose
- Canonical expected output captured for regression comparisons.

## Important symbols/config
- File type: ASCII text
- Size: 2956 bytes; Lines: 192
- Category: golden-output
- Filename signals: base='comsub2.right', family-prefix='comsub'
- Content excerpt (first non-empty lines):
  aa bb cc dd
  AAaa bb cc ddBB
  aa bb cc dd

## Dependencies
- harness diff/compare stage and stable output formatting
- Related family artifacts: comsub*.tests, comsub*.sub, comsub*.right

## Integration role
- Compared against runtime output from associated .tests/.sub scripts.

## Risks
- Baseline drift risk: stale expected output can hide behavior regressions or create false failures.

## Study notes
- Study this file together with its same-family peers to connect setup, execution, and expected output contracts.
- When behavior differs, verify harness flags and shell mode before assuming functional regressions.
