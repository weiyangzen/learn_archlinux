# Research: sources/base-system/bash/tests/misc/test-minus-e.2

## Purpose
Second errexit experiment testing alternate `set -e` toggling pattern in and around a `while` loop.

## Important symbols and config
- Initializes `.file`, then global `set -e`.
- Loop condition starts with `set +e ; test -r .file`.
- On `reply == yes`, runs `rm .file non-dash-file` (includes intentional failure candidate).
- Restores `set -e` before next loop check; final cleanup `rm -f .file`.

## Dependencies
- Interactive user input.
- Bash-specific errexit behavior.

## Integration role
Complements `test-minus-e.1` to expose how errexit state transitions affect loop continuation and failure propagation.

## Risks
- Difficult to reason about without stepwise tracing; behavior can differ across Bash versions.
- Intentional failed `rm` may terminate execution depending on effective errexit state.

## Study notes
This variant is slightly more defensive due to explicit final `rm -f .file` cleanup.
