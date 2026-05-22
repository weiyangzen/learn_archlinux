# Research: sources/base-system/bash/expr.c

## Purpose
`expr.c` implements Bash arithmetic evaluation (`$((...))`, `((...))`, `let`) via a recursive-descent parser over `intmax_t`. It handles tokenization, precedence, variable/array reference evaluation, assignment operators, and arithmetic error reporting.

## Important Symbols and Config
- External entrypoint:
  - `evalexp(const char *expr, int flags, int *validp)`
- Parser stack/context:
  - `EXPR_CONTEXT`, `expr_stack`, `expr_depth`, `MAX_EXPR_RECURSION_LEVEL`
  - push/pop/unwind helpers: `pushexp`, `popexp`, `expr_unwind`
- Tokenization and grammar layers:
  - lexer: `readtok`, token constants (`EQEQ`, `LAND`, `POWER`, `PREINC`, etc.)
  - precedence chain: `expcomma -> expassign -> expcond -> ... -> exp0`
- Value and lvalue handling:
  - `struct lvalue` + `expr_streval`
  - assignment binding helpers: `expr_bind_variable`, `expr_bind_array_element`
- Numeric conversion:
  - `strlong` supports `base#value` (2..64) and 0/0x prefixes.
- Feature macros:
  - `ARRAY_VARS`, `ARRAYS`, `STRICT_ARITH_PARSING`, `EXP_EXPANDED`

## Dependencies
- Depends on shell variable subsystem (`find_variable`, `bind_int_variable`, array APIs), trap/top-level jump machinery, locale/error infrastructure, and arithmetic expansion helpers.
- Integrates with command execution context through `this_command_name`, `set_exit_status`, and top-level jump behavior.

## Integration Role
- Shared arithmetic engine for builtins and parser constructs.
- Executes nested evaluations when variables contain arithmetic text; protects recursion with explicit depth caps and context stack.
- Honors shell options/compatibility level (notably array expansion behavior and parsing strictness).

## Risks and Sharp Edges
- Heavy global mutable parser state (`curtok`, `tokstr`, `tp`, `noeval`) makes reentrancy sensitive.
- Extensive `longjmp` error exits require careful memory and context unwind correctness.
- Overflow is generally unchecked by design (except explicit divide/mod zero and some min/-1 handling), so behavior is implementation-constrained.
- Array and nameref resolution inside arithmetic expressions can trigger side effects and compatibility corner cases.

## Study Notes
- To debug precedence issues, trace from `expassign` downward; for token problems, inspect `readtok` first.
- `noeval` short-circuiting is critical for conditional/logical operators and must remain balanced.
- `validp` from `evalexp` is the caller-safe indicator after parse/eval faults.
