# Research: sources/base-system/bash/tests/comsub.right

## Purpose
- Canonical expected output captured for regression comparisons.

## Important symbols/config
- File type: ASCII text
- Size: 1179 bytes; Lines: 97
- Category: golden-output
- Filename signals: base='comsub.right', family-prefix='comsub'
- Content excerpt (first non-empty lines):
  ./comsub.tests: line 19: hijkl: command not found
  argv[1] = <ab>
  argv[2] = <cd>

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
