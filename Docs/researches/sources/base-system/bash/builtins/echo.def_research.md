# Research: sources/base-system/bash/builtins/echo.def

Purpose: Implements `echo` builtin with optional System V / XPG backslash semantics.

Important symbols/config:
- `echo_builtin`.
- Compile-time mode controls: `V9_ECHO`, `DEFAULT_ECHO_TO_XPG`, `STRICT_POSIX`.
- Runtime switch: global `xpg_echo` and options `-n`, optionally `-e/-E`.
- Escape processing via `ansicstr` when V9 behavior enabled.

Dependencies:
- Uses `sh_chkwrite` for write-error normalization and `QUIT` checkpoints.

Integration role:
- User-visible text output primitive with historically sensitive portability behavior.

Risks:
- Option parsing intentionally permissive/legacy, may surprise scripts expecting strict POSIX `echo` behavior.
- Locale/terminal/output encoding implications are delegated to lower layers.

Study notes:
- For script reliability, project docs should still recommend `printf` over `echo` in ambiguous escape scenarios.
