# Research: sources/base-system/btrfs-progs/tests/convert-tests/008-readonly-image/test.sh

## Purpose
This shell test validates a specific post-conversion invariant for `btrfs-convert`: when an ext filesystem is converted, the saved original image at `ext2_saved/image` must remain read-only from the mounted converted filesystem view.

## Important Symbols And Config
- `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: imports shared test harness functions, environment variables, and convert-specific helpers.
- `check_prereq btrfs-convert`, `check_global_prereq mke2fs`: enforces required tools before test execution.
- `setup_root_helper`, `prepare_test_dev`: initializes privilege escalation helper and test block device.
- `default_mke2fs="mke2fs -t ext4 -b 4096"`: defines FS creation command used by test helpers.
- `convert_test_preamble '' 'readonly image test' 16k "$default_mke2fs"`: test metadata and image sizing setup.
- `convert_test_prep_fs ext4 $default_mke2fs`: prepares an ext4 filesystem on the test device.
- `convert_test_do_convert`: performs the `btrfs-convert` action under test.
- Read-only assertion:
  - Attempts `dd if=/dev/zero of="$TEST_MNT/ext2_saved/image" bs=1M count=1` via `$SUDO_HELPER`.
  - Treats exit code `1` as expected failure (write denied).
  - Any other exit code is treated as failure with message: `after convert ext2_saved/image is not read-only`.
- `convert_test_post_rollback ext4`: rolls back converted image and validates cleanup path.

## Dependencies
- Runtime binaries: `btrfs-convert`, `mke2fs`, `dd`, mount/umount tooling from harness.
- Test harness contracts from `common` and `common.convert`:
  - Variables such as `TEST_TOP`, `TEST_MNT`, `SUDO_HELPER`.
  - Functions for setup, conversion flow, and rollback.
- Requires privileged operations (block device prep, mount, conversion, write attempt).

## Integration Role
This file is one targeted scenario in the `convert-tests` suite for `btrfs-progs`. It complements generic conversion coverage with a permission/immutability check around the preserved source filesystem image. It helps guard against regressions where conversion artifacts become writable and potentially corrupt provenance or rollback assumptions.

## Risks And Edge Cases
- Exit-code coupling: test assumes `dd` write failure returns exactly `1`; environment/tooling differences could return another non-zero code and trigger false negatives.
- Error-channel suppression: `&> /dev/null` discards stderr, reducing diagnosability when failures occur.
- Harness dependence: correctness relies on shared helper behavior; helper changes can alter semantics without local script changes.
- Privilege/path assumptions: if `SUDO_HELPER` or mount paths are misconfigured, test can fail for reasons unrelated to read-only enforcement.

## Study Notes
- Sequence is setup -> create ext4 -> convert -> mount -> assert write failure on `ext2_saved/image` -> unmount -> rollback verification.
- The test intentionally validates failure-path behavior (negative write test), not just successful conversion.
- For maintainers, broadening the check to `if [ $? -eq 0 ]` could reduce dependency on `dd`-specific error code behavior while preserving intent.
