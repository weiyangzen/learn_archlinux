# Research: sources/base-system/bash/lib/tilde/shell.c

## Purpose
Compatibility shim implementing environment/home lookup helpers used by tilde expansion when Bash is not providing them directly.

## Important Symbols / Config
- `char *get_env_value(char *varname)`: thin wrapper around `getenv`.
- `char *get_home_dir(void)`: caches current user home directory in static `home_dir` via `getpwuid(getuid())`; returns malloc-copied path (`savestring`).
- Conditional includes/decls keyed by `HAVE_CONFIG_H`, `HAVE_UNISTD_H`, `HAVE_STDLIB_H`, `HAVE_STRING_H`, `HAVE_GETPWUID`, `HAVE_GETPWENT`.

## Dependencies
- libc: `getenv`, passwd APIs (`getpwuid`, `endpwent`, `getuid`).
- external `savestring` symbol/macro expected from surrounding build headers.

## Integration Role
Provides the functionality that `tilde.c` expects from `sh_get_env_value`/`sh_get_home_dir` providers in non-Bash linkage scenarios (typically through wrapper aliases in Readline shell glue).

## Risks
- `get_env_value` returns pointer into process environment (non-owned memory), while `get_home_dir` returns owned cached copy; mixed ownership conventions can confuse callers.
- Static cache in `get_home_dir` never refreshes; runtime user/home changes are ignored.
- Thread safety is limited due to unsynchronized static initialization.

## Study Notes
- Verify symbol mapping in this repository (`sh_*` wrappers/macros) to ensure this file is actually linked when needed.
- Evaluate whether modern builds prefer thread-safe passwd APIs (`getpwuid_r`) elsewhere.
