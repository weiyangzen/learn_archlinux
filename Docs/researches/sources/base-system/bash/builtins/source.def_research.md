# source.def research

## Purpose
Implements `source` and `.` builtins for executing another script in current shell context.

## Important symbols and behavior
- `source_builtin`: parses `-p path`, resolves file via absolute path / supplied path list / `$PATH`.
- Globals:
- `source_uses_path` controls default PATH lookup behavior.
- `source_searches_cwd` controls fallback to current directory.
- Argument handling: pushes and restores positional parameters with unwind-protected cleanup (`uw_maybe_pop_dollar_vars`).
- Trap behavior: temporarily suppresses inherited DEBUG trap unless tracing mode allows inheritance.
- Calls `source_file(filename, has_args)` for actual execution.

## Dependencies
- `shell.h`, `execute_cmd.h`, `findcmd.h`, `flags.h`, `trap.h`, `common.h`, `bashgetopt.h`.
- Uses unwind framework and trap manipulation APIs.

## Integration role
- Core composition mechanism for modular shell scripts and profile loading.
- Needs to preserve caller context and shell mutability (no subshell execution).

## Risks
- Context restoration bugs can corrupt positional vars or debug/trap state after sourcing.
- Path resolution policy interacts with security posture (restricted shell, cwd fallback).
- POSIX non-interactive missing-file path can trigger top-level exit.

## Study notes
- Validate with tests covering: sourced args, trap inheritance, restricted mode, and `sourcepath` shopt effects.
