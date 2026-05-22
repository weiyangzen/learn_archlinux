# Research: sources/base-system/bash/support/mksignames.c

## Purpose
Generator program for signal-name header content (`signames.h`-style output), sourced from runtime signal table.

## Important symbols/config
- Includes `config.h`, `signal.h` and uses `NSIG` fallback (`64`) with `LASTSIG = NSIG+2`.
- External linkage to runtime components:
  - `initialize_signames()`
  - `signal_names[]`
- `write_signames(FILE*)` emits either:
  - full static array + noop macro (native build)
  - extern declarations only (`CROSS_COMPILING` case)
- CLI accepts optional output file path, else writes to stdout.

## Dependencies
- Requires `signames.c` symbols at link time.
- File IO for output path.

## Integration role
Build-time code generation helper ensuring signal translation table matches platform signal set.

## Risks
- Depends on platform signal definitions and `NSIG` semantics.
- Cross-compile branch omits concrete table, relying on target-side definitions.

## Study notes
- Useful pattern for generated C tables with cross-compilation accommodation.
- Keep synchronized conceptually with `signames.c` internals.
