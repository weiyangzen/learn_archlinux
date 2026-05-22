# Research: sources/base-system/bash/examples/loadables/truefalse.c

## Purpose
Implements builtin `true` and `false` commands returning fixed success/failure statuses.

## Important symbols/config
- `true_builtin(...)` returns `EXECUTION_SUCCESS`.
- `false_builtin(...)` returns `EXECUTION_FAILURE`.
- Defines both `true_struct` and `false_struct` builtin descriptors in one file.

## Dependencies
- Bash core headers: `shell.h`, `builtins.h`, `common.h`.

## Integration role
Provides canonical status-producing commands used widely in shell conditionals, loops, and test scaffolding.

## Risks
- No runtime risks; behavior is intentionally trivial and deterministic.

## Study notes
- Useful as the smallest possible builtin implementation pattern.
