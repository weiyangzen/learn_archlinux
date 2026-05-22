# Research: sources/base-system/bash/tests/comsub2.tests

## Purpose
- Top-level test driver that orchestrates scenario execution.

## Important symbols/config
- File type: ASCII text
- Size: 3830 bytes; Lines: 153
- Category: test-driver
- Filename signals: base='comsub2.tests', family-prefix='comsub'
- Content excerpt (first non-empty lines):
  #   This program is free software: you can redistribute it and/or modify
  #   it under the terms of the GNU General Public License as published by
  #   the Free Software Foundation, either version 3 of the License, or

## Dependencies
- bash interpreter, family .sub helpers, and matching .right baselines
- Related family artifacts: comsub*.tests, comsub*.sub, comsub*.right

## Integration role
- Entry script for a feature family; drives helper subtests and output validation.

## Risks
- Environment sensitivity risk: shell option/locale/POSIX-mode differences can change outcomes.

## Study notes
- Study this file together with its same-family peers to connect setup, execution, and expected output contracts.
- When behavior differs, verify harness flags and shell mode before assuming functional regressions.
