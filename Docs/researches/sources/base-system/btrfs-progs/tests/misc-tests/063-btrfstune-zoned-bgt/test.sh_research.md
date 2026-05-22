# Research: sources/base-system/btrfs-progs/tests/misc-tests/063-btrfstune-zoned-bgt/test.sh

## Purpose
This test validates `btrfstune` feature conversion behavior on a **zoned block device** by exercising both directions of block-group-tree migration:
- legacy extent-tree layout -> block-group-tree (`--convert-to-block-group-tree`)
- block-group-tree -> legacy extent-tree (`--convert-from-block-group-tree`)

It additionally confirms the filesystem remains mountable and writable after each conversion step.

## Important Symbols / Configuration
- `source "$TEST_TOP/common"`: imports shared btrfs-progs test harness functions and environment.
- `setup_root_helper`, `prepare_test_dev`: initialize privileged execution and generic test-device context.
- `nullb="$TEST_TOP/nullb"`: helper script/binary for null_blk-backed zoned test devices.
- Zoned device geometry:
  - `size=128` (MiB)
  - `zone=4` (MiB per zone)
  - comment notes expected 32 zones.
- `TEST_DEV="$dev"`: binds newly created zoned null device into harness mount helpers.

Core command sequence:
1. `mkfs.btrfs -O ^block-group-tree` to force non-BGT initial format.
2. Write/readability smoke (`dd` + `btrfs filesystem usage -T`) while mounted.
3. `btrfstune --convert-to-block-group-tree` then repeat mount/write/usage checks.
4. `btrfstune --convert-from-block-group-tree` then repeat checks.
5. Cleanup with `nullb rm`.

## Dependencies
- Harness utilities from `tests/common` (via `$TEST_TOP/common`):
  - `run_check`, `run_check_stdout`, `run_mayfail`, `_not_run`, `_fail`, mount/umount helpers.
- Privilege wrapper: `$SUDO_HELPER`.
- Built binaries under `$TOP`: `mkfs.btrfs`, `btrfs`, `btrfstune`.
- Null block zoned emulation helper: `$TEST_TOP/nullb` and kernel support for null_blk/zoned mode.
- Standard tools: `dd`, `tail`, `basename`.

## Integration Role
- Located in `misc-tests/063-*`, this is a focused regression/feature test in btrfs-progs CI-style test suites.
- It bridges feature-flag formatting (`mkfs`) and on-disk metadata conversion (`btrfstune`) specifically for zoned media constraints.
- `btrfs filesystem usage -T` serves as a lightweight post-conversion metadata traversal sanity check beyond simple mount success.

## Risks / Observations
- Cleanup is not trap-protected: if the script exits early after device creation, `nullb rm` may be skipped and leave stale test devices.
- Error message references `$i` in `_fail "cannot create nullb zoned device $i"`; `$i` is undefined here, reducing diagnostic quality.
- Relies on host kernel/device capabilities; unsupported zoned/null_blk environments are intentionally marked `_not_run`.
- Validation is functional smoke-level (mount/write/usage) and does not deeply inspect tree invariants or run fsck after conversions.

## Study Notes
- This test is a good entry point for understanding how btrfs-progs validates reversible feature migrations on zoned hardware.
- The explicit `-O ^block-group-tree` origin is crucial: it guarantees the first conversion is meaningful.
- For deeper assurance studies, pair this test with cases that inject failures during conversion and with post-conversion structural checks.
