# Research: sources/base-system/bash/tests/array.right

## Purpose
- Golden expected-output fixture for regression comparison.

## Important symbols/config
- associative array declarations; indexed array operations; command substitution parsing/execution; variable attribute handling.

## Dependencies
- array.tests,array1.sub array14.sub,array17.sub array19.sub,array2.sub array23.sub,array25.sub array27.sub,array32.sub array33.sub

## Integration role
- Expected output baseline consumed by harness diff checks to detect behavior regressions.

## Risks
- Baseline drift across Bash versions/locales can produce noisy failures if not semantically reviewed.

## Study notes
- Metadata: size=21304 bytes; lines=852; type=Non-ISO extended-ASCII text; sha256=2001c4c3c5a6b4beea7b69364e7310ca52e1dd3154877daa14390377f89ae359.
- Representative content: ./array.tests: line 34: syntax error near unexpected token `&' ./array.tests: line 34: `test=(first & second)'
- Family context: review same-prefix siblings in sources/base-system/bash/tests for full scenario-to-baseline mapping.
