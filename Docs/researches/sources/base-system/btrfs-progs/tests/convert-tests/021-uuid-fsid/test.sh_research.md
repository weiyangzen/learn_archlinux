# Research: `sources/base-system/btrfs-progs/tests/convert-tests/021-uuid-fsid/test.sh`

## Purpose
This test validates `btrfs-convert --uuid` behavior when converting an ext4/ext2-style filesystem to Btrfs on a loop-backed test device. It confirms UUID handling for default conversion, generated UUIDs, copied UUIDs, user-specified UUIDs, and invalid UUID rejection.

## Important Symbols And Config
- `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: imports test harness utilities.
- `check_prereq btrfs-convert` and `check_global_prereq mke2fs`: hard prerequisites.
- Loop setup sequence:
  - `setup_root_helper`
  - `setup_loopdevs 1`
  - `prepare_loopdevs`
  - `TEST_DEV=${loopdev_prefix}1`
- Filesystem prep: `convert_test_prep_fs ext4 mke2fs -t ext4 -b 4096`.
- Helper functions:
  - `read_btrfs_fsid()`: parses FSID from `btrfs inspect-internal dump-super`.
  - `read_ext2_fsid()`: parses filesystem UUID from `dumpe2fs`.
  - `is_valid_uuid()`: uses `uuidparse --noheadings` and fails on `invalid`.
- Test branches exercised:
  - plain `btrfs-convert`
  - `--uuid new`
  - `--uuid copy`
  - `--uuid <uuidgen output>`
  - negative case `--uuid invalid` with `run_mustfail`.
- Rollback after each successful conversion: `btrfs-convert --rollback`.

## Dependencies
- Internal harness: `common`, `common.convert`, and harness functions (`run_check`, `run_check_stdout`, `run_mustfail`, `_fail`, cleanup helpers).
- Btrfs userspace tools built in tree:
  - `$TOP/btrfs-convert`
  - `$TOP/btrfs inspect-internal dump-super`
- System/global tools:
  - `mke2fs`
  - `dumpe2fs`
  - `uuidparse`
  - `uuidgen`
  - standard text tools (`grep`, `awk`).

## Integration Role
- Located in convert test suite path: `tests/convert-tests/021-uuid-fsid`.
- Acts as a regression guard for UUID semantics in conversion pipeline.
- Verifies both correctness (matching expected UUID) and input validation (reject malformed UUID).
- Uses rollback to keep a single test device reusable across subcases, minimizing fixture setup overhead.

## Risks And Fragility
- Parsing output with `grep`/`awk` is format-sensitive (`dump-super` and `dumpe2fs` output changes could break extraction).
- `is_valid_uuid` logic depends on `uuidparse` printing `invalid`; output wording differences across util-linux versions may affect behavior.
- Implicit command substitution without quotes (e.g., `is_valid_uuid $(read_btrfs_fsid)`) is safe for UUID tokens but stylistically brittle.
- Requires root-capable loop device setup; environment/permission issues can fail test before assertions.

## Study Notes
- The test intentionally starts from ext4 but reads UUID via `dumpe2fs`; this aligns with ext2/3/4 UUID tooling compatibility.
- Each UUID mode is isolated by convert+rollback cycles, so failures are localized to one mode.
- Key expected outcomes:
  - `--uuid copy` must equal original ext UUID.
  - explicit UUID argument must exactly match resulting Btrfs FSID.
  - malformed UUID must fail conversion.

## File Metadata
- Path: `sources/base-system/btrfs-progs/tests/convert-tests/021-uuid-fsid/test.sh`
- Size: 1676 bytes
- Type: Bourne-Again shell script, ASCII text
