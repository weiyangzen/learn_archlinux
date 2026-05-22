# Research: sources/base-system/bash/builtins/evalfile.c

Purpose: Reads file content (or mapped fd), validates/preprocesses it, and executes via parser/eval engine (`source`, startup, fc paths).

Important symbols/config:
- Core internal: `evalfile_internal(filename, flags)` with `FEVAL_*` bitmask controls.
- Public APIs: `maybe_execute_file`, `force_execute_file`, `source_file`, `fc_execute_file`.
- Global execution-depth tracker: `sourcelevel`.
- Handles retry-on-EINTR, regular-file checks, binary/null-byte heuristics, unwind-protect setup, and return-catch logic.

Dependencies:
- Integrates with parser/executor/trap/history and function metadata arrays (`FUNCNAME`, `BASH_SOURCE`, `BASH_LINENO`, optional debugger arrays).
- Uses `parse_and_execute` with derived `SEVAL_*` flags.

Integration role:
- Backbone for `source`/`.` semantics and startup/logout script execution.
- Maintains stack metadata and trap/job-notification state across nested file execution.

Risks:
- Dense state-management with many global counters and unwind paths; failure handling must stay balanced.
- File-content sanitation (null stripping and binary checks) includes heuristics that may affect edge-case inputs.

Study notes:
- Critical to script-loading semantics; changes need regression coverage around traps, returns, and sourced-call stacks.
