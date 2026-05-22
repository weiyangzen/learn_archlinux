# Research: sources/base-system/bash/examples/functions/ksh-compat-test
- Purpose: Overrides `test` and `[` to perform arithmetic expansion on numeric comparison operands, emulating ksh behavior.
- Important symbols/config: Wrapped `test`/`[` detect `-lt/-gt/-eq/-ne/-le/-ge`; converts operands using `$((...))`; includes sample calls with `q=7`.
- Dependencies: Bash function shadowing of builtins, arithmetic expansion, `builtin` dispatch.
- Integration role: Experimental compatibility shim for legacy scripts expecting implicit arithmetic interpretation.
- Risks: Redefining core conditionals can alter semantics globally and break scripts relying on original parsing rules.
- Study notes: Better treated as targeted compatibility lab than always-on shell profile logic.
