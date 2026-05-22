# Research: sources/base-system/bash/tests/misc/sigint-1.sh

## Purpose
Exercises SIGINT trapping during a loop containing `sleep` calls.

## Important symbols and config
- `trap 'echo caught sigint' 2`: custom handler for signal 2 (SIGINT).
- Loop over `1 2 3` with `sleep 5` introduces interrupt window.
- Diagnostic echoes before/after trap setup.

## Dependencies
- Signal delivery path (typically Ctrl-C in tty).
- Bash trap semantics.

## Integration role
Compares trapped-interrupt behavior against untrapped variants in sibling scripts.

## Risks
- Timing-sensitive and interactive; hard to assert in unattended runs without signal orchestration.
- `sleep` interrupt semantics can vary by platform/process-group context.

## Study notes
Useful as baseline for observing handler execution and continuation/termination behavior after SIGINT.
