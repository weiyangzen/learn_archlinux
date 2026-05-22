# type.def research

## Purpose
Implements `type` builtin and shared command-description routine used by `type`/`command` style lookups.

## Important symbols and behavior
- `type_builtin`: options `-a/-f/-p/-t/-P`, including obsolete option compatibility rewriting (`-type/-path/-all`).
- Delegates per-name resolution to `describe_command(command, dflags)`.
- `describe_command` resolution order:
- alias
- reserved word
- special builtin (POSIX ordering)
- function (unless suppressed)
- builtin
- hashed/path-resolved executable file
- Supports multiple output forms via flags (`CDESC_TYPE`, `CDESC_PATH_ONLY`, `CDESC_REUSABLE`, etc.).

## Dependencies
- `builtins.h`, `parser.h`, `execute_cmd.h`, `findcmd.h`, `hashcmd.h`, optional `alias.h`.
- Path and hash table utilities, command classification structures.

## Integration role
- User introspection into command resolution pipeline.
- Shared command description logic influences `command` builtin behavior and script diagnostics.

## Risks
- Any ordering change can break compatibility with POSIX expectations and user scripts.
- Complex flag combinations (`-a` with path forcing or no-function mode) are regression-prone.

## Study notes
- Verify output contracts for each option combination under alias/function/builtin/path name collisions.
