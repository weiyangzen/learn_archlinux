# Research: sources/base-system/bash/builtins/eval.def

Purpose: Implements `eval` builtin front-end.

Important symbols/config:
- `eval_builtin` only.
- Uses `no_options` and then `evalstring(string_list(list), "eval", SEVAL_NOHIST|SEVAL_NOOPTIMIZE)`.

Dependencies:
- Delegates all heavy parsing/execution to `evalstring.c` infrastructure.

Integration role:
- Minimal glue that converts current word list into a single command string and executes it under controlled eval flags.

Risks:
- Security/quoting risks are inherent to `eval`; this file itself is thin but enables those semantics.

Study notes:
- Key behavior is mostly in shared eval engine (`parse_and_execute`, trap/return handling).
