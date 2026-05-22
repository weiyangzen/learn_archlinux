# Research: sources/base-system/bash/examples/loadables/fltexpr.c

## Purpose
Implements `fltexpr` builtin: recursive-descent floating-point expression evaluator with variable assignment and math-function calls.

## Important Symbols/Config
- Token set includes arithmetic/logical/comparison/ternary/comma and pre/post inc/dec.
- Parser layers: `expcomma` -> `expassign` -> ... -> `exp0`.
- Evaluation entry: `fltexpr_evalexp`; builtin wrapper `fltexpr_builtin` with `-p` print option.
- Extensive math function registry `mathfuncs[]` mapping names to libm wrappers.
- Supports constants (`INF`, `NAN`, `PI`, `E`, `DBL_MIN`, `DBL_MAX`) and array-element assignments.

## Dependencies
- Bash expression/variable infrastructure, array APIs, longjmp error flow, `libm`.

## Integration Role
Adds floating-point arithmetic missing from Bash integer arithmetic engine while preserving shell-variable assignment semantics.

## Risks
- Complex recursive parser with global mutable state; easy to regress in corner cases.
- Error recovery relies on setjmp/longjmp and stack unwind correctness.
- Grammar intentionally diverges from full Bash arithmetic support; user expectations may mismatch.

## Study Notes
Most complex module in this set; treat as a thinly adapted arithmetic engine rather than a small utility builtin.
