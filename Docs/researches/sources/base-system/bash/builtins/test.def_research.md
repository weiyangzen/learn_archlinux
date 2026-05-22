# test.def research

## Purpose
Implements `test` and `[` builtins as frontends to Bash expression evaluator.

## Important symbols and behavior
- `test_builtin`: converts `WORD_LIST` to argv (`make_builtin_argv`) and delegates to `test_command(argc, argv)`.
- Special bracket handling: when command name is `[` and closing `]` missing, reports `EX_BADUSAGE`.
- Semantics (file/string/arithmetic/logical operators) are documented in builtin docs; parsing/evaluation core resides in `test_command` implementation elsewhere.

## Dependencies
- `shell.h`, `execute_cmd.h`, `test.h`, `common.h`.

## Integration role
- Compact adapter bridging shell argument structures to historical test parser/evaluator.

## Risks
- Main risk is interface contract with external `test_command` parser and correctness of bracket edge handling.

## Study notes
- Deep semantic behavior should be reviewed in `test.c`/`test.h` parser sources, not in this wrapper.
