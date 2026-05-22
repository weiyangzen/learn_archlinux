# Research: `sources/base-system/bash/test.c`

## Purpose
Implementation of Bash `test`/`[` semantics and conditional primitive evaluation. Contains recursive-descent parsing, unary/binary operator evaluation, file tests, numeric/string comparisons, and POSIX argument-count dispatch.

## Important symbols and config
- Core parse/eval flow:
  - Grammar functions: `expr`, `or`, `and`, `term`.
  - Arity dispatch: `posixtest`, `two_arguments`, `three_arguments`.
- Operator helpers:
  - Unary: `unary_operator` -> `unary_test`.
  - Binary: `binary_operator` -> `binary_test`.
  - Operator validation: `test_unop`, `test_binop`.
- Comparison engines:
  - `filecomp` (`-nt`, `-ot`, `-ef`) with `stat`/timespec logic.
  - `arithcomp` (`-eq`, `-ne`, etc.) using `valid_number` or `evalexp` for conditional arithmetic-expression mode.
  - `patcomp` for pattern matching (`strmatch`) when enabled.
- Error handling model:
  - Uses `setjmp_nosigs`/`sh_longjmp` (`test_exit_buf`) to centralize syntax/type errors.
  - `TEST_ERREXIT_STATUS` is `2` for parse/usage errors.
- Compatibility and behavior toggles:
  - `posixly_correct` and `shell_compatibility_level` alter parsing and string-collation behavior.
  - `COND_COMMAND` enables `cond_test` entrypoint.
  - Optional `PATTERN_MATCHING` for `=~`/`!~` in this source variant.

## Dependencies
- Pulls in shell runtime for variables/options and arithmetic expansion (`shell.h`, `builtins/common.h`, path/stat helpers, `glob/strmatch.h`).
- Depends on current shell state (`current_user`, array/variable helpers, compatibility flags).

## Integration role
- Backing implementation for builtins that execute test conditions and for conditional command evaluation path (`cond_test`).
- Serves as canonical semantics for unary/binary test operators in this tree.

## Risks and edge cases
- Subtle POSIX vs Bash-compat behavior around argument counting, locale collation (`<`/`>`), and parenthesized forms.
- `-t` parsing has special fallback behavior in non-POSIX mode and can produce integer errors.
- Array/nameref checks in `-v`/`-R` depend on build flags and variable visibility, making behavior version/config-sensitive.
- Error path relies on longjmp; embedding callers must preserve expected jump context.

## Study notes
- For condition bugs, first determine whether path is `test_command` or `cond_test`, then inspect operator validation and flag mode.
- Validate expected status codes separately for evaluation false vs syntax/usage error.
