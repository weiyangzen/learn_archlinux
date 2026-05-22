# Research: `sources/base-system/bash/subst.h`

## Purpose
Public interface for Bash word/string expansion internals (`subst.c`). It defines expansion/quoting/assignment flags, exports expansion and dequoting APIs, and exposes global expansion state used across parser, executor, completion, and builtins.

## Important symbols and config
- Quoting context flags: `Q_DOUBLE_QUOTES`, `Q_HERE_DOCUMENT`, `Q_DOLBRACE`, `Q_ARITH`, `Q_ARRAYSUB`.
- Assignment behavior flags: `ASS_*` family (e.g., `ASS_APPEND`, `ASS_NOLONGJMP`, `ASS_NOTEMPENV`, `ASS_XTRACE`).
- String extraction flags: `SX_*` family for `${...}`, command text, completion, error behavior.
- Delimiter scanning flags: `SD_*` family for `skip_to_delim` behavior in parser-like scans.
- Compile-time feature gates:
  - `PROCESS_SUBSTITUTION` exports FIFO/procsub lifecycle APIs.
  - `ARRAY_VARS`, `COND_COMMAND`, `READLINE`, `BANG_HISTORY` enable additional helpers.
- Expansion API surface includes `expand_*`, `dequote_*`, `string_list_*`, assignment functions, and command/function substitution functions.
- Exposed expansion state: `ifs_var`, `ifs_value`, `ifs_cmap`, `ifs_is_set`, `ifs_is_null`, `assigning_in_environment`, `expanding_redir`, `inherit_errexit`, `last_command_subst_pid/status`, `executing_funsub`.

## Dependencies
- Depends on shared shell types (`WORD_LIST`, `WORD_DESC`, `SHELL_VAR`, `pid_t`) and parser quoting markers from syntax layer (`CTLESC`, `CTLNUL` via included headers).
- Used transitively by parser, evaluator, builtins, completion, and conditional execution code.

## Integration role
- Central contract for all expansion phases: parameter expansion, command substitution, arithmetic expansion, quote removal, and IFS splitting.
- Provides common primitives used to keep behavior consistent between command execution, assignments, prompts, and completion paths.

## Risks and edge cases
- High flag combinatorics: incorrect `Q_*`/`SX_*`/`ASS_*` mix can create subtle POSIX or compatibility regressions.
- Several APIs may longjmp on fatal parse/expansion errors unless `*_NOLONGJMP` style flags are used.
- Global mutable state (`ifs_*`, `assigning_in_environment`, etc.) makes reentrancy and nested execution paths sensitive.
- Feature-gated APIs can cause portability differences across build configs.

## Study notes
- Track behavior by phase: extract -> expand -> split -> dequote.
- When debugging expansion bugs, inspect call sites for flag composition first, then check whether path is split vs unsplit and quoted vs unquoted.
