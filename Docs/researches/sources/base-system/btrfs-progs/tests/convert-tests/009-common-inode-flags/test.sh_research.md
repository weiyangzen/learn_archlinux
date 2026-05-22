# Research: sources/base-system/btrfs-progs/tests/convert-tests/009-common-inode-flags/test.sh

## Purpose
This shell test validates that `btrfs-convert` preserves common ext inode flags when converting an ext4 filesystem to btrfs. It specifically checks that flags set by `chattr` before conversion are observable via `lsattr` after conversion.

## Important Symbols and Config
- `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: imports shared test harness functions and conversion helpers.
- `check_prereq btrfs-convert`: requires the conversion binary in test environment.
- `check_global_prereq mke2fs|lsattr|chattr`: ensures host tools exist.
- `setup_root_helper`, `prepare_test_dev`: prepares privileged execution and scratch block device.
- `default_mke2fs="mke2fs -t ext4 -b 4096"`: fixed ext4 mkfs template with 4 KiB block size.
- `convert_test_preamble ... 16k ...` + `convert_test_prep_fs ext4 ...`: initializes a small (16 KiB) ext4 test filesystem.
- `run_check $SUDO_HELPER chattr +aAdSi "$TEST_MNT/flag_test"`: sets append-only/no-dump/sync/indexed(?)/dirsync-related attributes on a test file before conversion.
- `convert_test_do_convert`: runs the actual ext4->btrfs conversion.
- `run_check_stdout lsattr ... | cut -f1 -d\  | grep "[aAdiS]" -q`: post-conversion assertion that at least one expected flag character appears in the attribute field.
- `_fail "no common inode flags are copied after convert"`: explicit failure path and cleanup (`rm tmp_output`) when assertion fails.

## Dependencies
- Test harness scripts and variables from `common` / `common.convert`.
- External binaries: `btrfs-convert`, `mke2fs`, `lsattr`, `chattr`, plus mount/umount utilities used by harness.
- Requires privileged operations (`$SUDO_HELPER`) and loop/device-backed test storage.

## Integration Role
- Part of `btrfs-progs` convert test suite (`convert-tests/009-common-inode-flags`).
- Acts as a regression test for metadata fidelity across conversion boundaries.
- Complements other convert tests by targeting inode attribute propagation rather than data/layout correctness.

## Risks and Weak Points
- Assertion is permissive: grep for `[aAdiS]` only proves one matching flag exists, not full one-to-one preservation of all set flags.
- Output parsing depends on `lsattr` format (`cut -f1 -d\ `). Format drift or locale differences could create false negatives/positives.
- Uses very small filesystem size (`16k`), which is fast but may not cover broader edge cases for inode flag handling.
- Relies on root helper and host tool behavior, so environment differences can affect reproducibility.

## Study Notes
- Test sequence: create ext4 -> set inode flags -> unmount -> convert -> remount -> verify flags.
- Good candidate for strengthening by comparing exact expected flag set before/after conversion.
- Presence of `fail=0` is unused locally; failure flow is handled by harness helpers and explicit `_fail` check.
