# Research: sources/base-system/bash/lib/readline/rltypedefs.h

## Purpose
Defines function-pointer typedefs used throughout public Readline APIs.

## Important Symbols / Config
- Core command type: `rl_command_func_t(int,int)`.
- Completion types: `rl_compentry_func_t`, `rl_completion_func_t`, quoting/dequoting hooks.
- Hook/input/output generic callback types (`rl_hook_func_t`, `rl_getc_func_t`, etc.).
- Optional obsolete typedefs under `WANT_OBSOLETE_TYPEDEFS`.

## Dependencies
- Standard C/C++ linkage wrappers.

## Integration Role
Provides type safety and semantic meaning for many function-pointer globals in `readline.h`.

## Risks
- ABI-sensitive; signature changes propagate widely.

## Study Notes
- Useful reference when wiring custom completion/hooks in embedding apps.
