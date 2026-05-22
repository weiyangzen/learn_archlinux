# Research: `sources/base-system/bash/arrayfunc.h`

## Purpose
Declares high-level array semantic APIs and flag contracts used by parsing/expansion/assignment code.

## Important symbols/config
- `array_eltstate_t` captures typed element context (`ARRAY_SCALAR`, `ARRAY_INDEXED`, `ARRAY_ASSOC`, plus subtype/key/index/value).
- Value-expansion flags: `AV_*` (`AV_ALLOWALL`, `AV_NOEXPAND`, `AV_ASSIGNRHS`, etc.).
- Reference-validation flags: `VA_*`.
- Public APIs for assignment, binding, unbinding, value retrieval, and formatting.
- Inline flag translators between assignment and value/reference domains.

## Dependencies
- Requires `variables.h` before inclusion (for `SHELL_VAR`, flags).
- Conditionals for `ARRAY_VARS` and `ASS_NOEXPAND`-related feature macros.

## Integration role
Defines interoperability contract between parser/builtins and `arrayfunc.c` internals without exposing implementation code.

## Risks
- Flag misuse by callers can silently alter semantics.
- Conditional no-op flag definitions when `ARRAY_VARS` is off can hide integration mistakes at compile time.

## Study notes
- Keep a quick map of `ASS_*` -> `AV_*`/`VA_*` conversions when debugging assignment behavior.
