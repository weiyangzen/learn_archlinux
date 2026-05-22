# Research: sources/base-system/bash/lib/sh/shmatch.c

## Purpose
Shell-facing POSIX regex match wrapper with optional submatch capture export.

## Important symbols/config
- Compiled when `HAVE_POSIX_REGEXP`.
- `sh_regmatch(const char *string, const char *pattern, int flags, char **errbuf)`:
  - compiles regex with `REG_EXTENDED` and optional `REG_ICASE` (`match_ignore_case`).
  - executes and returns `EXECUTION_SUCCESS`/`EXECUTION_FAILURE`.
  - on compile error returns `2` and optional message via `strregerror`.
- With `ARRAY_VARS` and `SHMAT_SUBEXP`, writes matches to indexed array `BASH_REMATCH`.

## Dependencies
- `regex.h`, shell variable/array subsystem.

## Integration role
Backs `[[ string =~ regex ]]`-style behavior and capture propagation.

## Risks
- Uses `strncpy` with computed match spans; depends on regex offsets being valid.
- Behavior differs when arrays disabled (no submatch capture).

## Study notes
Current code reuses `builtin_find_indexed_array("BASH_REMATCH", 1)` instead of always recreating variable.
