# Research: sources/base-system/bash/builtins.h

## Purpose
Declares builtin command metadata model and builtin registry globals used by command lookup/execution.

## Important symbols/config
- `struct builtin` fields:
  - `name`, `function` (`sh_builtin_func_t *`), `flags`, `long_doc`, `short_doc`, `handle`.
- Builtin flag bitmask definitions:
  - `BUILTIN_ENABLED`, `BUILTIN_DELETED`, `STATIC_BUILTIN`, `SPECIAL_BUILTIN`, `ASSIGNMENT_BUILTIN`, `POSIX_BUILTIN`, `LOCALVAR_BUILTIN`, `ARRAYREF_BUILTIN`.
- Registry globals (generated/populated in builtins machinery):
  - `num_shell_builtins`, `static_shell_builtins[]`, `shell_builtins`, `current_builtin`.

## Dependencies
- Includes `config.h`, `command.h`, `general.h`; optionally `alias.h` under `ALIAS`.
- Relies on function pointer type definitions from included headers.

## Integration role
- Core descriptor contract for builtin command dispatch and help/documentation integration.
- Consumed by completion (`bashline.c` command completion path), command execution lookup, and `enable`/builtin management logic.

## Risks
- Bitmask flags combine semantic and lifecycle state; incorrect flag management can alter POSIX command-search behavior.
- `handle` is reserved/future-use and may become a coupling point for loadable builtin lifecycle.

## Study notes
- This header defines data contracts, not behavior; pair with builtin lookup/execution sources for control flow.
