# Research: sources/base-system/btrfs-progs/tests/convert-tests/012-reiserfs-large-hole-extent/test.sh

## Purpose
This test is a focused regression check for `btrfs-convert` handling a ReiserFS file that contains a very large sparse-hole extent. It creates a ReiserFS test image, writes a 1 MiB data block at a large offset (`seek=1024` MiB), unmounts, and converts to Btrfs to ensure conversion does not fail on the hole layout.

## Important Symbols / Configuration
- `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: imports shared test framework helpers.
- `check_kernel_support_reiserfs`: gates test execution on kernel ReiserFS support.
- `check_prereq btrfs-convert` and `check_global_prereq mkreiserfs`: validates required tools.
- `setup_root_helper`, `prepare_test_dev`: prepares privileged execution and test block device.
- `default_mkfs="mkreiserfs -b 4096"`: defines ReiserFS mkfs command with 4 KiB block size.
- `convert_test_preamble '' 'large hole extent test' 16k "$default_mkfs"`: initializes convert test context and a small image size profile (`16k` argument in framework terms).
- `convert_test_prep_fs reiserfs $default_mkfs`: formats and mounts ReiserFS test FS.
- `run_check $SUDO_HELPER dd if=/dev/zero of="$TEST_MNT/file" bs=1M count=1 seek=1024`: writes one 1 MiB extent after a 1 GiB logical gap, creating a large sparse hole.
- `run_check_umount_test_dev`, `convert_test_do_convert`: unmounts then executes conversion flow.

## Dependencies
- Internal test harness functions from `common` and `common.convert`.
- External tools/utilities:
  - `btrfs-convert`
  - `mkreiserfs`
  - `dd`
  - mount/umount + privilege helper (`$SUDO_HELPER`)
- Runtime capability: kernel must include ReiserFS support.

## Integration Role
- Located under Btrfs-progs convert tests (`convert-tests/012-*`), indicating a numbered regression scenario in the conversion suite.
- Acts as a narrow, fast “pinpoint” test (explicitly noted in comments) rather than exhaustive validation.
- Protects against regressions in extent/hole mapping logic during ReiserFS-to-Btrfs conversion.

## Risks / Limitations
- Comment explicitly states no checksum verification and no option matrix coverage, so correctness confidence is limited to conversion success/path viability.
- Depends on ReiserFS support, which may be unavailable in modern kernels/configurations; test may be skipped in many environments.
- Uses privileged operations and test device setup; failures can come from environment setup rather than conversion logic.
- Sparse-hole behavior relies on `dd` semantics and filesystem handling; subtle platform differences could affect reproducibility.

## Study Notes
- Key test condition is `count=1` with `seek=1024` at `bs=1M`, which yields minimal written data but a large logical hole.
- The test’s design suggests historical or potential converter issues with large hole extents in source metadata.
- If extending coverage, likely next steps would include post-conversion data/extent verification and additional hole sizes/files.
