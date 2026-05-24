# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/018-multidevice-overflow/test.sh

Source group: `group-001111-496e8818837d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/018-multidevice-overflow/test.sh`

### Purpose
Validates that `mkfs.btrfs` refuses to create a multi-device filesystem when the aggregate `total_bytes` would overflow (using three 6 EiB sparse image files).

### Important Symbols / Configuration
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: skip/fail early if required binaries are unavailable.
- `setup_root_helper`, `prepare_test_dev`: prepare privileged execution and a scratch block device.
- `run_check_mkfs_test_dev`, `run_check_mount_test_dev`: create/mount a temporary Btrfs host FS for holding huge sparse image files.
- `truncate -s 6E "$TEST_MNT/img{1,2,3}"`: creates exabyte-scale sparse files.
- `run_mustfail ... "$TOP/mkfs.btrfs" -f "$TEST_MNT"/img[123]`: core assertion that mkfs must fail.

### Dependencies
- External tools: `mkfs.btrfs`, `btrfs`, `truncate`.
- Test framework functions from `common` (`run_check`, `run_mayfail_stdout`, `_not_run`, `_fail`, mount/umount helpers).
- Privilege wrapper via `$SUDO_HELPER`.
- Environment variables: `TEST_TOP`, `TOP`, `TEST_MNT`.

### Integration Role
Part of mkfs regression/limit testing in `btrfs-progs`; specifically guards against integer/size-overflow behavior in multi-device sizing logic by forcing extreme capacity inputs.

### Risks / Edge Cases
- Kernel/filesystem may not support creating 6 EiB sparse files (`EFBIG`); script handles this by marking `_not_run` when output includes “File too large”.
- String match on localized error text may be brittle in non-English locales.
- Relies on mounted temporary Btrfs space and correct cleanup (`run_check_umount_test_dev`) on both pass and early-not-run paths.

### Study Notes
- This is a negative test (expected mkfs failure), not a successful-format path.
- The temporary host Btrfs mount is used only to reliably host huge sparse image files.
- Good reference for how btrfs-progs tests classify infrastructure limitations (`_not_run`) vs actual test failures (`_fail`).

