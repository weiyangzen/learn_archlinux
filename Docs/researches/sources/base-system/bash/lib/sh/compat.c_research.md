# Research: sources/base-system/bash/lib/sh/compat.c

## Purpose
Back-compat wrappers for loadable builtins expecting older symbol names.

## Important symbols/config
- `legal_number` -> `valid_number`
- `legal_identifier` -> `valid_identifier`
- `legal_alias_name` -> `valid_alias_name`
- `compat_init` returns `0`

## Dependencies
- `shell.h` exported validation routines.

## Integration role
Preserves ABI/source compatibility for external modules built against older Bash helper names.

## Risks
- Thin wrapper layer can hide behavior changes in underlying `valid_*` implementations.

## Study notes
Pure forwarding module; no independent logic.
