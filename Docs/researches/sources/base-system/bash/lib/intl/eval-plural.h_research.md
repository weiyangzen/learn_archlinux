# Research: sources/base-system/bash/lib/intl/eval-plural.h
- Purpose: Evaluates parsed plural-expression ASTs at runtime.
- Important symbols/config: `plural_eval(const struct expression*, unsigned long int)` handles ops (`lor`, `land`, arithmetic, comparisons, ternary, variable `n`).
- Dependencies: `struct expression` / op enums from plural parser (`plural-exp.h`); optional SIGFPE handling via `INTDIV0_RAISES_SIGFPE`.
- Integration role: Used by `dcigettext` plural selection to choose translation variant index.
- Risks: Division/modulo by zero behavior differs by platform macro; malformed expression assumptions rely on parser guarantees.
- Study notes: Recursive evaluator with short-circuit for logical ops.
