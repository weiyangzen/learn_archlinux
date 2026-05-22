# Research: sources/base-system/bash/NEWS

## Purpose
Long-form release history describing user-visible changes in Bash and Readline across versions (latest section: Bash 5.3 over 5.2, then historical sections back to Bash 2.0).

## Important Symbols and Config
- Change-log scope includes new variables/options/features (examples from recent sections):
  - Shell vars/options: `GLOBSORT`, `BASH_MONOSECONDS`, `BASH_TRAPSIG`, `array_expand_once`, `bash_source_fullpath`, `patsub_replacement`.
  - Builtin/interface changes: `trap -P`, `read -E`, `compgen -V`, `wait -n` behavior updates, new loadables (`kv`, `strptime`, `fltexpr`, etc.).
  - POSIX alignment updates: parser, notification timing, special-builtin handling, exit/trap semantics.
- Readline sections track API/behavior changes (`rl_*` hooks, bindable commands/variables, search/completion behavior).

## Dependencies
- Informational dependency on the Bash and Readline codebases and their release process.
- Mentions compile-time/configure-time toggles that affect runtime behavior (e.g., compatibility levels, feature defaults).

## Integration Role
- Operationally serves as release intelligence for packagers, maintainers, and migration planning.
- Complements `COMPAT`, `POSIX`, and manuals by highlighting deltas that may break scripts, tests, or workflows.
- Useful for tracing why behavior differs between installed Bash versions.

## Risks
- Not normative documentation; terse bullets may omit edge conditions or final semantics.
- Very long timespan increases risk of applying obsolete assumptions to modern versions.
- Some features are conditional (build options, compatibility levels), so NEWS alone is insufficient for definitive behavior.

## Study Notes
- For this repo’s Bash 5.3 context, prioritize the first section (5.3 vs 5.2) and cross-check items against `POSIX`, `README`, and man/info docs.
- For regressions, locate first version where behavior changed, then inspect corresponding compatibility knobs (`BASH_COMPAT`, `shopt` options, configure defaults).
