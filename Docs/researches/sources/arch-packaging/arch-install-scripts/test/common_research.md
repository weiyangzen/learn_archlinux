# Research: `sources/arch-packaging/arch-install-scripts/test/common`

## Purpose
Shared Bash test harness for `arch-install-scripts` shell tests. It centralizes expectation helpers, assertion behavior, test counting/failure tracking, and standardized PASS/FAIL exit handling.

## Important Symbols / Config
- `fail`, `testcount`: global counters.
- `EXPECT_success()`: increments `testcount`; records failure when command returns non-zero.
- `EXPECT_failure()`: increments `testcount`; records failure when command unexpectedly succeeds.
- `ASSERT_streq()`: string equality assertion with line-number context via `$BASH_LINENO`; prints diagnostic to stderr.
- `TEST_start()`: installs `EXIT` trap to call `TEST_exit` with test name.
- `TEST_exit()`: clears trap, prints `PASS: <name>` or `FAIL: <name>`, exits 0/1 from aggregate failure state.
- `TEST_start "${0##*/test_}"`: auto-derives readable test name from filename prefix.

## Dependencies
- Runtime: `bash`.
- Shell builtins/operators: arithmetic expansion, traps, stderr diagnostics.
- Implicit contract: downstream test files source this script after any function providers they test.

## Integration Role
Provides consistent test semantics across individual test scripts like `test_mangle`, `test_option_twiddling`, and `test_valid_number_of_base`. It is the layer that turns plain shell commands into CI-friendly pass/fail tests with predictable output.

## Risks
- `ASSERT_streq()` only logs mismatch and does not increment `fail`; scripts that use only `ASSERT_streq` can still exit PASS even with failed assertions.
- Global mutable state (`fail`, `testcount`) is shared and can be accidentally modified by tests.
- Trap-based flow assumes no conflicting `EXIT` trap replacement by sourced code.

## Study Notes
- For robust assertions, either update `ASSERT_streq` to increment `fail` or wrap assertions with `EXPECT_*` style checks.
- The harness is intentionally minimal and portable for POSIX-like environments running Bash.
