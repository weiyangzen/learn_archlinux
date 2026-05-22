# Research: sources/base-system/btrfs-progs/tests/misc-tests/052-seed-dirty-log/test.sh

## Purpose
This test validates a negative safety condition in `btrfstune`: a filesystem image containing a dirty log must not allow setting the seed flag (`-S1`). The test ensures the tool rejects this state rather than mutating metadata unsafely.

## Important Symbols and Config
- `source "$TEST_TOP/common" || exit`
Loads shared test harness helpers and environment; hard dependency for execution.
- `check_prereq btrfstune`
Skips/fails early if `btrfstune` is unavailable.
- `image=$(extract_image "./dirty_log.img.xz")`
Materializes a test filesystem image from compressed fixture data.
- `run_mustfail "..." "$TOP/btrfstune" -S1 "$image"`
Core assertion: command must fail when attempting to set seeding on dirty-log filesystem.

## Dependencies
- Test harness variables/functions from `common`: `TEST_TOP`, `check_prereq`, `extract_image`, `run_mustfail`, `TOP`.
- Binary under test: `btrfstune` at `"$TOP/btrfstune"`.
- Fixture file: `dirty_log.img.xz` in the same directory.

## Integration Role
- Part of `btrfs-progs` misc-tests suite (`052-seed-dirty-log`).
- Guards against regression in fs-state validation logic before setting seed flag.
- Acts as a targeted contract test for error-path correctness.

## Risks
- Assertion checks only failure, not exact error text or errno; some behavioral drift could pass unnoticed.
- Relies on fixture fidelity: if image stops representing a dirty-log state, test signal weakens.
- External harness behavior (`extract_image`/cleanup) is implicit; failures there may look like product failures.

## Study Notes
- The test is intentionally minimal and focused: one fixture, one command, one must-fail expectation.
- `-S1` indicates setting the seed bit; this test confirms state gating before that operation.
- Directory naming (`052-...`) implies ordered suite membership and likely historical regression coverage.
