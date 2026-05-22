# Research: `sources/base-system/btrfs-progs/tests/cli-tests/001-btrfs/test.sh`

## Purpose
This shell test validates top-level `btrfs` CLI behavior in `btrfs-progs`, focusing on command availability, help/version option handling, log-level flags, and option parsing edge cases for a representative subcommand (`filesystem df`).

## Important Symbols / Config
- `source "$TEST_TOP/common" || exit`: imports shared test framework helpers and environment.
- `check_prereq btrfs`: skips/fails early unless `btrfs` prerequisite is available.
- `$TOP/btrfs`: tested binary path; all invocations target this compiled/local binary, not system `PATH`.
- Helper APIs from common harness:
- `run_check`: command must succeed.
- `run_mayfail`: command may fail without failing test.
- `run_mustfail`: command must fail; failure message supplied.
- `run_check_stdout ... | grep -q ...`: assert stdout contains expected usage text.
- `_fail`: explicit test failure for unmet content assertions.

## Dependencies
- Runtime test harness from `tests/cli-tests/common` (via `$TEST_TOP/common`).
- `btrfs` executable at `$TOP/btrfs`.
- Standard shell tooling: `grep`.
- Implicit environment wiring done by higher-level test runner (`TEST_TOP`, `TOP`).

## Integration Role
- Acts as an early CLI contract test in `tests/cli-tests/001-btrfs`.
- Verifies that global options (`--help`, `--version`, `--log`, verbosity/quiet shorthands) behave consistently before deeper functional tests run.
- Guards regression surface for argument parsing precedence and acceptance/rejection of options around subcommands.

## Risks / Fragility
- Usage text matching uses `grep -q 'usage.*filesystem df'`; formatting/case changes could break test despite functional correctness.
- Relies on exact parser behavior for mixed-option ordering (`filesystem df -H --help /` and `--help -H /`), which may vary if CLI parser rules evolve.
- Negative assertions (`run_mustfail`) can be sensitive if exit-code conventions change.

## Study Notes
- Line 9 intentionally permits bare `btrfs` invocation failure (`run_mayfail ... || true`), documenting expected non-zero behavior without aborting test.
- The script explicitly checks both long and shorthand log controls:
  - `--log=default|info|verbose|debug|quiet`
  - `-vv`, `-vvv`, `-vvvv`, `-q`
- Invalid log level (`--log=invalid`) is a required hard failure.
- `filesystem df -v` is expected to be rejected as unrecognized, confirming strict option validation for that subcommand.
