# Research: sources/base-system/bash/support/mkdirs

## Purpose
Simple historical `mkdir -p` equivalent implemented in shell.

## Important symbols/config
- Iterates each argument path.
- Builds parent creation list via `expr` path truncation loop.
- Creates missing dirs in order while echoing `mkdir <dir>`.

## Dependencies
- Shell + `expr`, `mkdir`, `test`.

## Integration role
Compatibility helper for systems lacking reliable native `mkdir -p`.

## Risks
- No mode/ownership handling.
- Uses whitespace-splitting in `tomake`, problematic for paths with spaces.
- Less robust than `mkinstalldirs`/modern `install-sh` path creation.

## Study notes
- Legacy utility; newer scripts in this directory have stronger portability logic.
- Keep for backward compatibility rather than new usage.
