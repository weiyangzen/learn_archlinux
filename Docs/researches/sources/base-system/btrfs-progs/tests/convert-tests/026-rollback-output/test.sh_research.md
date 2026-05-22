# Research: sources/base-system/btrfs-progs/tests/convert-tests/026-rollback-output/test.sh

## Purpose
This test validates that `btrfs-convert --rollback` prints the expected saved-image filename (`ext2_saved/image`) during rollback after an ext4-to-btrfs conversion flow.

## Important symbols and config
- `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: imports shared test harness functions and convert-specific helpers.
- `setup_root_helper`, `prepare_test_dev`: initializes privileged execution path and disposable test block device.
- `check_global_prereq mkfs.ext4`: ensures ext4 mkfs tool exists before running.
- `check_prereq btrfs-convert`, `check_prereq btrfs`: gates execution on required btrfs tools.
- `convert_test_prep_fs ext4 mke2fs -t ext4 -b 4096`: creates ext4 filesystem with 4 KiB block size for conversion input.
- `run_check_umount_test_dev`: enforces unmounted device state before conversion.
- `convert_test_do_convert`: performs `btrfs-convert` test conversion.
- `run_check_stdout "$TOP/btrfs-convert" --rollback "$TEST_DEV" | grep -q "ext2_saved/image"`: asserts rollback output includes expected filename path.
- `_fail "rollback filename output is corruptedd"`: explicit test failure message on mismatch (contains typo: `corruptedd`).

## Dependencies
- Bash runtime (`#!/bin/bash`).
- Harness environment variables: `TEST_TOP`, `TOP`, `TEST_DEV`.
- Shared scripts: `common`, `common.convert` under test tree.
- System tools: `mkfs.ext4`/`mke2fs`, `btrfs-convert`, `btrfs`, and `grep`.
- Privileged/block-device-capable test environment.

## Integration role
- Located in `btrfs-progs` convert test suite as case `026-rollback-output`.
- Acts as a regression guard for user-visible rollback messaging, not just rollback success/failure.
- Ensures output compatibility expected by downstream test logic, docs, or operators parsing rollback output.

## Risks and observations
- Assertion is string-fragile: output wording/path formatting changes can fail test even if rollback behavior remains correct.
- The expected token `ext2_saved/image` is ext2-named while source FS is ext4; this likely reflects internal convert naming conventions and can surprise maintainers.
- Failure message typo (`corruptedd`) reduces professionalism/searchability in CI logs.
- Depends on side effects and helpers in sourced harness files; behavior cannot be fully understood in isolation.

## Study notes
- Execution sequence is: prepare environment -> create ext4 FS -> convert -> rollback -> grep output.
- This test checks stdout content only; it does not independently verify on-disk rollback state in this file.
- If future changes intentionally alter rollback messaging, update this test in lockstep with expected CLI output contract.
