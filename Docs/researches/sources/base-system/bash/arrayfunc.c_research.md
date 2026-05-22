# Research: `sources/base-system/bash/arrayfunc.c`

## Purpose
Implements high-level shell-variable array/associative-array semantics: conversion, assignment parsing, subscript expansion, element binding/unsetting, and expansion-time value extraction.

## Important symbols/config
- Globals: `int array_expand_once`, `const char * const bash_badsub_errmsg`.
- Variable conversion/copy: `convert_var_to_array`, `convert_var_to_assoc`, `arrayvar_copyval`.
- Assignment pipeline: `assign_array_element[_internal]`, `assign_array_from_string`, `assign_compound_array_list`, `assign_array_var_from_string`.
- Parsing/validation helpers: `array_variable_name`, `array_variable_part`, `tokenize_array_reference`, `valid_array_reference`, `array_expand_index`.
- Expansion/value APIs: `array_value`, `get_array_value`, `array_keys`.
- Quoting helpers for compound assignments.

## Dependencies
- `variables`/`SHELL_VAR` attribute system, nameref handling, readonly/noassign checks.
- Low-level backends: `array.c` and `assoc.c` APIs.
- Expansion/eval engine (`expand_subscript_string`, `expand_arith_string`, `evalexp`, word expansion utilities).

## Integration role
Central bridge between shell syntax (`name[sub]=value`, compound assignments, `${arr[@]}`) and storage backends. This file enforces most user-visible array semantics and compatibility behavior.

## Risks
- High cyclomatic complexity; assignment and expansion paths depend on many flag combinations (`ASS_*`, `AV_*`, `VA_*`).
- Error/longjmp interactions (`array_expand_index` -> `evalexp`) can surprise callers during failure paths.
- Backward-compatibility branches (e.g., unsetting `*`/`@` behavior by compatibility level) increase regression surface.

## Study notes
- Start with `assign_array_element` and `array_value_internal`; they cover most operational semantics.
- Track flag conversions (`convert_*_flags_*`) to understand why callers see different behavior with same syntax.
