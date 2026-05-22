# Research: sources/base-system/bash/builtins/common.h

Purpose: Shared builtin header defining macros, flags, externs, and cross-file interfaces for builtins subsystem.

Important symbols/config:
- Option/help macros: `ISOPTION`, `ISHELP`, `CHECK_HELPOPT`, `CASE_HELPOPT`.
- Evaluation flags: `SEVAL_*` for `parse_and_execute`/`parse_string` behavior.
- Command description flags: `CDESC_*` shared by `command` and `type`.
- Job lookup flags: `JM_*`.
- Extensive extern surface for builtin APIs, cross-file globals (`breaking`, `loop_level`, `sourcelevel`, etc.).

Dependencies:
- Depends on core shell types (`WORD_LIST`, `SHELL_VAR`, `COMMAND`, etc.) and feature guards.

Integration role:
- Contract layer tying together generated `.def` outputs and shared C helpers.
- Encodes conventions used uniformly across builtin implementations.

Risks:
- Large shared interface means signature/macro changes can cascade across many compilation units.
- Macro-based control flow (`CHECK_HELPOPT`) can hide returns and affect readability.

Study notes:
- Best entry point for mapping builtin helper APIs and execution/eval flag semantics.
