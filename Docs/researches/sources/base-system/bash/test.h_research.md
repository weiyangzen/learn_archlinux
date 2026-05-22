# Research: `sources/base-system/bash/test.h`

## Purpose
Public interface for conditional test evaluation (`test.c`), exposing operator check helpers and entrypoints for builtin/conditional execution.

## Important symbols and config
- Flag bits for binary evaluation:
  - `TEST_PATMATCH` (pattern compare)
  - `TEST_ARITHEXP` (evaluate arithmetic expressions)
  - `TEST_LOCALE` (locale-aware collation)
  - `TEST_ARRAYEXP` (array subscript expansion context)
- Exported functions:
  - `test_unop`, `test_binop`
  - `cond_test`
  - `test_command`

## Dependencies
- Includes `stdc.h`; consumers require shell type definitions from broader include graph.
- Used by parser/executor/builtins that need test-operator detection or execution.

## Integration role
- Acts as stable boundary between conditional parsing/execution code and the detailed implementation in `test.c`.

## Risks and edge cases
- Callers must pass correct flags to `cond_test`; wrong mode changes semantics (pattern, locale, arithmetic handling).
- Header is intentionally small, so behavioral assumptions must be verified in `test.c` for compatibility-sensitive paths.

## Study notes
- Use this file as quick map of supported execution modes before tracing into evaluator internals.
