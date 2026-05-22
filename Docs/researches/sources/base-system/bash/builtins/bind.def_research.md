# Research: sources/base-system/bash/builtins/bind.def

Purpose: Generated implementation of `bind` builtin for readline keymaps, bindings, variables, and `-x` shell-command hooks.

Important symbols/config:
- `bind_builtin` plus helpers: `query_bindings`, `unbind_command`, `unbind_keyseq`.
- Flag bitmask set (`LFLAG`, `PFLAG`, `VFLAG`, `XFLAG`, etc.) and `BIND_RETURN` cleanup macro.
- Supports map selection (`-m`), init file read (`-f`), bind/unbind/query/list operations.

Dependencies:
- Compile gated by `READLINE`.
- Direct readline/history APIs (`rl_*`), plus Bash readline adapters in `bashline.h`.
- Uses unwind framework to restore `rl_outstream` and keymap state reliably.

Integration role:
- Main shell-facing control point for readline runtime configuration.
- Synchronizes Bash’s `bind -x` command map with readline keyseq changes.

Risks:
- Option combinations are noted as not fully exclusive-validated (comment in source).
- Behavior depends heavily on readline internals and compatibility level gates.

Study notes:
- Strong example of Bash unwind-protect patterns around mutable global library state.
