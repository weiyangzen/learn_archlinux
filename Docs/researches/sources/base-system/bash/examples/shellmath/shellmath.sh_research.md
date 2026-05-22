# Research: sources/base-system/bash/examples/shellmath/shellmath.sh

## Purpose
Core Bash library implementing decimal arithmetic (`add`, `subtract`, `multiply`, `divide`) using shell builtins and integer math decomposition.

## Important symbols/config
- Constants/maps:
  - `__shellmath_numericTypes` (`INTEGER`, `DECIMAL`)
  - `__shellmath_returnCodes` (`SUCCESS`, `FAIL`, `ILLEGAL_NUMBER`, `DIVIDE_BY_ZERO`)
  - boolean ints `__shellmath_true`, `__shellmath_false`
- Global state:
  - `__shellmath_isOptimized` toggles stdout-vs-storage usage model.
  - `__shellmath_didPrecalc` gates one-time setup.
  - `__shellmath_storage[]` hidden return-value channel.
- Public/semipublic function surface:
  - Error and setup: `_shellmath_getReturnCode`, `_shellmath_warn`, `_shellmath_precalc`
  - Return-value helpers: `_shellmath_setReturnValue(s)`, `_shellmath_getReturnValue(s)`
  - Parsing/formatting: `_shellmath_validateAndParse`, `_shellmath_numToScientific`
  - Arithmetic: `_shellmath_add`, `_shellmath_subtract`, `_shellmath_multiply`, `_shellmath_divide`
  - Overflow/precision helpers: `_shellmath_reduceOuterPairs`, `_shellmath_reduceCrossPairs`, `_shellmath_rescaleValue`, `_shellmath_round`

## Dependencies
- Bash-specific features: associative arrays, arithmetic expansion, regex capture, `mapfile`-compatible semantics in callers.
- No external calculators (`bc`, `awk`) in core path.
- Test and demo scripts depend directly on globals and helper routines, not only arithmetic entrypoints.

## Integration role
- Functional heart of the package; all demos/tests source this file.
- Provides both conventional subshell capture and optimized in-memory return passing.
- Handles scientific notation normalization, sign handling, carry/borrow logic, and finite-precision rescaling for overflow avoidance.

## Risks
- Extensive global mutable state; not thread-safe and can leak across sourced scripts.
- Uses `eval` for simulated pass-by-reference, which increases injection risk if variable names are untrusted.
- Precision is finite and architecture-dependent (`__shellmath_precision` inferred from integer overflow probing).
- Divide/multiply rely on truncation/rescaling heuristics; edge precision/rounding behavior can differ from arbitrary-precision tools.

## Study notes
- Design pattern: parse to `(integerPart, fractionalPart, sign, type)` then apply integer operations with controlled base-10 handling.
- Multiplication uses distributive decomposition plus overflow-prevention pruning.
- Division converts to integer division by rescaling and appends additional digits via remainder re-division.
- Optimized mode is essential for performance-sensitive loops because it avoids command substitution overhead.
