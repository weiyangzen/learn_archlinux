# Research: sources/base-system/bash/tests/arith.right

## Purpose
- Golden expected-output fixture for regression comparison.

## Important symbols/config
- indexed array operations; arithmetic evaluation paths.

## Dependencies
- arith.tests,arith1.sub arith10.sub,arith2.sub arith9.sub

## Integration role
- Expected output baseline consumed by harness diff checks to detect behavior regressions.

## Risks
- Baseline drift across Bash versions/locales can produce noisy failures if not semantically reviewed.

## Study notes
- Metadata: size=6970 bytes; lines=369; type=ASCII text; sha256=396ddefac66730c5beb416188480d1aa97233fe8cc5d5705437ff3329091a934.
- Representative content: 163 166
- Family context: review same-prefix siblings in sources/base-system/bash/tests for full scenario-to-baseline mapping.
