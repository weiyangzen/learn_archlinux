# Research: sources/base-system/bash/tests/misc/sigint-2.sh

## Purpose
Control variant of SIGINT loop test with no trap installed.

## Important symbols and config
- Prints `before loop`, then loops `1 2 3` with `sleep 5`.
- No `trap` directives; default SIGINT handling applies.

## Dependencies
- Interactive or orchestrated signal source for meaningful testing.

## Integration role
Acts as comparison point for `sigint-1.sh` to isolate effect of trap handlers.

## Risks
- Behavior depends on how runner sends SIGINT (foreground process vs shell).
- No explicit assertions; outcome interpretation requires observer.

## Study notes
Minimal structure is intentional to keep signal-handling differences attributable to trap presence alone.
