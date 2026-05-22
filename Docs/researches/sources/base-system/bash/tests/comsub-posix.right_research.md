# Research: sources/base-system/bash/tests/comsub-posix.right

## Purpose
- Canonical expected output captured for regression comparisons.

## Important symbols/config
- File type: ASCII text
- Size: 2147 bytes; Lines: 100
- Category: golden-output
- Filename signals: base='comsub-posix.right', family-prefix='comsub-posix'
- Content excerpt (first non-empty lines):
  abmnopyz
  abmnopyz
  ab

## Dependencies
- harness diff/compare stage and stable output formatting
- Related family artifacts: comsub-posix*.tests, comsub-posix*.sub, comsub-posix*.right

## Integration role
- Compared against runtime output from associated .tests/.sub scripts.

## Risks
- Baseline drift risk: stale expected output can hide behavior regressions or create false failures.

## Study notes
- Study this file together with its same-family peers to connect setup, execution, and expected output contracts.
- When behavior differs, verify harness flags and shell mode before assuming functional regressions.
