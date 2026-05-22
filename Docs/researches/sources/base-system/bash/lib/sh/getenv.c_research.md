# Research: sources/base-system/bash/lib/sh/getenv.c

## Purpose
Optional replacement for libc environment APIs to make exported shell variable state authoritative.

## Important symbols/config
- Active only under `CAN_REDEFINE_GETENV`.
- Overrides:
  - `getenv`, `_getenv`
  - `putenv`
  - `setenv`
  - `unsetenv`
- Lookup order in `getenv`:
  1. temporary shell env vars (`find_tempenv_variable`)
  2. exported shell variables (`find_variable` + `exported_p`)
  3. fallback raw `environ` scan during early startup.
- `putenv` parses assignment with `assignment()` and binds via `bind_variable`.

## Dependencies
- Shell variable subsystem (`SHELL_VAR`, attributes, bind/unbind helpers).

## Integration role
Keeps C-library-facing environment calls coherent with Bash variable model, including temp env overlays.

## Risks
- Maintains allocated `last_tempenv_value`; caller lifetime assumptions can matter.
- Readonly/export semantics are intentionally lax in comments (`XXX` notes).

## Study notes
Bridges two worlds: process `environ` and Bash-internal variable tables.
