# Research: sources/base-system/btrfs-progs/tests/fsck-tests/032-corrupted-qgroup/test.sh

## Purpose
Defines fsck test `032-corrupted-qgroup` behavior: verify that `btrfs check` fails on a corrupted qgroup image, then verify `--repair --force` succeeds to ensure recoverability.

## Important Symbols / Config
- Shebang: `#!/bin/bash`
- Harness import: `source "$TEST_TOP/common" || exit`
- Prerequisite gate: `check_prereq btrfs`
- Local function: `check_image()`
- Failure assertion: `run_mustfail "btrfs check failed to detect qgroup corruption" "$TOP/btrfs" check "$1"`
- Repair assertion: `run_check "$TOP/btrfs" check --repair --force "$1"`
- Entry point: `check_all_images` (provided by harness)

## Dependencies
- Test framework helpers from `tests/common` (via `$TEST_TOP/common`): `check_prereq`, `run_mustfail`, `run_check`, `check_all_images`.
- Environment variables from harness: `$TEST_TOP`, `$TOP`.
- Built `btrfs` binary at `$TOP/btrfs`.
- Local image fixture(s), specifically `qgroup_corrupted.img` in this directory.

## Integration Role
- This script is one case in `btrfs-progs` fsck-tests suite and contributes negative-path coverage for qgroup integrity checks.
- `check_all_images` allows the case to scale if multiple image fixtures exist in the directory.

## Risks
- Comment block mentions orphan item handling, but implementation targets qgroup corruption; mismatch can mislead maintainers.
- `run_mustfail` only checks command failure; if failure reason changes due to unrelated bug, first assertion may still pass. The follow-up repair check partially mitigates this.
- Repair behavior may vary across versions/features; flaky outcomes can occur if runtime kernel/userspace expectations drift.

## Study Notes
- The two-step pattern (must fail, then must repair) is deliberate to distinguish detection from recoverability.
- For triage, inspect harness definitions of `run_mustfail` and `run_check` to understand exact exit-code and output checks.
