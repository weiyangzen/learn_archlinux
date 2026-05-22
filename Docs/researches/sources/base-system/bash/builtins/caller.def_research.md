# Research: sources/base-system/bash/builtins/caller.def

Purpose: Implements debugger-oriented `caller` builtin for call-stack context output.

Important symbols/config:
- `caller_builtin`.
- Reads arrays `FUNCNAME`, `BASH_SOURCE`, `BASH_LINENO` (and optional loadable metadata).
- Output forms: no-arg (`line file`) vs numeric frame arg (`line function file`).

Dependencies:
- Marked `$DEPENDS_ON DEBUGGER`; behavior additionally gated by `ARRAY_VARS`.
- Uses array helper macros (`GET_ARRAY_FROM_VAR`) and numeric validation helpers.

Integration role:
- Exposes shell function stack metadata to scripts/tools.
- Shares internal stack-tracking arrays used by `source` and eval machinery.

Risks:
- Fails when arrays absent/empty; behavior varies across build configurations.
- Frame-index output requires coherent array synchronization across execution engine.

Study notes:
- Good reference for how builtin code safely accesses shell arrays and emits structured diagnostics.
