# Research: sources/base-system/bash/builtins/fc.def

## Purpose
Implements Bash `fc` builtin (history listing, editing, substitution-reexecute). Supports both `fc [-e/-lnr] [first] [last]` and `fc -s [pat=rep] [command]` workflows.

## Important symbols and config
- Entry point: `int fc_builtin(WORD_LIST *list)`.
- History resolution helpers: `fc_gethnum`, `fc_gethist`, `fc_number`.
- Substitution path: `REPL` list, `fc_dosubs`, `fc_replhist`.
- Temp edit file path: `sh_mktmpfp("bash-fc", MT_USERANDOM|MT_USETMPDIR, &fn)`.
- Editor command selection:
  - `FC_EDIT_COMMAND` (`${FCEDIT:-${EDITOR:-vi}}`)
  - `POSIX_FC_EDIT_COMMAND` (`${FCEDIT:-ed}` in strict POSIX)
- Uses unwind protection (`begin_unwind_frame`, `add_unwind_protect`) to restore verbosity state and unlink temp files.

## Dependencies
- Compile gate: `$DEPENDS_ON HISTORY` and `#if defined(HISTORY)`.
- Heavy integration with `bashhist` + Readline history (`history_list`, `history_base`, `hist_last_line_added`, `bash_delete_last_history`, `maybe_add_history`).
- Executes selected/edited command text via `parse_and_execute` and `fc_execute_file`.

## Integration role
Bridges interactive history store with command re-execution. It normalizes POSIX behavior (range defaults, omission of current `fc` command in edit path), updates history entries (`r='fc -s'` pattern), and can force verbose input echo for replayed edited commands.

## Risks and edge cases
- Complex index math around `last_hist`, `real_last`, and command substitution history modes; prone to regressions if history bookkeeping changes.
- `fc -s` mutates `pat=rep` argument strings in place (`*sep++='\0'`), so caller assumptions about original words must not persist.
- Temp-file editor invocation uses shell parsing (`parse_and_execute`), so quoting/whitespace of editor values matters.
- Multiple early returns rely on cleanup paths; unwind protection is critical.

## Study notes
- Verify behavioral parity with POSIX defaults for omitted `first/last` and out-of-range numeric specs.
- Inspect how `hist_last_line_added` and `remember_on_history` interact when `fc` runs inside command substitution.
- Compare to `history` builtin for shared assumptions about numbering and base offsets.
