# Research: sources/base-system/btrfs-progs/tests/misc-tests/036-receive-dump-invalid-stream/test.sh

## Purpose
This test is a regression guard for `btrfs receive --dump` when parsing an invalid receive stream. It ensures the command fails instead of looping indefinitely, including when `--max-errors` is explicitly set.

## Important Symbols / Config
- `source "$TEST_TOP/common" || exit`: loads shared btrfs-progs test harness helpers and environment.
- `check_prereq btrfs`: skips/fails early if required btrfs tooling is unavailable.
- `run_mustfail "..." <cmd>`: assertion helper that requires command failure.
- `"$TOP/btrfs" receive --dump`: command under test.
- `-E 1` and `-E 10`: exercises `--max-errors` interaction with `--dump`.
- `printf 'btrfs-stream\0\0\0\0\0' | ...`: feeds a deliberately malformed/truncated stream payload.

## Dependencies
- Bash interpreter.
- Test harness from `tests/common` (via `TEST_TOP/common`) providing `check_prereq`, `run_mustfail`, and path vars such as `TOP`.
- Built btrfs binary expected at `$TOP/btrfs`.

## Integration Role
- Located under `tests/misc-tests`, this script contributes negative-path coverage for stream-receive parsing.
- It specifically protects behavior referenced by the in-file bug link (`bugzilla.kernel.org` issue 200085).
- In CI, it acts as a fast safety check that parser error handling remains terminating and failure-oriented.

## Risks
- Coverage is narrow: one malformed byte sequence pattern only.
- Assertions check fail/non-fail, not exact exit code or diagnostic text.
- No explicit timeout in the script itself; it depends on outer harness/runtime controls to catch hangs.

## Study Notes
- The core contract under test is termination plus failure across default and bounded-error settings.
- The ordering concern in comments (`--dump` with `--max-errors`) implies prior parser/control-flow coupling that this test now locks down.
- A future extension could add more malformed stream variants to broaden parser robustness confidence.
