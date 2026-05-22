# Research: `sources/base-system/bash/bashhist.h`

## Purpose
Declares public history subsystem flags, globals, and callable interfaces from `bashhist.c`.

## Important symbols/config
- `history_control` bit flags: `HC_IGNSPACE`, `HC_IGNDUPS`, `HC_ERASEDUPS`, `HC_IGNBOTH`.
- `HISTEXPAND_DEFAULT` policy depends on `STRICT_POSIX`.
- Extern variables for history mode/state and function prototypes for history lifecycle + preprocessing.

## Dependencies
- Readline/BANG-history conditionals for optional externs.
- `stdc.h`.

## Integration role
Shared API layer consumed by parser/builtins and startup/shutdown flows for history behavior.

## Risks
- Potential symbol inconsistency with implementation around comment-tracking global naming.

## Study notes
- Cross-check this header against `bashhist.c` symbols during upgrades to catch ABI/extern drift.
