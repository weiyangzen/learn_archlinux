# Research: sources/arch-packaging/pacman/test/tap.sh

## Purpose
Provides a Bash TAP (Test Anything Protocol) helper library used by the `pacman` test suite to declare plans, record assertions, print diagnostics, and compute final test success/failure.

## Important Symbols / Config
- Global counters/state:
- `tap_planned`, `tap_run`, `tap_failed`, `tap_passed` (integer counters).
- `tap_todo` (string flag controlling TODO behavior and diagnostic stream selection).
- Core lifecycle functions:
- `tap_plan <n>`: emits `1..n` and sets planned test count.
- `tap_done_testing`: plans based on tests actually run.
- `tap_finish`: emits summary diagnostics and returns success only when `planned == run` and `failed == 0`.
- Result/flow helpers:
- `tap_ok <status> [name...]`: emits `ok`/`not ok`, updates counters, adds TODO marker, and prints source location for failures.
- `tap_skip <count> [reason...]`, `tap_skip_all [reason...]`, `tap_bail [reason...]`.
- Diagnostics and assertions:
- `tap_diag`, `tap_note` for TAP comments.
- `tap_is_str`, `tap_is_int` assertions with failure context.
- `tap_diff <got_file> <expected_file>` wraps `diff -u --label` and reports output as diagnostics.
- Internal utility:
- `_tap_print_reason <sep> [text...]` centralizes optional reason text formatting.

## Dependencies
- Bash features: arithmetic declarations, process substitution, `caller`, `[[ ... ]]` tests, here-strings.
- External command: `diff` for `tap_diff`.
- TAP consumer tooling (CI/test harness) parsing standard TAP lines and `#` comments.

## Integration Role
Serves as the shared assertion/reporting layer for shell-based tests in `sources/arch-packaging/pacman/test`, keeping output TAP-compliant so higher-level runners can aggregate results.

## Risks
- `tap_note` and related helpers call `printf -- "$@"`; if callers pass untrusted format strings, format expansion behavior can be surprising.
- `tap_is_int` uses `-eq`; non-integer values can produce shell test errors and noisy output paths.
- `tap_diff` assumes GNU-compatible `diff` flags (`--label`, `-u`); portability can vary on non-GNU environments.
- Global mutable state means accidental direct mutation in test scripts can corrupt counts/outcomes.

## Study Notes
- Failure diagnostics walk stack frames with `caller` and skip internal `tap_*` functions to report user-test line numbers.
- `tap_diag` routes to stdout during TODO mode (via `tap_note`) and stderr otherwise, helping TAP parsers treat TODO diagnostics consistently.
- `tap_finish` returns process status suitable for direct use in shell script exit decisions.
