# shopt.def research

## Purpose
Implements `shopt` builtin and its option registry, including bridge operations with `set -o` and `BASHOPTS` environment mirror.

## Important symbols and behavior
- `shopt_vars[]`: name -> backing variable -> optional setter callback.
- `shopt_builtin`: handles `-s/-u/-q/-o/-p` dispatch across list, set, unset, and query paths.
- Listing/mutation helpers: `toggle_shopts`, `list_shopts`, `list_shopt_o_options`, `set_shopt_o_options`.
- Reset/init path: `reset_shopt_options`, `initialize_bashopts`, `parse_bashopts`, `set_bashopts`.
- Special callbacks: compatibility level management (`compat31...compat44`), extglob, debug mode, host completion, restricted shell guard.

## Dependencies
- Core: `shell.h`, `flags.h`, `common.h`, `bashgetopt.h`.
- Strong compile-time feature branching: `READLINE`, `HISTORY`, `PROGRAMMABLE_COMPLETION`, `EXTENDED_GLOB`, `ARRAY_VARS`, `DEBUGGER`, `RESTRICTED_SHELL`.
- Interoperates with `set.def` via `set_minus_o_option` and `set_shellopts`.

## Integration role
- Main switch layer for non-POSIX Bash behavior toggles.
- Maintains readonly `BASHOPTS` string to expose enabled shopt features.
- Compatibility options influence parser/runtime semantics globally.

## Risks
- Large registry with many feature flags makes behavior platform/build dependent.
- Callback side effects (debug mode, compat level, restricted shell) can impact global execution semantics.
- Drift risk between `shopt_vars` defaults and `reset_shopt_options` initializer.

## Study notes
- Audit any newly added option for three sync points: registry entry, reset default, `BASHOPTS` behavior.
- Compatibility-level transitions deserve targeted regression tests.
