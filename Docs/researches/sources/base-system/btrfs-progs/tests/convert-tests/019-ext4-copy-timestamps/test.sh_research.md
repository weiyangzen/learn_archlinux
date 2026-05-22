# Research: sources/base-system/btrfs-progs/tests/convert-tests/019-ext4-copy-timestamps/test.sh

## Purpose
This shell test validates that `btrfs-convert` preserves ext4 inode timestamps (`atime`, `mtime`, `ctime`) with full precision when converting an ext4 filesystem to btrfs.

## Important Symbols and Config
- `source "$TEST_TOP/common"`, `source "$TEST_TOP/common.convert"`: imports the btrfs-progs test harness utilities.
- `check_prereq btrfs-convert`: skips/fails early if converter is unavailable.
- `check_global_prereq mke2fs`: requires ext4 mkfs tool.
- `prepare_test_dev`, `convert_test_prep_fs ext4 mke2fs -t ext4 -b 4096`: provisions test block device and formats ext4 with 4 KiB blocks.
- `dumpe2fs ... | grep "Filesystem features"` and `grep -q extra_isize`: gate for extended inode timestamps support.
- `stat --format=%x|%y|%z`: captures pre-conversion access/modify/change timestamps.
- `convert_test_do_convert`: executes ext4 -> btrfs conversion.

## Dependencies
- Runtime tools: `btrfs-convert`, `mke2fs`, `dumpe2fs`, `stat`, `touch`, `grep`.
- Test framework state: `TEST_TOP`, `TEST_DEV`, `TEST_MNT`, `SUDO_HELPER`, and helper functions (`run_check*`, `_fail`, `_not_run`, mount/umount helpers).

## Integration Role
- Located in `convert-tests`, this case specifically covers metadata fidelity of converted inodes.
- It complements other conversion tests by focusing on precision-sensitive timestamp copying rather than data blocks or directory structure.
- The `extra_isize` gate avoids false negatives on ext4 configurations that cannot represent the full timestamp fields expected by the check.

## Risks and Observations
- Likely assertion bug: final ctime verification compares `%z` output against `$mtime` instead of `$ctime`:
  - `if [ "$time" != "$mtime" ]; then _fail "ctime ..."; fi`
- Typo-level issues in failure strings (`inoded`) do not affect behavior but may reduce report clarity.
- Timestamp equality is string-based; locale/format changes in `stat` output could make checks brittle across environments.

## Study Notes
- Test flow is: setup -> ext4 feature gate -> create file -> capture times -> unmount -> convert -> remount -> verify times.
- Precision intent is documented in header comment and feature gate choice.
- If extending this test, prefer comparing machine-stable timestamp formats (e.g., epoch+ns fields) to reduce formatting sensitivity.
