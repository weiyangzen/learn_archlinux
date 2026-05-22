# Research: sources/base-system/bash/tests/varenv8.sub

## Purpose
Checks visibility of temporary assignment (`FOO=bar`) inside process substitutions and side effects on caller/global scope.

## Important symbols/config
- `FOO=bar cat < <(echo $FOO:1; echo $FOO:2)` with/without preexisting global `FOO`.
- `FOO=bar read x < <(...)` then prints `FOO` and `x`.

## Dependencies
- Bash process substitution and temporary assignment semantics.

## Integration role
Guards against environment-leak regressions where temporary vars incorrectly persist or are unexpectedly visible in async/process-substitution contexts.

## Risks
- `read` with process substitution may execute in context that differs by shell settings; interpretation requires harness consistency.

## Study notes
- Compare `after: --${FOO}--` lines across all three cases to understand scoping boundaries.
