# Research: sources/base-system/bash/builtins/command.def

Purpose: Implements `command` builtin for command description (`-v/-V`) and no-function execution semantics.

Important symbols/config:
- `command_builtin`.
- Uses `CDESC_*` flags from `common.h` (`CDESC_REUSABLE`, `CDESC_SHORTDESC`, `CDESC_STDPATH`, etc.).
- `COMMAND_BUILTIN_FLAGS` applies `CMD_NO_FUNCTIONS`, `CMD_INHIBIT_EXPANSION`, `CMD_COMMAND_BUILTIN`, optional `CMD_STDPATH`.

Dependencies:
- Depends on parser/execute layers (`make_bare_simple_command`, `execute_command`, `describe_command`).
- Restricted-shell checks when `-p` requests standard path.

Integration role:
- Provides explicit override of shell function lookup and command introspection.
- Historical execution path remains in source, though comments note optimization moved to executor handling.

Risks:
- Semantic coupling with executor pseudo-reserved-word treatment of `command`.
- Behavior differences across compatibility levels for listing/description formats.

Study notes:
- Cross-check with `type` builtin paths for shared `describe_command` behavior when debugging command resolution.
