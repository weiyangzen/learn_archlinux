# Research: `sources/base-system/btrfs-progs/tests/fuzz-tests/005-simple-dump-super/test.sh`

## Purpose
This script defines a fuzz-test harness entry for btrfs superblock inspection. It reuses shared test framework helpers, customizes image validation behavior, and runs checks against all fuzz corpus images in the test image directory.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports the shared btrfs test framework (env vars, helpers, runner functions).
- `check_prereq btrfs`: asserts the `btrfs` tool is available before test execution.
- `setup_root_helper`: prepares privilege escalation/root-helper plumbing required by the test framework.
- `check_image()`: local function override to redefine default image-check behavior from `common`.
- `run_mayfail "$TOP/btrfs" inspect-internal dump-super "$image"`: runs basic superblock dump and tolerates non-zero exit (expected for malformed fuzz inputs).
- `run_mayfail "$TOP/btrfs" inspect-internal dump-super -Ffa "$image"`: runs force/all-superblock variant to expand parser coverage on fuzzed images.
- `check_all_images "$TEST_TOP/fuzz-tests/images"`: iterates through the fuzz image corpus and applies `check_image` to each.

## Dependencies
- Runtime shell: `/bin/bash`.
- Shared framework file: `$TEST_TOP/common`.
- Built/available btrfs binary at `$TOP/btrfs`.
- Fuzz corpus directory: `$TEST_TOP/fuzz-tests/images`.
- Helper functions from framework: `check_prereq`, `setup_root_helper`, `run_mayfail`, `check_all_images`.

## Integration Role
- Sits within `btrfs-progs/tests/fuzz-tests` as a specialized test case (`005-simple-dump-super`).
- Integrates with the broader test runner via conventions in `common`.
- Contributes parser hardening/regression coverage for `inspect-internal dump-super` behavior across potentially corrupted images.

## Risks
- Uses `run_mayfail`, so crashes/signals may be surfaced only indirectly depending on framework assertions; silent tolerance can mask weak failure classification if upstream harness checks are minimal.
- Relies on external env (`$TEST_TOP`, `$TOP`) and framework semantics; misconfigured paths can cause false negatives or skipped coverage.
- `-Ffa` is aggressive parsing mode; if behavior changes in `btrfs` CLI flags, this test can degrade or become stale.

## Study Notes
- The key design choice is overriding `check_image` to ensure this test focuses only on two `dump-super` invocation modes.
- Exit path is explicit (`exit 0`), leaving pass/fail responsibility to helper routines and their internal status tracking.
- File metadata: ASCII executable shell script, 356 bytes.
