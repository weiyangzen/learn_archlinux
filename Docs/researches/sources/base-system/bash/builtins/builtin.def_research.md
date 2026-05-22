# Research: sources/base-system/bash/builtins/builtin.def

Purpose: Implements `builtin` command that directly invokes shell builtins bypassing normal lookup layers.

Important symbols/config:
- `builtin_builtin`.
- Selects builtin resolver based on `DISABLED_BUILTINS` (`builtin_address` vs `find_shell_builtin`).
- Updates execution context globals: `this_command_name`, `this_shell_builtin`.

Dependencies:
- Uses `no_options`/`loptend` option handling convention.
- Depends on command execution context from `execute_cmd.h`.

Integration role:
- Enables function wrappers to call original builtin implementation explicitly.
- Supports shell metaprogramming and compatibility scripts.

Risks:
- Overwrites current builtin context pointer intentionally; misuse can affect downstream diagnostics.

Study notes:
- Minimal wrapper but central for disambiguating function-vs-builtin name collisions.
