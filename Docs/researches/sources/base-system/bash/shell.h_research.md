# Research: sources/base-system/bash/shell.h

## Purpose
Central umbrella header defining core shell constants, exported globals, and parser/input state structures shared across execution subsystems.

## Important symbols/config
- Exit/status constants: `EXECUTION_SUCCESS/FAILURE`, `EX_BADUSAGE`, `EX_NOTFOUND`, `EX_BADSYNTAX`, `EX_REDIRFAIL`, etc.
- Pattern substitution flags: `MATCH_*` bitmask family.
- Global externs for shell mode/state (`interactive`, `login_shell`, `startup_state`, `executing`, `shell_compatibility_level`, etc.).
- Core structs:
  - `struct fd_bitmap` for descriptor-close maps.
  - `struct user_info` for uid/gid and passwd-derived identity.
  - `sh_parser_state_t` for parser + history + execution + heredoc parser context.
  - `sh_input_line_state_t` for input-buffer snapshotting.
- Parser/input helpers: save/restore/flush parser state and input line state.

## Dependencies
- Pulls in most foundational shell headers (`command.h`, `variables.h`, `quit.h`, `sig.h`, `subst.h`, etc.).

## Integration role
- Shared ABI header for most of Bash core; many translation units depend on these globals and structures.

## Risks
- Very broad include surface increases coupling; changes ripple widely.
- External mutable globals require strict ordering during initialization and teardown.

## Study notes
- `HEREDOC_MAX` and `redir_stack` in parser state highlight parser/execution coupling for heredoc handling.
