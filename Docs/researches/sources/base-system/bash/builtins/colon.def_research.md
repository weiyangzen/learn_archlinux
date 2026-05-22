# Research: sources/base-system/bash/builtins/colon.def

Purpose: Implements trivial status builtins `:`, `true`, and `false`.

Important symbols/config:
- `colon_builtin` returns success (`0`), `false_builtin` returns failure (`1`).
- Metadata maps both `:` and `true` to same implementation.

Dependencies:
- Minimal shell dependencies; included for builtin table generation consistency.

Integration role:
- Fundamental no-op/status primitives used pervasively in scripts and control constructs.

Risks:
- Low implementation risk; behavior is intentionally minimal and stable.

Study notes:
- Useful baseline for generated `.def` structure without option parsing overhead.
