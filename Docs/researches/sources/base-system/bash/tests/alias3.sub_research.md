# Research: sources/base-system/bash/tests/alias3.sub

## Purpose
- Scenario helper subtest invoked by one or more .tests drivers.

## Important symbols/config
- alias/unalias mechanics.

## Dependencies
- Implicit dependency on Bash interpreter and surrounding test harness conventions; no explicit sibling filename references in-file.

## Integration role
- Modular scenario script to isolate parser, expansion, and runtime edge cases under driver control.

## Risks
- Tiny parser/runtime behavior shifts can invalidate edge-case expectations.

## Study notes
- Metadata: size=147 bytes; lines=11; type=ASCII text; sha256=484cc35c50a61424c2db2ca938a3edcce19e7584c3eb8f2063e4a98a9733b7eb.
- Representative content: shopt -s expand_aliases alias foo='oneword'
- Family context: review same-prefix siblings in sources/base-system/bash/tests for full scenario-to-baseline mapping.
