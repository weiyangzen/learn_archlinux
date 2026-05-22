# Research: sources/base-system/bash/builtins/complete.def

Purpose: Implements programmable completion builtins `complete`, `compgen`, and `compopt`.

Important symbols/config:
- Core parsers/helpers: `build_actions`, `find_compact`, `find_compopt`.
- Tables: `compacts[]` (action mapping), `compopts[]` (completion option mapping).
- Major entry points: `complete_builtin`, `compgen_builtin`, `compopt_builtin`.
- Uses transient global option args (`Garg`, `Warg`, `Parg`, `Sarg`, `Xarg`, `Farg`, `Carg`).

Dependencies:
- Requires `PROGRAMMABLE_COMPLETION`; uses `pcomplete.h` and readline completion state.
- Integrates with Bash completion runtime (`progcomp_*`, `gen_compspec_completions`, readline hooks).

Integration role:
- User/API interface to create/list/remove completion specs and mutate current completion context options.
- Bridges shell words/globs/functions/commands into candidate generation and formatting.

Risks:
- Complex option interactions (`-D/-E/-I`, `-o/+o`) and context-sensitive behavior (must be in active completion for some paths).
- Shared global temporary state and readline globals can create subtle side effects.

Study notes:
- High-value file for completion behavior debugging; inspect both spec creation and runtime option mutation paths.
