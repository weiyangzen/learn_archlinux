# Research: sources/base-system/bash/pcomplete.c

## Purpose
Implements Bash programmable completion runtime (`PROGRAMMABLE_COMPLETION`): it resolves a `COMPSPEC` for a command and generates candidate completions from internal action sources, glob/word patterns, shell functions, and command substitutions.

## Important symbols/config
- Global state: `prog_completion_enabled`, `progcomp_alias`, `pcomp_curcs`, `pcomp_curcmd`, `pcomp_curtxt`, `pcomp_line`, `pcomp_ind`.
- Itemlist cache objects: `it_aliases`, `it_builtins`, `it_functions`, `it_keywords`, `it_signals`, etc.
- Core entry points:
  - `programmable_completions()` (driver)
  - `gen_compspec_completions()` (pipeline for one compspec)
  - `pcomp_set_readline_variables()` / `pcomp_set_compspec_options()`
- Data plumbing for completion callbacks:
  - `bind_compfunc_variables()` / `unbind_compfunc_variables()` manage `COMP_LINE`, `COMP_POINT`, `COMP_TYPE`, `COMP_KEY`, `COMP_WORDS`, `COMP_CWORD`.
- Feature macros gate behavior: `PROGRAMMABLE_COMPLETION`, `ALIAS`, `ARRAY_VARS`, `JOB_CONTROL`, `READLINE`, `EXTENDED_GLOB`.

## Dependencies
- Internal: `shell.h`, `pcomplete.h`, `pcomplib.c` exports, `alias.h`, `bashline.h`, `execute_cmd.h`, `pathexp.h`, `builtins/*`, `trap.h`.
- External libraries: GNU Readline (`rl_completion_matches`, quote/dequote hooks), glob/strmatch.

## Integration role
- Invoked from line-editing completion path to produce match vectors for Readline.
- Bridges completion specs (`complete` builtin data) to runtime context and shell execution.
- Executes user completion functions/commands and harvests `COMPREPLY`.
- Applies compspec options back into Readline behavior (filename mode, quoting, sort, nospace).

## Risks
- Heavy dynamic behavior: executes shell functions and command substitutions during completion, so side effects/latency are possible.
- Complex quoting/dequoting edge cases around filenames and bash-completion assumptions.
- Retry/alias fallback loop bounded by hard cap (`count > 32`) to avoid infinite retries.
- Global mutable state makes this path non-reentrant and sensitive to nested completion contexts.

## Study notes
- Completion generation is layered: actions -> globpat -> words -> function -> command -> filter -> prefix/suffix -> dir fallback.
- Function-based completion uses unwind-protect and parser-state save/restore to avoid corrupting shell state.
- `filter_stringlist()` supports negation (`!pattern`) and `&` substitution with the current word.
