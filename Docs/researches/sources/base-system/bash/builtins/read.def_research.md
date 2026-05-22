# Research: sources/base-system/bash/builtins/read.def

## Purpose
Implements `read` builtin with extensive input modes: delimiter control, char-count modes, timeout, readline editing/completion, array assignment, and standard IFS field splitting.

## Important symbols and config
- Entry point: `read_builtin`.
- Timeout subsystem:
  - global `sh_timer *read_timeout`
  - `sigalrm`, `check_read_timeout`, `read_builtin_timeout`, unwind cleanup.
- TTY state management: `termsave`, `ttyrestore`, `read_tty_cleanup`, silent/cbreak/onechar toggles.
- Readline integration (`-e/-E/-i`): `edit_line`, delimiter keymap override (`set_eol_delim`/`reset_eol_delim`), event hook restore.
- Assignment helpers: `bind_read_variable`; array path via `builtin_find_indexed_array` and word-list assignment.
- Multibyte ingestion helper: `read_mbchar`.

## Dependencies
- Integrates with many shell subsystems: variable binding, traps/signals, buffered input (`zread*`), timers, readline, IFS word splitting APIs.
- Optional compile gates: `READLINE`, `ARRAY_VARS`, `HANDLE_MULTIBYTE`.

## Integration role
Critical interactive and scripting primitive for user input capture. It bridges terminal handling, timeout semantics, and shell word-splitting rules.

## Risks and edge cases
- Extremely stateful control flow with many early exits; unwind-protect stack ordering is crucial.
- Timeout path uses `setjmp/longjmp` and partial-input preservation; easy source of subtle bugs.
- Interaction between delimiters, raw/backslash escaping, multibyte reads, and `-N/-n` can regress easily.
- TTY restoration must always happen on interrupts/termination to avoid broken terminal sessions.

## Study notes
- Prioritize regression tests around: `-t` fractional timeout, `-N` exact byte mode, readline delimiter remapping, and array assignment with escapes.
- Audit signal masking sections (`SIGCHLD`) for portability and deadlock/race implications.
